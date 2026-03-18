# Code Base Index:

## Author:
1. Mridankan Mandal.

## External Repository Dependencies As Git Submodules:
1. RoadSegmenter Submodule.
Repository Source.
Linked from https://github.com/RedZapdos123/Indian_Road_Segmenter.
Path Location.
Checked out to RoadSegmenter/ directory at repository root level.
Primary Exports.
Provides RoadSegmenter.utils.utils module with utility functions for device selection, image loading, and road mask extraction from YOLOPV2 segmentation inference.
Key Functions.
Exports time_synchronized for performance profiling, select_device for GPU CPU management, LoadImages for video frame loading, and driving_area_mask for road mask generation.
Integration Point.
Imported at module startup by DepthPredictionsAndRoadSegmentationsVisualization.py for road segmentation inference and utility functions.
Maintenance.
Submodule commit is pinned in .gitmodules file and can be updated with git submodule update --remote followed by a git commit.

2. SingleRGBCameraDepthPredictor Submodule.
Repository Source.
Linked from https://github.com/WhiteMetagross/SingleRGBCameraDepthPredictor.
Path Location.
Checked out to SingleRGBCameraDepthPredictor/ directory at repository root level.
Primary Exports.
Provides SingleRGBCameraDepthPredictor.models.depth_estimator.DepthEstimator class and SingleRGBCameraDepthPredictor.models.yolo_detector.YOLODetector class.
DepthEstimator Class.
Wraps Depth Anything V2 model inference with support for VITS, VITB, and VITL backbone variants and GPU CPU device selection.
YOLODetector Class.
Wraps YOLO11 vehicle detection inference with configurable confidence and IOU thresholds specific to the IDDD driving dataset.
Integration Point.
Imported at module startup by DepthPredictionsAndRoadSegmentationsVisualization.py for depth and vehicle detection inference execution.
Maintenance.
Submodule commit is pinned in .gitmodules file and can be updated with git submodule update --remote followed by a git commit.

3. Depth-Anything-V2 Submodule.
Repository Source.
Linked from https://github.com/DepthAnything/Depth-Anything-V2.git.
Path Location.
Checked out to Depth-Anything-V2/ directory at repository root level.
Primary Exports.
Provides the core Depth Anything V2 vision transformer based monocular depth estimation model and inference utilities.
Model Variants.
Supports three model sizes: depth_anything_v2_vits.pth for fast inference, depth_anything_v2_vitb.pth for balanced performance, and depth_anything_v2_vitl.pth for maximum accuracy.
Model Checkpoints.
Model parameter files are downloaded automatically on first inference to the .venv/lib/site-packages/depth_anything_v2 directory or a configured cache location.
Integration Point.
Used indirectly through SingleRGBCameraDepthPredictor.models.depth_estimator.DepthEstimator class which internally loads and initializes the selected model variant.
Maintenance.
Submodule commit is pinned in .gitmodules file and can be updated with git submodule update --remote followed by a git commit.

## Repository Root Entry Point Scripts:
1. DepthPredictionsAndRoadSegmentationsVisualization.py.
Purpose.
This script serves as the primary entry point for the integrated depth estimation, road segmentation, and vehicle detection visualization pipeline on video streams.
Description.
This script orchestrates the complete workflow including model initialization, frame by frame inference execution, multi layer visualization composition, and MP4 video encoding.
Execution.
Execute with python DepthPredictionsAndRoadSegmentationsVisualization.py --source <video_path> --output <output_path> with optional parameters for model selection and inference tuning.

2. extract_frame.py.
Purpose.
This utility script extracts a single image frame from a video file at a user specified timestamp and saves it as a standalone image file.
Description.
This script provides convenient frame sampling capability for visual inspection, testing, and debugging of input video content without processing entire video sequences.
Execution.
Execute with python extract_frame.py --video <video_path> --time <seconds> --output <image_path> to extract frames at specific timestamps.

## DepthPredictionsAndRoadSegmentationsVisualization.py Function Reference:

1. get_class_color(class_id, total_classes=None).
Responsibility.
Returns a deterministic bright color value from a predefined color palette for each detected vehicle class identifier.
Implementation.
Implements a seeded random color generation fallback when the total class count exceeds available palette entries.
Usage.
Used internally by draw_vehicle_detections to assign consistent colors to vehicle class boxes.
Return Value.
Returns a tuple of three integer values representing BGR color channels ranging from 0 to 255.

