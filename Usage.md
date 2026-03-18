# Usage Guide:

## Author:
1. Mridankan Mandal.

## Overview Of Pipeline Execution:
1. This document provides detailed usage examples and practical workflows for the Single RGB Camera Depth Predictor And Road Segmenter pipeline.
2. The pipeline supports single video processing, batch video processing, and frame extraction utilities.
3. All execution examples assume the virtual environment is activated and dependencies are installed.
4. GPU execution is recommended for production workloads while CPU execution is supported for testing.

## Basic Video Processing:

Minimal Command Execution:
1. Execute the simplest form with only required source and output paths.
2. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output output.mp4.
3. This command uses default inference settings: VITB depth model, 640 image size, 0.3 confidence threshold.
4. Processing begins immediately with a progress bar showing real time feedback.
5. Output file is created in the current working directory.

Complete Command With All Parameters:
1. Execute with explicit control over all inference and visualization parameters.
2. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output result.mp4 --depth-model vitb --img-size 640 --conf-thres 0.3 --iou-thres 0.45 --grid-spacing 40 --dot-radius 4 --device cuda.
3. This example specifies the VITB depth backbone, 640 pixel inference resolution, and CUDA GPU execution.
4. Grid spacing of 40 pixels controls depth visualization granularity.
5. Confidence threshold of 0.3 determines vehicle detection sensitivity.

Using The Included Example Video:
1. A pre-compressed example video is included at MainRoad_visualization.mp4.
2. This video demonstrates the complete pipeline output.
3. Process the included example with: python DepthPredictionsAndRoadSegmentationsVisualization.py --source MainRoad_visualization.mp4 --output my_output.mp4.
4. Observe the output to validate correct installation and functionality.
5. Use this as a baseline for performance benchmarking on your system.

## Model Selection And Tradeoffs:

Depth Model Variants:
1. VITS is the lightweight variant optimized for real time processing throughput.
2. VITS processing speed: approximately 10 to 12 frames per second on modern GPUs.
3. VITS is recommended for live video streaming and real time applications.
4. VITB is the balanced variant providing good accuracy and reasonable throughput.
5. VITB processing speed: approximately 5 to 8 frames per second on NVIDIA RTX 4060 with 8 GB VRAM.
6. VITB is recommended for most standard use cases and offline processing.
7. VITL is the largest variant optimized for maximum accuracy.
8. VITL processing speed: approximately 3 to 5 frames per second on high end GPUs.
9. VITL is recommended for research and applications requiring maximum depth accuracy.

Selecting Depth Model At Runtime:
1. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output output.mp4 --depth-model vits.
2. Substitute the model name with vits, vitb, or vitl depending on your performance requirements.
3. Test each variant on a short video sample to measure throughput on your hardware.
4. Select the variant that provides the best balance of speed and accuracy for your use case.

## Detection Parameter Tuning:

Confidence Threshold Adjustment:
1. Default confidence threshold is 0.3, which includes most vehicle detections.
2. Increase threshold to 0.5 or higher to detect only high confidence vehicles and reduce false positives.
3. Command with higher threshold: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output output.mp4 --conf-thres 0.5.
4. Decrease threshold to 0.1 or 0.15 to detect more vehicles including partially visible vehicles.
5. Very low thresholds below 0.1 will include many false positives in complex scenes.

IOU Threshold Adjustment:
1. Default IOU threshold is 0.45 for non maximum suppression filtering.
2. Increase threshold to 0.6 to allow overlapping detection boxes from different models.
3. Decrease threshold to 0.3 to remove overlapping detections more aggressively.
4. Command with adjusted IOU: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output output.mp4 --iou-thres 0.6.
5. IOU threshold primarily affects behavior when confidence similar detections overlap.

Combined Detection Tuning Example:
1. For crowded urban scenes with high vehicle density, tune parameters for maximum detection density.
2. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source crowded_scene.mp4 --output output_dense.mp4 --conf-thres 0.2 --iou-thres 0.3.
3. For highway scenes with lower vehicle density, tune for high confidence precision.
4. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source highway.mp4 --output output_highway.mp4 --conf-thres 0.6 --iou-thres 0.7.

## Visualization Parameter Tuning:

Depth Grid Visualization Density:
1. Default grid spacing is 40 pixels, producing a moderately dense grid.
2. Decrease spacing to 20 to 30 pixels for fine grained depth visualization granularity.
3. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output output.mp4 --grid-spacing 20.
4. Increase spacing to 60 to 80 pixels for sparse visualization showing major depth features.
5. Sparse grids reduce visual clutter while dense grids show fine depth details.

Depth Grid Dot Size Control:
1. Default dot radius is 4 pixels, producing clearly visible depth indicators.
2. Increase radius to 6 or 8 pixels for better visibility in high resolution videos.
3. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output output.mp4 --dot-radius 6.
4. Decrease radius to 2 or 3 pixels for minimal visual impact in low resolution videos.
5. Coordinate dot size with grid spacing for consistent visual weight.

