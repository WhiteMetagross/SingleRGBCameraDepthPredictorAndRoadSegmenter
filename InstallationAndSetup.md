# Installation And Setup:

## Author:
1. Mridankan Mandal.

## Repository Cloning With Submodule Dependencies:
1. This repository includes three external GitHub repositories linked as git submodules for dependency management.
2. The RoadSegmenter submodule points to https://github.com/RedZapdos123/Indian_Road_Segmenter for road segmentation functionality.
3. The SingleRGBCameraDepthPredictor submodule points to https://github.com/WhiteMetagross/SingleRGBCameraDepthPredictor for depth estimation wrapper and vehicle detection.
4. The Depth-Anything-V2 submodule points to https://github.com/DepthAnything/Depth-Anything-V2.git for the monocular depth foundation model.
5. To clone this repository with all submodules initialized, execute git clone --recursive https://github.com/WhiteMetagross/SingleRGBCameraDepthPredictorAndRoadSegmenter.git.
6. If you have already cloned without submodules, initialize them with git submodule update --init --recursive from the repository root.
7. To update all submodules to their latest commits, execute git submodule update --remote from the repository root.
8. Each submodule is tracked on the main branch of its respective upstream repository.
9. Submodule commits are pinned to specific versions in the parent repository .gitmodules file to ensure reproducibility.
10. Ensure sufficient disk space for all three repositories combined, approximately 2 to 3 GB including dependencies.

## System Level Prerequisites:
1. Install Python 3.10 or newer from the official python.org distribution ensuring Python is added to system PATH.
2. Install Git for version control operations by downloading from git-scm.com and adding to system PATH.
3. For GPU acceleration, install NVIDIA driver version 535 or newer from the official NVIDIA driver repository.
4. For GPU CUDA support, install CUDA Toolkit 11.8 or newer from nvidia.com/cuda-downloads.
5. For GPU cuDNN support, install cuDNN 8.6 or newer by extracting to the CUDA installation directory.
6. Ensure at minimum 50 GB free disk space for model weights, virtual environment, and output video files.
7. Verify system has minimum 8 GB RAM available for model loading and frame buffering operations.

## Python Virtual Environment Setup:
1. Open a terminal or PowerShell window in the project root directory.
2. Create an isolated Python virtual environment using python -m venv .venv to avoid package conflicts.
3. Activate the virtual environment by running .\venv\Scripts\Activate.ps1 on Windows PowerShell.
4. On Linux or macOS systems, activate using source venv/bin/activate instead.
5. Verify the virtual environment is active by confirming (.venv) appears in the terminal prompt.
6. Upgrade the pip package manager with python -m pip install --upgrade pip setuptools wheel.
7. Keep the virtual environment activated throughout all dependency installation and execution steps.

## Core Dependency Installation:
1. Install PyTorch deep learning framework with CUDA support using python -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118.
2. Install OpenCV video processing library with python -m pip install opencv-python for frame loading and encoding.
3. Install NumPy numerical computing library with python -m pip install numpy for array operations.
4. Install Pillow image processing library with python -m pip install Pillow for image file I/O operations.
5. Install tqdm progress bar library with python -m pip install tqdm for processing feedback.
6. Install ultralytics YOLO detection framework with python -m pip install ultralytics for vehicle detection.
7. Verify all packages installed correctly by running python -m pip list and confirming versions.

## Modular Requirements Files Installation:
1. If RoadSegmenter requirements are available, install them using python -m pip install -r RoadSegmenter/requirements.txt to pull in road segmentation dependencies.
2. If SingleRGBCameraDepthPredictor requirements are available, install them using python -m pip install -r SingleRGBCameraDepthPredictor/requirements.txt to pull in detection and depth wrapper dependencies.
3. If Depth-Anything-V2 requirements are available, install them using python -m pip install -r Depth-Anything-V2/requirements.txt to pull in vision transformer and model dependencies.
4. Install requirements in the order listed above to ensure dependency resolution correctness and identify conflicts early.
5. Ensure no conflicting package versions are introduced by reviewing pip output for warnings and resolving any version constraint violations.
6. If pip conflicts are detected, consider creating a unified requirements.txt file that pins compatible versions across all three submodules.

