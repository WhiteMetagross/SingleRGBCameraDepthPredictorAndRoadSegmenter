import argparse
import sys
from pathlib import Path
import cv2
import torch
import numpy as np
from tqdm import tqdm
import warnings
import os
import random

warnings.filterwarnings("ignore", category=UserWarning)
os.environ['CUDA_LAUNCH_BLOCKING'] = '0'
torch.backends.cudnn.benchmark = True
torch.backends.cuda.matmul.allow_tf32 = True

sys.path.insert(0, str(Path(__file__).parent / "RoadSegmenter"))
sys.path.insert(0, str(Path(__file__).parent / "SingleRGBCameraDepthPredictor"))

from RoadSegmenter.utils.utils import (
    time_synchronized, select_device, increment_path,
    scale_coords, driving_area_mask, LoadImages
)
from SingleRGBCameraDepthPredictor.models.depth_estimator import DepthEstimator
from SingleRGBCameraDepthPredictor.models.yolo_detector import YOLODetector

BRIGHT_COLORS = [
    (0, 255, 255),    # Cyan
    (255, 0, 255),    # Magenta  
    (255, 255, 0),    # Yellow
    (0, 255, 0),      # Lime Green
    (255, 0, 0),      # Red
    (0, 165, 255),    # Orange
    (255, 20, 147),   # Deep Pink
    (0, 255, 127),    # Spring Green
    (255, 105, 180),  # Hot Pink
    (64, 224, 208),   # Turquoise
    (255, 215, 0),    # Gold
    (138, 43, 226),   # Blue Violet
    (50, 205, 50),    # Lime Green
    (255, 69, 0),     # Red Orange
    (0, 191, 255),    # Deep Sky Blue
    (255, 140, 0),    # Dark Orange
    (148, 0, 211),    # Dark Violet
    (0, 250, 154),    # Medium Spring Green
    (255, 20, 147),   # Deep Pink
    (32, 178, 170),   # Light Sea Green
]


def get_class_color(class_id, total_classes=None):
    if total_classes and len(BRIGHT_COLORS) < total_classes:
        random.seed(class_id)
        return (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
    return BRIGHT_COLORS[class_id % len(BRIGHT_COLORS)]


def create_depth_heatmap(depth_map):
    depth_normalized = ((depth_map - depth_map.min()) / (depth_map.max() - depth_map.min()) * 255).astype(np.uint8)
    depth_colored = cv2.applyColorMap(depth_normalized, cv2.COLORMAP_TURBO)
    return depth_colored


def overlay_depth_grid(frame, depth_map, grid_spacing=40, dot_radius=4):
    h, w = frame.shape[:2]
    overlay = frame.copy()
    depth_heatmap = create_depth_heatmap(depth_map)
    
    for y in range(0, h, grid_spacing):
        for x in range(0, w, grid_spacing):
            if y < depth_map.shape[0] and x < depth_map.shape[1]:
                color = tuple(map(int, depth_heatmap[y, x]))
                cv2.circle(overlay, (x, y), dot_radius, color, -1, cv2.LINE_AA)
    
    return overlay


def overlay_road_segmentation(frame, road_mask):
    color_overlay = np.zeros_like(frame)
    color_overlay[road_mask == 1] = [255, 0, 0]
    
    mask_area = road_mask == 1
    frame[mask_area] = (frame[mask_area] * 0.5 + color_overlay[mask_area] * 0.5).astype(np.uint8)
    return frame


def draw_vehicle_detections(frame, detections):
    for det in detections:
        x1, y1, x2, y2 = int(det['x1']), int(det['y1']), int(det['x2']), int(det['y2'])
        conf = det['confidence']
        class_name = det['class_name']
        class_id = det['class_id']
        
        color = get_class_color(class_id)
        
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2, cv2.LINE_AA)
        
        label = f'{class_name}'
        font_scale = 0.35
        thickness = 1
        t_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, font_scale, thickness)[0]
        
        padding = 4
        label_bg_c1 = (x1, y1 - t_size[1] - padding * 2)
        label_bg_c2 = (x1 + t_size[0] + padding * 2, y1)
        
        bg_color = [max(0, min(255, int(c * 0.8))) for c in color]
        cv2.rectangle(frame, label_bg_c1, label_bg_c2, bg_color, -1, cv2.LINE_AA)
        
        border_color = [max(0, min(255, int(c * 0.6))) for c in color]
        cv2.rectangle(frame, label_bg_c1, label_bg_c2, border_color, 1, cv2.LINE_AA)
        
        cv2.putText(frame, label, (x1 + padding, y1 - padding), 
                   cv2.FONT_HERSHEY_SIMPLEX, font_scale, (255, 255, 255), thickness, cv2.LINE_AA)
    
    return frame