Combined Visualization Tuning Example:
1. For detailed depth analysis with fine spatial resolution.
2. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output output.mp4 --grid-spacing 20 --dot-radius 5.
3. For clean visualization with minimal depth grid overlay.
4. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output output.mp4 --grid-spacing 80 --dot-radius 3.

## Inference Resolution Control:

Image Size Parameter:
1. Default inference resolution is 640 pixels on the smaller dimension.
2. Reduce image size to 480 for faster processing on memory constrained GPUs.
3. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output output.mp4 --img-size 480.
4. Increase image size to 800 or 1024 for higher detection precision on small objects.
5. Larger image sizes increase memory demand exponentially, reducing throughput.

Memory And Throughput Relationship:
1. Image size 480 produces approximately 1.5x higher throughput than 640.
2. Image size 800 produces approximately 0.7x throughput compared to 640.
3. Memory usage scales quadratically with image size.
4. Balance throughput requirements with inference memory availability on your GPU.

## Device Selection And GPU Acceleration:

Automatic Device Selection:
1. Default behavior leaves device empty for automatic CUDA GPU detection.
2. GPU is automatically selected if CUDA is available and working.
3. CPU is automatically selected if CUDA is unavailable.
4. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output output.mp4.

Explicit CUDA GPU Selection:
1. Force GPU execution with --device cuda.
2. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output output.mp4 --device cuda.
3. Pipeline will fail with clear error if CUDA is unavailable.
4. Use this mode for production deployments requiring GPU backup verification.

Explicit CPU Selection:
1. Force CPU only execution with --device cpu.
2. Command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source input.mp4 --output output.mp4 --device cpu.
3. Processing will be slow but is useful for testing on non GPU systems.
4. CPU execution provides correctness verification independent of GPU specific behavior.

## Frame Extraction Utility:

Basic Frame Extraction:
1. Extract a single frame at a specific timestamp with extract_frame.py.
2. Command: python extract_frame.py --video input.mp4 --time 10.5 --output frame_10s.jpg.
3. This extracts the frame at 10.5 seconds from the video start point.
4. Output format is inferred from the file extension: jpg or png.

Extracting Multiple Frames For Analysis:
1. Extract frames at multiple timestamps by running the script multiple times.
2. Commands.
python extract_frame.py --video input.mp4 --time 5.0 --output frame_5s.jpg.
python extract_frame.py --video input.mp4 --time 15.0 --output frame_15s.jpg.
python extract_frame.py --video input.mp4 --time 25.0 --output frame_25s.jpg.
3. Use extracted frames for visual inspection without full video processing.
4. Verify video codec compatibility before running the full pipeline.

Frame Extraction Without Output Path:
1. If output path is omitted, frames are auto-generated with default naming.
2. Command: python extract_frame.py --video input.mp4 --time 12.5.
3. Output format: input_frame_12s.jpg automatically in the same directory.
4. Useful for quick testing without specifying output paths each time.

## Batch Processing Multiple Videos:

PowerShell Batch Processing Script:
1. Process multiple videos sequentially with a loop script.
2. Script.
```powershell
$videos = Get-ChildItem -Path .\videos -Filter "*.mp4"
foreach ($video in $videos) {
    $output = "output_$($video.BaseName).mp4"
    Write-Host "Processing $($video.Name) -> $output"
    python DepthPredictionsAndRoadSegmentationsVisualization.py --source $video.FullName --output $output --depth-model vitb --device cuda
}
```
3. Save this script as process_batch.ps1.
4. Execute with powershell -ExecutionPolicy Bypass -File process_batch.ps1.

Linux Bash Batch Processing Script:
1. Process multiple videos on Linux or macOS systems.
2. Script.
```bash
for video in videos/*.mp4; do
    output="output_$(basename "$video" .mp4).mp4"
    echo "Processing $video -> $output"
    python DepthPredictionsAndRoadSegmentationsVisualization.py --source "$video" --output "$output" --depth-model vitb --device cuda
done
```
3. Save this script as process_batch.sh.
4. Execute with bash process_batch.sh or chmod +x process_batch.sh && ./process_batch.sh.

## Performance Benchmarking:

Benchmarking On Your Hardware:
1. Measure throughput on a standardized test video to characterize your system.
2. Use the included MainRoad_visualization.mp4 as the benchmark video.
3. Execute benchmark command: python DepthPredictionsAndRoadSegmentationsVisualization.py --source MainRoad_visualization.mp4 --output benchmark_vitb.mp4 --depth-model vitb --device cuda.
4. Observe the frames per second printed in the progress bar output.
5. Record the measured throughput for your hardware configuration.

Comparing Model Variants:
1. Benchmark each depth model variant to characterize the speed accuracy tradeoff.
2. Execute three separate runs with vits, vitb, and vitl models.
3. Record throughput for each variant on your specific hardware.
4. Use benchmark results to select the optimal model for your application.

