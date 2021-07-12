# Camera and Hardware Integration

The application supports OpenCV USB cameras and a simulated camera. No vendor SDK is bundled.

## OpenCV USB camera

Set `VISIONFLOW_CAMERA_INDEX`, `VISIONFLOW_CAMERA_WIDTH`, and `VISIONFLOW_CAMERA_HEIGHT` in `.env`.

## Zebra or Matrox

Only integrate actual devices using their official SDK with a valid license. Implement `CameraInterface` or extend `IndustrialCameraAdapter` to:

1. Discover devices
2. Connect/disconnect
3. Configure resolution, frame rate, trigger, and pixel format
4. Acquire a frame
5. Report SDK errors and last successful acquisition
6. Save originals and processed outputs

Do not claim SDK support until it is implemented and tested against the target hardware.
