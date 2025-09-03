import unittest
import matplotlib
import sys
import os
import io

# Ensure project root is in sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Use non-interactive backend
matplotlib.use("Agg")

from src.visualize import visualize_dual_rail


class TestVisualization(unittest.TestCase):
    def _check_image_buffer(self, fig, label):
        """Helper to validate figure renders into a non-empty PNG buffer"""
        buf = io.BytesIO()
        fig.savefig(buf, format="png")
        buf.seek(0)
        data = buf.read()
        self.assertTrue(
            len(data) > 1000,
            f"Generated image buffer for {label} is too small or empty"
        )

    def test_visualize_dual_rail_with_0(self):
        fig = visualize_dual_rail(0, show=False)
        self._check_image_buffer(fig, "input 0")

    def test_visualize_dual_rail_with_1(self):
        fig = visualize_dual_rail(1, show=False)
        self._check_image_buffer(fig, "input 1")

    def test_invalid_input_raises(self):
        with self.assertRaises(ValueError):
            visualize_dual_rail(2, show=False)


if __name__ == "__main__":
    unittest.main()