2. create_depth_heatmap(depth_map).
Responsibility.
Normalizes raw monocular depth predictions to 0 to 255 range and applies color mapping for visual representation.
Implementation.
Normalizes input depth values using min max scaling, converts to uint8, and applies OpenCV Turbo color map for visualization.
Usage.
Used to generate colored depth visualizations for overlay rendering on video frames.
Return Value.
Returns a BGR color image array with heatmap colors representing depth values from far to near.
Color Scheme.
Blue indicates far depth distances while red indicates near depth distances following Turbo color map convention.

3. overlay_depth_grid(frame, depth_map, grid_spacing=40, dot_radius=4).
Responsibility.
Draws a regular grid of color coded depth indicator dots on the frame surface using the computed depth heatmap.
Implementation.
Iterates over grid positions, retrieves heatmap colors at grid locations, and draws circles using OpenCV drawing functions.
Usage.
Used during frame composition to add depth aware visual grid overlay showing spatial depth distribution.
Parameter grid_spacing.
Controls the number of grid dots: smaller values produce denser grid, larger values produce sparser grid.
Parameter dot_radius.
Controls the pixel radius of each grid dot circle for visibility tuning.
Return Value.
Returns the frame with depth grid dots drawn on top existing frame content.

4. overlay_road_segmentation(frame, road_mask).
Responsibility.
Blends a road area segmentation mask onto the frame using semi transparent red overlay coloring.
Implementation.
Creates a red channel color image from the binary mask and blends with the frame using alpha channel weighting.
Usage.
Used during frame composition to highlight road drivable areas in the visualization output.
Blending Factor.
Uses 0.5 opacity weighting to allow underlying frame content visibility while emphasizing road regions.
Return Value.
Returns the frame with red road segmentation overlay applied.

5. draw_vehicle_detections(frame, detections).
Responsibility.
Draws bounding boxes and class labels for all detected vehicles in the current frame.
Implementation.
Iterates over detection list, extracts coordinates and metadata, draws boxes and labels with class specific colors.
Usage.
Used during frame composition to render object detection results with bounding boxes and labels.
Bounding Box Format.
Draws rectangle boxes with class specific bright colors and darker border colors for contrast.
Label Rendering.
Renders class name labels above each detection box with white text on semi transparent dark background.
Return Value.
Returns the frame with vehicle detections drawn as colored boxes and labels.
Class Color Mapping.
Each vehicle class receives a unique bright color for visual differentiation in crowded scenes.

6. make_parser().
Responsibility.
Defines and returns the command line argument parser with all supported configuration parameters for runtime control.
Implementation.
Creates argparse ArgumentParser with all visualization and inference parameters as optional arguments.
Usage.
Called at startup to define allowed command line parameters and provide help documentation.
Supported Parameters.
Includes model paths, source path, output path, confidence threshold, IOU threshold, image size, depth model variant, grid spacing, dot radius, device selection, and frame limit.
Return Value.
Returns configured ArgumentParser object ready for argument parsing.

7. main().
Responsibility.
Orchestrates the complete visualization pipeline including device initialization, model loading, frame iteration, inference execution, visualization composition, and video encoding.
Implementation.
Calls helper functions sequentially for each stage of the pipeline with error handling and resource cleanup.
Model Loading Stage.
Loads YOLOPV2 for road segmentation, YOLODetector for vehicle detection, and DepthEstimator for depth prediction.
Frame Processing Loop.
Iterates through video frames, executes inference on each frame, composes visualizations, and writes to output.
GPU Optimization.
Performs GPU warmup with dummy inference and manages CUDA memory with cache clearing operations.
Progress Tracking.
Uses tqdm progress bar to provide real time feedback on processing progress and frame throughput.
Output Video Write.
Encodes processed frames to MP4 output file with codec and frame rate from input video metadata.
Error Handling.
Includes graceful error handling for model loading, frame reading, and video writing failures.

## extract_frame.py Function Reference:

1. parse_args().
Responsibility.
Parses command line arguments for input video path, extraction timestamp, and output image path.
Implementation.
Creates and configures argparse ArgumentParser with three arguments: video, time, and output.
Usage.
Called at startup to retrieve user provided configuration parameters.
Arguments.
Required video argument specifies input video path, optional time argument specifies extraction timestamp in seconds with default 0.0, optional output argument specifies output image path with auto generation if omitted.
Return Value.
Returns parsed arguments namespace object with video, time, and output attributes.

