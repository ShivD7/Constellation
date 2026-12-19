# Constellation

Constellation is a Python project for reconstructing a scene from overlapping phone photos. The goal is an interactive, coloured 3D point cloud that shows where each photo was taken.

**Stage 1 of 6 · In progress**

The first working component adjusts camera intrinsics for uniformly resized images. Camera calibration and 3D reconstruction are still ahead.

## Why image size matters

A camera's focal lengths (`fx`, `fy`) and principal point (`cx`, `cy`) are measured in pixels. If you halve a photo's width and height, a point at pixel (800, 600) should project to (400, 300). Keeping the original calibration would put the point in the wrong place.

[CameraIntrinsics](src/capture.py) stores those four values alongside the image dimensions. Its `resized` method returns a new calibration, leaving the original intact.

## Try it

Run Python 3.11+ from the repository root. This component uses only the standard library.

```python
from src.capture import CameraIntrinsics

# Example values for a 4000 × 3000 photo
camera = CameraIntrinsics(4000, 3000, fx=3100, fy=3080, cx=2010, cy=1480)
print(camera.resized(2000, 1500))
```

```text
CameraIntrinsics(width=2000, height=1500, fx=1550.0, fy=1540.0, cx=1005.0, cy=740.0)
```

Use this for a full image scaled about the pixel coordinate origin. The method rejects changes in aspect ratio. Cropping shifts the origin and requires a separate correction, even if the aspect ratio stays the same.

## Run the tests

```sh
python -m unittest discover -s tests -v
```

The [tests](tests/test_capture.py) project a synthetic 3D point before and after resizing and check that its pixel coordinates scale with the image. They also cover invalid dimensions and calibration values.

## Roadmap

1. **Capture and calibration** — Load two overlapping photos, calibrate the lens with an OpenCV checkerboard workflow, and inspect detected features.
2. **Two-view reconstruction** — Match features, estimate the relative camera pose, and triangulate the first 3D points.
3. **More views** — Register additional photos in the same coordinate system.
4. **Refinement and viewing** — Reduce projection errors and display the points and cameras in an interactive Plotly viewer.
5. **Matching experiment** — Compare classical SIFT descriptor matching with pretrained LightGlue on the same photos.
6. **Evaluation** — Measure reconstruction quality on 8–12 photo scenes and document failure cases.

## Learning guide

Follow a point from image pixels to 3D and check the geometry with small projection experiments. See [AGENTS.md](AGENTS.md) for guided exercises and debugging tips.
