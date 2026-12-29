"""Offline regression tests for the mathematical parts of FaceID-Desk."""
import unittest
import numpy as np
from jtaboad.metrics import cos, eye_aspect_ratio


class SimilarityTests(unittest.TestCase):
    def test_identical_direction(self):
        self.assertAlmostEqual(cos([1, 2], [1, 2]), 1.0)

    def test_scaled_vector(self):
        self.assertAlmostEqual(cos([1, 2], [2, 4]), 1.0)

    def test_orthogonal_vectors(self):
        self.assertAlmostEqual(cos([1, 0], [0, 1]), 0.0)

    def test_opposite_vectors(self):
        self.assertAlmostEqual(cos([1, 0], [-1, 0]), -1.0)

    def test_zero_embedding(self):
        self.assertEqual(cos([0, 0], [1, 2]), 0.0)

    def test_flattened_embedding(self):
        self.assertAlmostEqual(cos(np.array([[1., 2.]]), [1, 2]), 1.0)


class EyeAspectRatioTests(unittest.TestCase):
    def test_open_eye(self):
        points = [(0, 0), (1, 1), (3, 1), (4, 0), (3, -1), (1, -1)]
        self.assertAlmostEqual(eye_aspect_ratio(points), 0.5)

    def test_closed_eye(self):
        points = [(0, 0), (1, 0), (3, 0), (4, 0), (3, 0), (1, 0)]
        self.assertAlmostEqual(eye_aspect_ratio(points), 0.0)

    def test_degenerate_geometry(self):
        self.assertEqual(eye_aspect_ratio([(0, 0)] * 6), 0.0)


if __name__ == "__main__":
    unittest.main()