## Verification Of Key Dependencies:
1. Test PyTorch installation with python -c "import torch; print(torch.cuda.is_available())" to confirm CUDA capability.
2. Test OpenCV installation with python -c "import cv2; print(cv2.__version__)".
3. Test NumPy installation with python -c "import numpy; print(numpy.__version__)".
4. Test ultralytics installation with python -c "from ultralytics import YOLO; print('OK')".
5. Resolve any import errors by reinstalling the problematic package or checking for version conflicts.

## Model Weights Directory Structure Setup:
1. Create the directory structure RoadSegmenter/data/weights/ if it does not exist.
2. Create the directory structure SingleRGBCameraDepthPredictor/data/models/ if it does not exist.
3. Verify directory permissions allow read access from the Python execution context.
4. Download the YOLOPV2 road segmentation model weight file yolopv2.pt from the official model repository.
5. Place yolopv2.pt in the RoadSegmenter/data/weights/ directory and verify file integrity with file size checks.
6. Download the YOLO11 vehicle detection model weight file IDDDYOLO11m.pt from Ultralytics model hub.
7. Place IDDDYOLO11m.pt in the SingleRGBCameraDepthPredictor/data/models/ directory.
8. Depth Anything V2 model weights are automatically downloaded on first inference execution to the .venv/lib/site-packages directory.
9. Do not relocate model weights after deployment unless all script paths are updated accordingly.

## GPU CUDA Verification For Accelerated Execution:
1. Verify CUDA installation with nvcc --version to confirm CUDA Toolkit installation.
2. Verify NVIDIA drivers with nvidia-smi to display GPU information and CUDA version.
3. Test PyTorch CUDA availability with python -c "import torch; print(torch.cuda.device_count()); print(torch.cuda.get_device_name(0))".
4. If CUDA is not detected, reinstall PyTorch with the correct CUDA version or install CPU only versions.
5. Monitor GPU memory usage during execution with nvidia-smi -l 1 in a separate terminal window.

## Run Full Visualization Pipeline:
1. Navigate to the project root directory in terminal.
2. Ensure the virtual environment is activated.
3. Prepare a source video file in MP4 or AVI format.
4. Execute the visualization command with python DepthPredictionsAndRoadSegmentationsVisualization.py --source <input_video_path> --output <output_video_path>.
5. Monitor the progress bar for frame processing feedback.
6. Wait for processing to complete completely before accessing the output file.
7. Example complete command with common parameters.

```powershell
python DepthPredictionsAndRoadSegmentationsVisualization.py --source .\input.mp4 --output .\output_visualization.mp4 --depth-model vitb --img-size 640 --conf-thres 0.3 --iou-thres 0.45 --device cuda
```

## Advanced Parameter Configuration:
1. For faster processing on weaker GPUs, reduce image size with --img-size 480 to lower memory demand.
2. For slower but more accurate depth estimation, use --depth-model vitl instead of vitb.
3. For real time processing on fast GPUs, use --depth-model vits for maximum throughput.
4. For denser vehicle detection, lower --conf-thres to 0.2 to include lower confidence predictions.
5. For sparser vehicle detection, raise --conf-thres to 0.5 to include only high confidence predictions.
6. For stricter bounding box filtering, raise --iou-thres to 0.7 to remove overlapping detections.
7. For more granular depth grid visualization, lower --grid-spacing to 20 pixels.
8. For sparser depth visualization aesthetics, raise --grid-spacing to 60 pixels.

## Run Frame Extraction Utility:
1. Use the extract_frame.py utility to test input video sources before full processing.
2. Execute the extraction command with python extract_frame.py --video <input_video_path> --time <seconds> --output <image_path>.
3. Specify time in decimal seconds counting from the video start point.
4. Output image format is inferred from file extension (jpg or png).
5. Example frame extraction command.