2. main().
Responsibility.
Executes the complete frame extraction workflow including video validation, frame seeking, reading, and image file writing.
Implementation.
Validates input video file existence, opens video with OpenCV, seeks to target frame, reads frame data, and writes output image.
Video Validation.
Checks input video file exists at specified path and can be opened successfully.
Frame Seeking.
Computes target frame number from timestamp using video frame rate and seeks to that position.
Frame Reading.
Reads frame data at the target position with clamping to valid frame range and error handling.
Image Output.
Writes frame data to output image file with automatic path generation if output not specified.
Error Handling.
Includes detailed error handling with descriptive messages for video loading, frame reading, and image writing failures.
Return Value.
Returns exit code 0 on success or non zero exit code on any operational failure.

## External Module Dependencies And Abstractions:

1. RoadSegmenter.utils.utils.
Description.
Provides utility functions for device management, image loading, and road segmentation specific operations.
Key Exports.
Exports time_synchronized for performance profiling, select_device for GPU CPU device management, increment_path for output path collision avoidance, scale_coords for bounding box coordinate transformation, driving_area_mask for extracting road mask from segmentation output, and LoadImages for video frame loading.
Integration.
Imported at module load time to provide supporting functionality for the main visualization pipeline.

2. SingleRGBCameraDepthPredictor.models.depth_estimator.DepthEstimator.
Description.
Provides a wrapper class for Depth Anything V2 monocular depth estimation with support for multiple model variants.
Class Constructor.
Initialized with model_type parameter specifying vits, vitb, or vitl backbone, device parameter for GPU CPU selection, and input_size parameter for inference resolution.
Key Methods.
Provides estimate_depth method that accepts BGR frame and returns normalized depth map of same spatial dimensions as input.
Model Variants.
Supports three model variants with increasing size and accuracy: vits for real time processing, vitb for balanced performance, vitl for maximum accuracy.
Integration.
Instantiated once at startup and reused for each frame inference in the main processing loop.

3. SingleRGBCameraDepthPredictor.models.yolo_detector.YOLODetector.
Description.
Provides a wrapper class for YOLO11 vehicle detection with configurable confidence and IOU thresholds.
Class Constructor.
Initialized with model_path pointing to pretrained weights file, confidence_threshold for output filtering, iou_threshold for non maximum suppression, and device parameter for GPU CPU selection.
Key Methods.
Provides detect method that accepts BGR frame and returns list of detection dictionaries with class id, class name, confidence scores, and bounding box coordinates.
Detection Output Format.
Returns detections as dictionaries with keys x1, y1, x2, y2, confidence, class_id, and class_name.
Integration.
Instantiated once at startup and reused for each frame inference in the main processing loop.

## Data Flow And Processing Pipeline Architecture:

1. Initialization Phase.
Device selection is performed with automatic CUDA detection or explicit user override through command line parameter.
Model loading stage initializes all three neural networks with GPU or CPU device specification and optional half precision quantization.
Video source validation confirms input video file exists and is readable by OpenCV.
Output video writer is configured with codec settings and frame rate from input video metadata.

2. Frame Processing Loop.
Each video frame is read sequentially from the input source using OpenCV VideoCapture.
Frame is resized to match specified inference resolution using OpenCV resize function.
Resized frame is converted to tensor format and normalized for YOLOPV2 segmentation inference.
Segmentation inference produces road mask tensor which is converted to binary mask array.
Depth estimation inference accepts original frame and produces dense depth map prediction.
Vehicle detection inference accepts original frame and produces list of bounding box detections.
Three inference outputs are composited sequentially onto a copy of the original frame.
Composed frame is encoded and written to output video file.
Frame counter and progress bar are updated with current process status.

3. Output Composition Order.
First step applies road segmentation overlay using semi transparent red color on detected drivable areas.
Second step applies depth grid visualization with color coded dots at regular grid spacing.
Third step applies vehicle detection bounding boxes and class labels with bright class specific colors.

4. Video Encoding.
Composed frames are encoded to MP4 container format using specified codec or default h264 codec.
Output video inherits frame rate and aspect ratio from input video metadata.
Output video dimensions match input video dimensions to preserve native resolution.

## Output Artifact Specifications:

1. Annotated Video Output.
Format.
MP4 container with h264 video codec and optional audio stream passthrough.
Dimensions.
Inherit input video dimensions to maintain aspect ratio and spatial content.
Frame Rate.
Inherit frame rate from input video or default to 30 fps if unavailable.
File Size.
Approximately 30 to 60 MB per minute of 1080p output depending on motion complexity.

2. Extracted Frame Output.
Format.
JPG or PNG image format depending on output file extension specification.
Dimensions.
Frame dimensions match video dimensions at extraction timestamp.
Quality.
JPG compression uses quality setting 95 by default for minimal quality loss.

