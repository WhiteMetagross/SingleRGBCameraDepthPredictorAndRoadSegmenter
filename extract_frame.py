import argparse
from pathlib import Path
import cv2
import sys


def parse_args():
    parser = argparse.ArgumentParser(description='Extract a single frame from a video at a given timestamp (seconds).')
    parser.add_argument('--video', type=str, required=True, help='Path to input video')
    parser.add_argument('--time', type=float, default=0.0, help='Timestamp in seconds to extract')
    parser.add_argument('--output', type=str, default=None, help='Output image path (jpg, png)')
    return parser.parse_args()


def main():
    args = parse_args()
    video_path = Path(args.video)
    if not video_path.exists():
        print(f"Error: video not found: {video_path}")
        sys.exit(2)

    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        print(f"Error: unable to open video: {video_path}")
        sys.exit(3)

    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    duration = frame_count / fps if fps > 0 else 0
    t = float(args.time)
    if t < 0 or (duration and t > duration):
        print(f"Warning: requested time {t}s is outside video duration {duration:.2f}s; clamping to range.")
        t = max(0.0, min(t, duration))

    target_frame = int(round(fps * t))
    target_frame = max(0, min(frame_count - 1, target_frame)) if frame_count > 0 else target_frame

    # Seek to frame
    cap.set(cv2.CAP_PROP_POS_FRAMES, target_frame)
    ok, frame = cap.read()
    if not ok or frame is None:
        print(f"Error: failed to read frame at {t} seconds (frame {target_frame})")
        cap.release()
        sys.exit(4)

    if args.output:
        out_path = Path(args.output)
    else:
        out_path = video_path.with_suffix('')
        out_path = out_path.parent / f"{video_path.stem}_frame_{int(t)}s.jpg"

    # Ensure the parent directory exists
    out_path.parent.mkdir(parents=True, exist_ok=True)

    saved = cv2.imwrite(str(out_path), frame)
    if not saved:
        print(f"Error: cv2.imwrite failed to write to {out_path}")
        cap.release()
        sys.exit(5)

    print(f"Saved frame {target_frame} at {t}s -> {out_path} (size: {frame.shape[1]}x{frame.shape[0]})")
    cap.release()


if __name__ == '__main__':
    main()