```powershell
python extract_frame.py --video .\input.mp4 --time 12.5 --output .\frame_12s.jpg
```

## Device Selection And Explicit CPU GPU Control:
1. To enforce GPU execution use --device cuda and verify with nvidia-smi monitoring.
2. To enforce CPU execution use --device cpu for testing on systems without CUDA.
3. To allow automatic device selection leave --device empty or omit the parameter entirely.
4. Automatic selection prefers GPU if available with fallback to CPU on non CUDA systems.

## Pre Execution Validation Checklist:
1. Confirm the input video file path is absolute or correctly relative from the working directory.
2. Confirm all model weight files exist in their specified directories with correct names.
3. Confirm the output directory path exists and has write permissions.
4. Confirm GPU memory capacity is sufficient by running nvidia-smi and checking available 8 GB VRAM on NVIDIA RTX 4060.
5. Confirm Python virtual environment is active before execution.
6. Confirm no other GPU consuming processes are running that may cause out of memory errors.

## Common Installation Issues And Troubleshooting:
1. If PyTorch CUDA fails to import, verify CUDA Toolkit version matches PyTorch build version and reinstall.
2. If model loading fails at runtime, verify model weight file paths are exact and files are readable.
3. If CUDA out of memory errors occur, reduce image size or use smaller model variant like vits.
4. If OpenCV fails to load video, verify input video codec is supported by testing with ffmpeg directly.
5. If git clone fails for nested repositories, use git clone with --recursive flag.
6. If pip install fails with permission errors, ensure virtual environment is activated before retrying.

## Reproducibility And Deployment Best Practices:
1. Pin all package versions in a requirements.txt file using pip freeze > requirements.txt to capture environment state.
2. Commit the exact submodule commit hashes by running git submodule add and git commit to lock dependency versions.
3. Store model checkpoint files with versioned naming conventions like yolopv2_v2.pt for easy version tracking.
4. Record command line arguments and parameters used for each generated output artifact in metadata files.
5. Document the Python version, CUDA version, and GPU model used during execution for reproducibility.
6. Document the specific submodule commits used by running git log --oneline and git submodule status.
7. Create deployment specific requirements files that specify exact versions for production environments.
8. Test each deployment environment with a small test video before full production execution.
9. Maintain separate environment configurations for development, testing, and production deployment stages.
10. Create archived snapshots of the complete repository including all submodules for long term archival.

## Submodule Update And Maintenance:
1. To check the current status of all submodules, execute git submodule status.
2. To update a specific submodule to a newer upstream commit, navigate to the submodule directory and run git pull origin main.
3. To update all submodules to their latest upstream commits, execute git submodule update --remote.
4. After updating a submodule, commit the change to .gitmodules and the submodule reference using git add and git commit.
5. Before updating submodules in production, thoroughly test the new versions in a development environment.
6. If a submodule update breaks functionality, revert the commit with git revert and investigate the breaking change.
7. Document all submodule updates in commit messages with information about what changed and why.
8. Monitor the upstream repositories for security patches and compatibility updates.
9. Subscribe to release notifications on the upstream repository GitHub pages for security alerts.
10. Test the complete pipeline after any submodule update to ensure all three dependencies still work together correctly.

## Detailed Submodule Configuration And Management:

RoadSegmenter Submodule Details:
1. GitHub URL: https://github.com/RedZapdos123/Indian_Road_Segmenter.
2. Local path: RoadSegmenter/ directory at repository root.
3. Functionality: Provides YOLOPV2 road segmentation inference and utility functions.
4. Key exports: time_synchronized for profiling, select_device for GPU CPU management, LoadImages for frame loading, driving_area_mask for road mask extraction.
5. Model weights location: Place yolopv2.pt at RoadSegmenter/data/weights/ directory.
6. Integration: Imported by DepthPredictionsAndRoadSegmentationsVisualization.py for road segmentation.
7. Update procedure: Navigate to RoadSegmenter directory, run git pull origin main, return to root, then git add RoadSegmenter and git commit.
8. Alternative update: git submodule update --remote --merge.
9. Always test the pipeline after updating this submodule with a sample video.
10. Verify that road segmentation masks appear correctly in the output visualization.

