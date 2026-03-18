# Dependencies And External Repositories:

## Overview Of External Repositories:
1. This project integrates three external GitHub repositories as git submodules to maintain modular code organization.
2. All submodules are tracked on the main branch of their respective upstream repositories.
3. Submodule commits are pinned to specific versions in the .gitmodules configuration file for reproducibility.
4. When cloning this repository, use git clone --recursive to automatically initialize all submodules.
5. For existing clones without submodules initialized, run git submodule update --init --recursive.

## RoadSegmenter Submodule:

Repository Details:
1. GitHub URL: https://github.com/RedZapdos123/Indian_Road_Segmenter.
2. Local Path: RoadSegmenter/.
3. Primary License: Check the repository for license information and attribution requirements.
4. Upstream Maintainer: RedZapdos123.

Functionality Provided:
1. Road drivable area segmentation inference using YOLOPV2 semantic segmentation network.
2. Utility functions for device management and GPU CPU selection via PyTorch.
3. Image loading and preprocessing utilities for video frame handling.
4. Coordinate transformation functions for bounding box scaling and manipulation.
5. Mask extraction utilities for binary segmentation mask generation from network output.

Integration Usage:
1. Imported by DepthPredictionsAndRoadSegmentationsVisualization.py for road segmentation inference.
2. Provides RoadSegmenter.utils.utils module with time_synchronized, select_device, increment_path, scale_coords, driving_area_mask, and LoadImages exports.
3. Road segmentation model weights must be placed at RoadSegmenter/data/weights/yolopv2.pt.
4. Inference resolution and preprocessing parameters are controlled via command line arguments to the visualization script.

Updating This Submodule:
1. Navigate to RoadSegmenter directory and run git pull origin main to update to latest upstream.
2. Return to repository root and run git add RoadSegmenter followed by git commit to record the update.
3. Alternatively, run git submodule update --remote --merge from repository root.
4. Test the pipeline with a small video before deploying updated submodule to production.

## SingleRGBCameraDepthPredictor Submodule:

Repository Details:
1. GitHub URL: https://github.com/WhiteMetagross/SingleRGBCameraDepthPredictor.
2. Local Path: SingleRGBCameraDepthPredictor/.
3. Primary License: Check the repository for license information and attribution requirements.
4. Upstream Maintainer: WhiteMetagross.

Functionality Provided:
1. Wrapper classes for monocular depth estimation using Depth Anything V2 models.
2. Wrapper classes for vehicle detection using YOLO11 real time object detection.
3. DepthEstimator class supporting VITS, VITB, and VITL backbone variants.
4. YOLODetector class configured for the IDDD driving dataset with multi class vehicle detection.
5. Model loading utilities with GPU CPU device management and half precision quantization support.

Integration Usage:
1. Imported by DepthPredictionsAndRoadSegmentationsVisualization.py for depth and detection inference.
2. Provides SingleRGBCameraDepthPredictor.models.depth_estimator.DepthEstimator class for depth inference.
3. Provides SingleRGBCameraDepthPredictor.models.yolo_detector.YOLODetector class for vehicle detection.
4. Vehicle detection model weights must be placed at SingleRGBCameraDepthPredictor/data/models/IDDDYOLO11m.pt.
5. Depth model variant is selected via --depth-model command line parameter with vits, vitb, or vitl options.

Updating This Submodule:
1. Navigate to SingleRGBCameraDepthPredictor directory and run git pull origin main to update to latest upstream.
2. Return to repository root and run git add SingleRGBCameraDepthPredictor followed by git commit to record the update.
3. Alternatively, run git submodule update --remote --merge from repository root.
4. Verify depth and detection inference functionality with a test video after updating.

## Depth-Anything-V2 Submodule:

Repository Details:
1. GitHub URL: https://github.com/DepthAnything/Depth-Anything-V2.git.
2. Local Path: Depth-Anything-V2/.
3. Primary License: Check the repository for license information and academic usage restrictions.
4. Upstream Maintainer: DepthAnything project team.
5. Citation: If used in publications, cite the associated published papers mentioned in the repository.

