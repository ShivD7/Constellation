"""Camera intrinsics for the pinhole model, in pixel units."""

from dataclasses import dataclass
from math import isfinite


def _check_size(width: int, height: int) -> None:
    if any(type(n) is not int or n <= 0 for n in (width, height)):
        raise ValueError("Image dimensions must be positive integers")


@dataclass(frozen=True)
class CameraIntrinsics:
    """Zero-skew calibration for a specific image size."""

    width: int
    height: int
    fx: float
    fy: float
    cx: float
    cy: float

    def __post_init__(self) -> None:
        _check_size(self.width, self.height)
        if not all(isfinite(v) for v in (self.fx, self.fy, self.cx, self.cy)):
            raise ValueError("Camera parameters must be finite")
        if self.fx <= 0 or self.fy <= 0:
            raise ValueError("Focal lengths must be positive")

    def resized(self, width: int, height: int) -> "CameraIntrinsics":
        """Scale pixel coordinates about the origin for an uncropped image."""
        _check_size(width, height)
        # Compare ratios exactly, without floating-point rounding.
        if width * self.height != height * self.width:
            raise ValueError("Uniform resizing must preserve the aspect ratio")

        scale = width / self.width
        return CameraIntrinsics(
            width, height,
            fx=self.fx * scale,
            fy=self.fy * scale,
            cx=self.cx * scale,
            cy=self.cy * scale,
        )