SingleRGBCameraDepthPredictor Submodule Details:
1. GitHub URL: https://github.com/WhiteMetagross/SingleRGBCameraDepthPredictor.
2. Local path: SingleRGBCameraDepthPredictor/ directory at repository root.
3. Functionality: Provides depth estimator and vehicle detector wrapper classes.
4. DepthEstimator class: Supports VITS, VITB, and VITL backbone variants with GPU CPU device selection.
5. YOLODetector class: Provides YOLO11 based vehicle detection configured for driving datasets.
6. Model weights location: Place IDDDYOLO11m.pt at SingleRGBCameraDepthPredictor/data/models/ directory.
7. Integration: Imported by DepthPredictionsAndRoadSegmentationsVisualization.py for depth and detection.
8. Update procedure: Navigate to SingleRGBCameraDepthPredictor, run git pull origin main, return to root, then git add and git commit.
9. Alternative update: git submodule update --remote --merge.
10. Always verify depth inference and vehicle detection functionality after updating this submodule.

Depth-Anything-V2 Submodule Details:
1. GitHub URL: https://github.com/DepthAnything/Depth-Anything-V2.git.
2. Local path: Depth-Anything-V2/ directory at repository root.
3. Functionality: Core Depth Anything V2 vision transformer based monocular depth estimation model.
4. Supported variants: VITS for speed, VITB for balance, VITL for maximum accuracy.
5. Model checkpoints: Automatically downloaded to Python site packages on first inference execution.
6. Checkpoint location: Alternative pre download to Depth-Anything-V2/checkpoints/ directory.
7. Integration: Used indirectly through SingleRGBCameraDepthPredictor.models.depth_estimator wrapper.
8. Update procedure: Navigate to Depth-Anything-V2, run git pull origin main, return to root, then git add and git commit.
9. Alternative update: git submodule update --remote --merge.
10. Major upstream updates may require compatibility changes in the wrapper class.

Advanced Submodule Management Commands:
1. Check current commit hashes: git submodule status.
2. Display detailed status with branch information: git submodule foreach path describing current ref.
3. Update all submodules to latest upstream: git submodule update --remote.
4. Update with auto merge for non conflicting changes: git submodule update --remote --merge.
5. Update with auto rebase for linear history: git submodule update --remote --rebase.
6. Clone submodules in parallel for faster initialization: git clone --recursive --jobs=4.

Removing Or Replacing A Submodule:
1. To remove a submodule, edit .gitmodules and remove the submodule section.
2. Stage the gitmodules change: git add .gitmodules.
3. Remove from git index: git rm --cached <submodule_path>.
4. Delete the directory: rm -rf <submodule_path>.
5. Commit the removal: git commit -m "Remove submodule".
6. To add a new submodule: git submodule add -b main <repo_url> <path>.

Handling Submodule Conflicts:
1. If package version conflicts occur after submodule updates, use pip list to identify conflicts.
2. Create a unified requirements.txt pinning compatible versions across all submodules.
3. Install unified requirements: pip install -r requirements.txt.
4. Document version constraints in the requirements file for future reference.
5. If major version conflicts cannot be resolved, consider reverting the submodule update.

License And Attribution For Submodules:
1. RoadSegmenter: Check the repository for license restrictions and follow accordingly.
2. Verify academic usage permissions for research deployments.
3. SingleRGBCameraDepthPredictor: Check the repository for license and attribution requirements.
4. Note specific crediting requirements in publications if applicable.
5. Depth-Anything-V2: Check for academic restrictions and citation requirements.
6. If using in publications, cite the associated research papers referenced in the repository.
7. When distributing this project, include all three upstream repository licenses.
8. Create an ATTRIBUTION file listing all upstream projects and their respective licenses.
9. Maintain links to original repositories and version information in all distributions.
