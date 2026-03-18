# Installation And Setup:

## Prerequisites:
1. Install Python 3.10 or newer.
2. Install Git for source control operations.
3. Install NVIDIA drivers and CUDA runtime if GPU acceleration is required.
4. Ensure enough disk space for model weights and output videos.

## Recommended Environment Setup:
1. Open a terminal in the project root directory.
2. Create a virtual environment with python -m venv .venv.
3. Activate the virtual environment.
4. Upgrade pip with python -m pip install --upgrade pip.

## Dependency Installation:
1. Install required packages for the visualization pipeline.
2. If a requirements file is available for your selected modules, install it with pip install -r requirements.txt.
3. If module specific requirements are separated, install each relevant requirements file.
4. Verify OpenCV, Torch, NumPy, and tqdm are available in the environment.

## Model Weights Setup:
1. Place the road segmentation weight file at RoadSegmenter/data/weights/yolopv2.pt or update the argument path.
2. Place the vehicle detector weight file at SingleRGBCameraDepthPredictor/data/models/IDDDYOLO11m.pt or update the argument path.
3. Ensure Depth Anything V2 checkpoints are available according to the selected model type.
4. Confirm all weight files are readable by the running user account.

## Run Full Visualization Pipeline:
1. Execute python DepthPredictionsAndRoadSegmentationsVisualization.py --source <input_video_path> --output <output_video_path>.
2. Set model and runtime options as needed.
3. Example command.

```powershell
python DepthPredictionsAndRoadSegmentationsVisualization.py --source .\input.mp4 --output .\output_visualization.mp4 --depth-model vitb --img-size 640 --conf-thres 0.3 --iou-thres 0.45
```

## Run Frame Extraction Utility:
1. Execute python extract_frame.py --video <input_video_path> --time <seconds> --output <image_path>.
2. Example command.

```powershell
python extract_frame.py --video .\input.mp4 --time 12.5 --output .\frame_12s.jpg
```

## Device Selection Guidance:
1. Use --device cuda to force GPU execution when CUDA is available.
2. Use --device cpu for CPU only systems.
3. Leave --device empty to allow automatic device selection.

## Validation Checklist:
1. Confirm the input video path is valid.
2. Confirm all model weight paths are valid.
3. Confirm the output directory is writable.
4. Confirm GPU memory capacity is sufficient for selected inference size.

## Common Troubleshooting:
1. If model loading fails, verify the exact file path and file integrity.
2. If CUDA errors occur, test with --device cpu to isolate environment issues.
3. If output video is not generated, verify codec support and output permissions.
4. If processing is slow, reduce image size and use a smaller depth model variant.

## Reproducibility Guidance:
1. Pin package versions in a requirements file for stable deployments.
2. Store model checkpoints with versioned naming conventions.
3. Record command line arguments used for each generated output artifact.
