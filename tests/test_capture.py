import unittest

from src.capture import CameraIntrinsics


class CameraIntrinsicsTests(unittest.TestCase):
    def setUp(self):
        # Unequal focal lengths and an off-centre principal point expose axis swaps.
        self.camera = CameraIntrinsics(4000, 3000, 3100, 3080, 2010, 1480)

    def test_half_size(self):
        small = self.camera.resized(2000, 1500)
        self.assertEqual(small, CameraIntrinsics(2000, 1500, 1550, 1540, 1005, 740))
        self.assertEqual(self.camera.width, 4000)

    def test_projection_scales_with_image(self):
        def project(camera, x, y, z):
            return camera.fx * x / z + camera.cx, camera.fy * y / z + camera.cy

        point = (0.4, -0.3, 2.5)
        u, v = project(self.camera, *point)
        enlarged = self.camera.resized(6000, 4500)
        new_u, new_v = project(enlarged, *point)
        self.assertAlmostEqual(new_u, 1.5 * u)
        self.assertAlmostEqual(new_v, 1.5 * v)

    def test_rejects_changed_aspect_ratio(self):
        with self.assertRaisesRegex(ValueError, "aspect ratio"):
            self.camera.resized(2000, 1499)

    def test_rejects_invalid_dimensions(self):
        for size in [(0, 0), (-4, -3), (4.0, 3.0)]:
            with self.subTest(size=size), self.assertRaises(ValueError):
                self.camera.resized(*size)

    def test_rejects_invalid_calibration(self):
        for fx, fy, cx in [(0, 1, 0), (1, -1, 0), (1, 1, float("nan"))]:
            with self.subTest(fx=fx, fy=fy, cx=cx), self.assertRaises(ValueError):
                CameraIntrinsics(4000, 3000, fx, fy, cx, 1480)