## Submodule Interaction And Dependency Management:

Dependency Chain And Integration Order:
1. RoadSegmenter provides utility infrastructure and road segmentation inference capabilities.
2. Depth-Anything-V2 provides the core monocular depth estimation model implementation.
3. SingleRGBCameraDepthPredictor wraps both RoadSegmenter utilities and Depth-Anything-V2 model.
4. DepthPredictionsAndRoadSegmentationsVisualization.py orchestrates all submodules for end to end processing.
5. The dependency chain ensures clear separation of concerns with SingleRGBCameraDepthPredictor as the integration layer.

Submodule Compatibility:
1. RoadSegmenter requires PyTorch and torchvision for GPU CPU device management.
2. Depth-Anything-V2 requires timm and einops libraries for vision transformer operations.
3. SingleRGBCameraDepthPredictor requires ultralytics framework for YOLO11 object detection.
4. All submodules require OpenCV for image I O and processing operations.
5. Ensure compatible versions are installed across all submodules through requirements.txt.

Import Path Dependencies:
1. DepthPredictionsAndRoadSegmentationsVisualization.py adds root level paths to sys.path for submodule discovery.
2. RoadSegmenter is imported through sys.path.insert(0, ...) to prioritize local submodule over installed package.
3. SingleRGBCameraDepthPredictor is imported through sys.path.insert(0, ...) for consistent local resolution.
4. Modifying sys.path insertion order may cause import conflicts if multiple versions are installed.
5. Ensure submodule directories are not moved or renamed after initial installation.

Updating Submodules Safely:
1. Before updating a submodule, verify current commit hash with git submodule status.
2. Create a backup branch before updating: git checkout -b pre-update-backup.
3. Update the specific submodule: git submodule update --remote --merge.
4. Test the entire pipeline with a sample video to verify functionality.
5. If issues arise, revert with git checkout and git submodule update to restore previous state.

Handling Submodule Import Errors:
1. If RoadSegmenter.utils.utils import fails, verify RoadSegmenter directory is populated with files.
2. Run git submodule update --init --recursive to confirm submodule initialization.
3. If SingleRGBCameraDepthPredictor imports fail, verify that directory contains models subdirectory.
4. Check that PYTHONPATH includes the repository root directory if running from non root locations.
5. Verify model object classes are exportable by running python -c "from SingleRGBCameraDepthPredictor.models.depth_estimator import DepthEstimator".

Verifying Dependency Installation:
1. Test RoadSegmenter import: python -c "from RoadSegmenter.utils.utils import select_device".
2. Test SingleRGBCameraDepthPredictor import: python -c "from SingleRGBCameraDepthPredictor.models.depth_estimator import DepthEstimator".
3. Test Depth-Anything-V2 availability: python -c "from Depth-Anything-V2.depth_anything_v2 import DepthAnythingV2".
4. If any import fails, reinstall the problematic submodule package requirements.
5. Verify all imports succeed before running the full visualization pipeline.

## Development And Maintenance Guidelines:

1. Parameter Synchronization.
Keep command line parameter defaults synchronized with actual model weight file locations on disk.
Update default paths whenever model files are relocated or renamed.
Validate default paths exist during development and testing phases.

2. Version Management.
Maintain dependency versions in a requirements.txt file for reproducible environment recreation.
Pin package versions to specific builds to prevent breaking changes from upstream updates.
Document minimum version requirements for each critical dependency.

3. Model Checkpoint Management.
Name model checkpoint files with version numbers for easy identification and rollback capability.
Store model checkpoints in the specified data directories using consistent naming conventions.
Validate model checkpoint file integrity with size and checksum verification when deployed.

4. Code Organization Principles.
Maintain clear function boundaries to simplify profiling, testing, and debugging operations.
Keep visualization functions separate from inference functions for modular testing.
Document function parameters and return values for maintenance clarity.
Use type hints in function signatures to improve code documentation.

5. Performance Optimization Strategies.
Profile inference time per function to identify bottleneck operations requiring optimization.
Consider batch processing capabilities to increase throughput on high frame rate videos.
Monitor GPU memory usage during execution to identify memory leak issues.
Use half precision quantization to reduce memory footprint on limited GPU systems.

6. Testing And Validation Procedures.
Test with diverse video sources including different resolutions, frame rates, and codecs.
Validate output quality visually with frame by frame inspection of overlay alignment.
Benchmark throughput on target hardware to ensure performance requirements are met.
Test edge cases including single frame videos, very low confidence scenes, and extreme depth ranges.