def make_parser():
    parser = argparse.ArgumentParser(description='Depth Prediction and Road Segmentation Visualization')
    parser.add_argument('--yolopv2-weights', type=str, 
                       default='RoadSegmenter/data/weights/yolopv2.pt',
                       help='YOLOPv2 model path for road segmentation')
    parser.add_argument('--yolo-weights', type=str,
                       default='SingleRGBCameraDepthPredictor/data/models/IDDDYOLO11m.pt',
                       help='YOLO11 model path for vehicle detection')
    parser.add_argument('--source', type=str, required=True, help='Input video path')
    parser.add_argument('--output', type=str, default='output_visualization.mp4', 
                       help='Output video path')
    parser.add_argument('--img-size', type=int, default=640, help='Inference size')
    parser.add_argument('--conf-thres', type=float, default=0.3, help='Confidence threshold')
    parser.add_argument('--iou-thres', type=float, default=0.45, help='IOU threshold')
    parser.add_argument('--depth-model', type=str, default='vitb', 
                       choices=['vits', 'vitb', 'vitl'], help='Depth model type')
    parser.add_argument('--grid-spacing', type=int, default=40, 
                       help='Grid spacing for depth visualization dots')
    parser.add_argument('--dot-radius', type=int, default=4, 
                       help='Radius of depth visualization dots')
    parser.add_argument('--device', type=str, default='', help='Device to use (leave empty for auto-detect)')
    parser.add_argument('--max-frames', type=int, default=None, 
                       help='Maximum frames to process')
    return parser


def main():
    args = make_parser().parse_args()
    
    if args.device == '':
        args.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        print(f"Auto-detected device: {args.device}")
    
    device = select_device(args.device)
    half = device.type != 'cpu'
    
    print("Loading YOLOPv2 for road segmentation...")
    if device.type == 'cpu':
        yolopv2_model = torch.jit.load(args.yolopv2_weights, map_location='cpu')
    else:
        yolopv2_model = torch.jit.load(args.yolopv2_weights)
        yolopv2_model = yolopv2_model.to(device)
    if half:
        yolopv2_model.half()
    yolopv2_model.eval()
    
    print("Loading YOLO for vehicle detection...")
    vehicle_detector = YOLODetector(
        args.yolo_weights,
        confidence_threshold=args.conf_thres,
        iou_threshold=args.iou_thres,
        device=str(device)
    )
    
    print(f"Loading Depth Anything V2 ({args.depth_model})...")
    depth_estimator = DepthEstimator(
        model_type=args.depth_model,
        device=str(device),
        input_size=518
    )
    
    if device.type != 'cpu':
        torch.cuda.empty_cache()
        dummy_input = torch.zeros(1, 3, args.img_size, args.img_size).to(device)
        if half:
            dummy_input = dummy_input.half()
        else:
            dummy_input = dummy_input.float()
        for _ in range(3):
            with torch.no_grad():
                _ = yolopv2_model(dummy_input)
        torch.cuda.synchronize()
    
    dataset = LoadImages(args.source, img_size=args.img_size, stride=32)
    
    vid_writer = None
    frame_count = 0
    total_frames = getattr(dataset, 'nframes', None) if hasattr(dataset, 'video_flag') and any(dataset.video_flag) else len(dataset)
    max_frames = min(args.max_frames, total_frames) if args.max_frames and total_frames else args.max_frames
    
    pbar = tqdm(total=max_frames if max_frames else total_frames, 
                desc="Processing", unit="frames", ncols=100)
    
    for path, img, im0s, vid_cap in dataset:
        if max_frames and frame_count >= max_frames:
            break
        
        original_frame = im0s.copy()
        h_orig, w_orig = original_frame.shape[:2]
        
        img_tensor = torch.from_numpy(img).to(device)
        img_tensor = img_tensor.half() if half else img_tensor.float()
        img_tensor /= 255.0
        
        if img_tensor.ndimension() == 3:
            img_tensor = img_tensor.unsqueeze(0)
        
        with torch.no_grad():
            [pred, anchor_grid], seg, ll = yolopv2_model(img_tensor)
        
        da_seg_mask = driving_area_mask(seg)
        
        depth_map = depth_estimator.estimate_depth(original_frame)
        
        detections = vehicle_detector.detect(original_frame)
        
        result_frame = original_frame.copy()
        
        result_frame = overlay_road_segmentation(result_frame, da_seg_mask)
        
        result_frame = overlay_depth_grid(
            result_frame, 
            depth_map, 
            grid_spacing=args.grid_spacing,
            dot_radius=args.dot_radius
        )
        
        result_frame = draw_vehicle_detections(result_frame, detections)
        
        if vid_writer is None:
            fps = vid_cap.get(cv2.CAP_PROP_FPS) if vid_cap else 30
            output_path = args.output
            if not output_path.endswith('.mp4'):
                output_path = str(Path(output_path).with_suffix('.mp4'))
            
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            vid_writer = cv2.VideoWriter(output_path, fourcc, fps, (w_orig, h_orig))
            print(f"Output video: {output_path} ({w_orig}x{h_orig} @ {fps:.1f} FPS)")
        
        vid_writer.write(result_frame)
        
        frame_count += 1
        pbar.update(1)
    
    pbar.close()
    
    if vid_writer is not None:
        vid_writer.release()
        print(f"Processing complete! Output saved to: {args.output}")


if __name__ == '__main__':
    with torch.no_grad():
        main()
