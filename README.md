# Single RGB Camera Depth Predictor And Road Segmenter:

## Project Summary:
1. This project provides a unified video processing pipeline that combines monocular depth prediction, road segmentation, and vehicle detection in one visualization output.
2. The implementation is designed for processing driving videos from a single RGB camera input.
3. The output is an annotated video that overlays road area masks, depth aware grid points, and detected vehicle bounding boxes.

## Scope Of This Repository:
1. This repository version is scoped to the Single RGB Camera Depth Predictor using Depth Anything V2 and the Road Segmenter workflow.
2. The current commit intentionally excludes YOLO 3D module files.
3. The included pipeline is focused on practical inference and visualization for road scene understanding.

## Core Capabilities:
1. Monocular depth estimation using Depth Anything V2 backbone choices including VITS, VITB, and VITL.
2. Road area segmentation overlay using the YOLOPV2 segmentation output.
3. Vehicle detection overlay with class based colored bounding boxes.
4. Unified frame by frame video rendering into an MP4 output file.
5. Command line controls for inference size, confidence threshold, IOU threshold, grid spacing, and device selection.

## Main Entry Scripts:
1. DepthPredictionsAndRoadSegmentationsVisualization.py runs the full depth, segmentation, and detection visualization pipeline.
2. extract_frame.py extracts a single image frame from a video source at a selected timestamp.

## Processing Flow:
1. The pipeline reads input video frames through a frame loader.
2. Each frame is passed through road segmentation inference.
3. The same frame is passed through monocular depth estimation.
4. Vehicle detections are generated with confidence and class metadata.
5. Segmentation, depth grid visualization, and detections are composited onto one output frame.
6. The composed frames are written to a final MP4 video.

## Input And Output:
1. Input supports local video files supplied through the source argument.
2. Output is generated as an MP4 video file with all overlays.
3. Optional frame extraction output is generated as an image file in JPG or PNG format.

## Runtime Requirements:
1. Python 3.10 or newer is recommended.
2. CUDA capable GPU is recommended for faster inference.
3. CPU only execution is supported with lower throughput.
4. Pretrained model weights must be available at configured paths.

## Quick Start:
1. Install dependencies as described in InstallationAndSetup.md.
2. Ensure model weights are placed in the configured data and models directories.
3. Run the full visualization script with your input video path.
4. Review the generated output MP4 file.

## Documentation Index:
1. InstallationAndSetup.md contains environment setup, dependency installation, and run commands.
2. CodeBaseIndex.md contains a detailed map of scripts, functions, and responsibilities.

## Quality And Usage Notes:
1. Use matching model weight versions and configuration paths to avoid runtime loading errors.
2. Prefer running with a GPU device for production style processing workloads.
3. Validate input video codec compatibility if frame reading fails.
4. Tune confidence and IOU thresholds to match scene complexity and desired detection density.

## License And Attribution:
1. Keep all upstream model and framework licenses aligned with your distribution and deployment policy.
2. Validate redistribution permissions for all pretrained weights before publishing artifacts.