Functionality Provided:
1. Core Depth Anything V2 vision transformer based monocular depth estimation model.
2. Inference utilities for depth prediction from single RGB images.
3. Model checkpoint loading with automatic cache management.
4. Support for multiple backbone sizes: VITS for speed, VITB for balance, VITL for accuracy.
5. Preprocessing and postprocessing utilities for depth map generation.

Integration Usage:
1. Used indirectly through SingleRGBCameraDepthPredictor.models.depth_estimator.DepthEstimator wrapper class.
2. Model checkpoints are downloaded automatically on first use to the Python environment site packages directory.
3. Alternatively, checkpoints can be pre-downloaded to Depth-Anything-V2/checkpoints/ directory.
4. Model variant selection controls depth inference speed and accuracy tradeoff via --depth-model argument.

Updating This Submodule:
1. Navigate to Depth-Anything-V2 directory and run git pull origin main to update to latest upstream.
2. Return to repository root and run git add Depth-Anything-V2 followed by git commit to record the update.
3. Alternatively, run git submodule update --remote --merge from repository root.
4. Major upstream updates may require changes to SingleRGBCameraDepthPredictor wrapper class compatibility.

## Managing Submodules:

Cloning With Submodules:
1. Clone with recursive initialization: git clone --recursive https://github.com/WhiteMetagross/SingleRGBCameraDepthPredictorAndRoadSegmenter.git.
2. This automatically clones and initializes all three submodules in their designated directories.

Checking Submodule Status:
1. Display current commit hashes of all submodules: git submodule status.
2. This shows the pinned commit for each submodule in the parent repository.

Updating Individual Submodules:
1. Update one submodule: cd RoadSegmenter && git pull origin main && cd ..
2. Record the update: git add RoadSegmenter && git commit -m "Update RoadSegmenter submodule to latest version".

Updating All Submodules Together:
1. Update all to latest upstream: git submodule update --remote.
2. Record the update: git add -A && git commit -m "Update all submodules to latest versions".

Removing A Submodule:
1. Edit .gitmodules to remove the submodule section: nano .gitmodules.
2. Stage the deletion: git add .gitmodules.
3. Remove cached submodule: git rm --cached <submodule_path>.
4. Remove the directory: rm -rf <submodule_path>.
5. Commit the removal: git commit -m "Remove <submodule_name> submodule".

Adding A New Submodule:
1. Add new submodule: git submodule add -b main <repo_url> <path>.
2. Initialize new submodule: git submodule update --init --recursive.
3. Commit the addition: git add .gitmodules <path> && git commit -m "Add <name> submodule".

## Dependency Conflict Resolution:

Handling Version Conflicts:
1. If submodule updates introduce package version conflicts, identify the conflict with pip list.
2. Create a unified requirements.txt that specifies compatible versions across all submodules.
3. Install the unified requirements: pip install -r requirements.txt.

Testing After Submodule Updates:
1. After updating any submodule, test the complete pipeline with a sample video.
2. Verify depth, segmentation, and detection outputs are correct in the visualization.
3. Check for any new warnings or errors in the console output during execution.
4. If issues arise, consider reverting the submodule update with git revert <commit_hash>.

## License And Attribution:

RoadSegmenter Attribution:
1. Verify and follow the license specified in the RoadSegmenter repository.
2. Include appropriate attribution when redistributing derivatives of this project.
3. Comply with any academic usage restrictions specified in the upstream repository.

SingleRGBCameraDepthPredictor Attribution:
1. Verify and follow the license specified in the SingleRGBCameraDepthPredictor repository.
2. Include appropriate attribution when redistributing derivatives of this project.
3. Note any specific requirements for crediting the original author in publications.

Depth-Anything-V2 Attribution:
1. Verify and follow the license specified in the Depth-Anything-V2 repository.
2. If using Depth Anything V2 in academic publications, cite the associated papers.
3. Verify that your deployment scenario complies with any academic or research restrictions.

Complete Attribution:
1. When distributing this project, include all three upstream repository licenses.
2. Create an ATTRIBUTION file listing all upstream projects and their licenses.
3. Include links to the original repositories and maintain version information.