GPU Utilization Monitoring:
1. Open a separate terminal and run nvidia-smi -l 1 to monitor GPU usage in real time.
2. During pipeline execution, observe GPU memory usage and utilization percentage.
3. If GPU memory usage exceeds available VRAM, reduce --img-size or use smaller model variants.
4. High GPU utilization percentage with low throughput indicates optimization opportunity.

## Troubleshooting Common Issues:

Empty Or Corrupted Output Video:
1. If the output file exists but is empty or not playable, verify the input video codec.
2. Extract a frame with extract_frame.py to test video loading independently.
3. Try with a different codec by re-encoding input: ffmpeg -i input.mp4 -c:v libx264 output_recoded.mp4.
4. Test with the included MainRoad_visualization.mp4 to eliminate input video problems.

Missing Detections:
1. If vehicles are not detected or very few detections appear.
2. Decrease --conf-thres to 0.2 or lower to include lower confidence predictions.
3. Verify vehicle detector model weights are loaded correctly by checking console output.
4. Check if scene illumination or weather conditions match training dataset characteristics.

Slow Processing Speed:
1. If processing is slower than expected, check GPU memory usage with nvidia-smi.
2. Reduce --img-size from 640 to 480 to increase throughput.
3. Use --depth-model vits instead of vitb for faster processing.
4. Ensure no other GPU consuming processes are running in the background.

CUDA Out Of Memory Errors:
1. Reduce --img-size to a smaller value like 480 or 384.
2. Use a smaller depth model variant with --depth-model vits.
3. Close other GPU applications like web browsers or other inference processes.
4. Reduce batch size by processing one video at a time instead of parallel processing.

Import Errors For Submodules:
1. If RoadSegmenter or SingleRGBCameraDepthPredictor imports fail, verify submodules are initialized.
2. Run git submodule update --init --recursive from the repository root.
3. Verify submodule directories are populated with files, not empty.
4. Check that PYTHONPATH includes the repository root directory.

## Advanced Usage Scenarios:

Real Time Processing From Webcam:
1. Modify the script to accept webcam input instead of video files.
2. Change input source from video file to 0 for default webcam device.
3. Requires modification of LoadImages to use cv2.VideoCapture(0).
4. Provides real time depth and detection visualization on webcam frames.

Integration With External Systems:
1. The visualization script can be called from external systems through subprocess or command line.
2. Integrate with autonomous driving systems by combining the output video with navigation logic.
3. Chain multiple processing steps by using output from this pipeline as input to downstream tasks.
4. Implement REST API endpoints that call the pipeline on demand for web based applications.

Pipeline Extension With Additional Models:
1. Add additional detection or segmentation models to the visualization pipeline.
2. Load additional model inferences in the main function before the processing loop.
3. Composite additional visualization layers by inserting new draw functions in the loop.
4. Maintain the frame composition order when adding new visualization models.

Custom Output Formats:
1. Modify the video writer section to generate different output codecs or formats.
2. Change MP4v codec to H264 or other codecs supported by cv2.VideoWriter.
3. Export frames as individual PNG or JPG images instead of MP4 video file.
4. Include depth map or segmentation mask data in custom output formats.

## Performance Optimization Tips:

Prewarming The GPU:
1. The pipeline performs GPU prewarming with dummy inference at startup.
2. This ensures GPU kernels are compiled and caches are populated before processing.
3. GPU prewarming increases startup latency by approximately 2 to 5 seconds.
4. Prewarming is essential for consistent throughput during actual frame processing.

Batch Processing Optimization:
1. Process multiple videos sequentially to amortize GPU initialization overhead.
2. Combine small videos into a single larger video file to reduce startup overhead.
3. Reuse the same process for multiple videos without restarting to avoid repeated GPU initialization.
4. Implement a server mode that accepts video paths and produces output without restarting.

Memory Management:
1. The pipeline clears GPU caches between major phases to avoid memory fragmentation.
2. Monitor GPU memory with nvidia-smi to identify memory accumulation over long processing sessions.
3. Process videos in order of increasing computational complexity to optimize memory usage patterns.
4. Restart the process periodically in batch workflows to reset memory allocations.

## Example Workflows:

Complete End To End Workflow:
1. Clone the repository with git clone --recursive.
2. Create virtual environment and activate it.
3. Install dependencies from all submodule requirements files.
4. Place model weight files in configured directories.
5. Test with the included MainRoad_visualization.mp4 to verify installation.
6. Process your own input videos as needed.
7. Analyze output videos and tune parameters based on results.

Research And Analysis Workflow:
1. Extract frames at regular intervals with extract_frame.py.
2. Process frames with varying depth models to compare accuracy.
3. Collect output depth maps and detection data for analysis.
4. Generate performance metrics comparing model variants.
5. Document findings and publish results in academic context.

Production Deployment Workflow:
1. Benchmark all depth model variants on production hardware.
2. Select optimal model based on throughput and accuracy requirements.
3. Create batch processing scripts for scheduled video processing.
4. Implement monitoring to detect processing failures and system issues.
5. Archive processed videos with metadata for compliance and auditing.
