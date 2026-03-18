# Code Base Index:

## Repository Root Scripts:
1. DepthPredictionsAndRoadSegmentationsVisualization.py.
Purpose.
This script is the main integration entry point for depth estimation, road segmentation, and vehicle detection visualization on video streams.

2. extract_frame.py.
Purpose.
This script extracts one frame from a video at a selected timestamp and saves it as an image.

## DepthPredictionsAndRoadSegmentationsVisualization.py Detailed Index:
1. get_class_color(class_id, total_classes=None).
Responsibility.
Returns a deterministic bright color for each detected class identifier.

2. create_depth_heatmap(depth_map).
Responsibility.
Normalizes raw depth values and converts them into a visual heatmap for overlay rendering.

3. overlay_depth_grid(frame, depth_map, grid_spacing=40, dot_radius=4).
Responsibility.
Draws color coded depth dots on a regular grid over the frame using the depth heatmap.

4. overlay_road_segmentation(frame, road_mask).
Responsibility.
Blends a road area mask onto the frame with a distinct overlay color.

5. draw_vehicle_detections(frame, detections).
Responsibility.
Draws bounding boxes and class labels for detected vehicles.

6. make_parser().
Responsibility.
Defines command line arguments for model paths, source path, output path, thresholds, depth variant, visualization controls, and device.

7. main().
Responsibility.
Coordinates runtime setup, model loading, frame iteration, inference execution, frame composition, and output video writing.

## extract_frame.py Detailed Index:
1. parse_args().
Responsibility.
Defines command line arguments for input video, timestamp, and output image path.

2. main().
Responsibility.
Validates inputs, seeks to the target frame, reads the frame, and writes the image file.

## External Module Dependencies Used By Main Pipeline:
1. RoadSegmenter.utils.utils.
Provides utility functions for device selection, image loading, coordinate scaling, and road mask handling.

2. SingleRGBCameraDepthPredictor.models.depth_estimator.DepthEstimator.
Provides monocular depth prediction based on the selected Depth Anything V2 model variant.

3. SingleRGBCameraDepthPredictor.models.yolo_detector.YOLODetector.
Provides object detection inference and detection metadata used for bounding box rendering.

## Runtime Data Flow Summary:
1. Video frames are loaded from the source path.
2. Road mask inference is performed.
3. Depth inference is performed.
4. Vehicle detection inference is performed.
5. Three visualization layers are composited in sequence.
6. Final frames are encoded into an output video.

## Output Artifacts:
1. Annotated MP4 video produced by the visualization script.
2. Extracted image frame produced by the frame extraction script.

## Maintenance Notes:
1. Keep argument defaults synchronized with actual model file locations.
2. Keep dependency versions pinned for environment consistency.
3. Keep model checkpoint naming aligned with parser options.
4. Keep function boundaries clear to simplify profiling and debugging.
