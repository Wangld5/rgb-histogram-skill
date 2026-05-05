import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from rgb_histogram_skill.rgb_histogram import (
    DatasetRGBHistogram,
    collect_image_paths,
    compute_rgb_histograms,
    plot_rgb_histogram,
)

try:
    import matplotlib
    matplotlib.use("Agg")
    from PIL import Image
except ImportError:
    raise unittest.SkipTest("Pillow and matplotlib are required to run rgb_histogram_skill tests")


class TestRGBHistogramSkill(unittest.TestCase):
    def _create_image(self, path: Path, pixels, size):
        img = Image.new("RGB", size)
        img.putdata(pixels)
        img.save(path)

    def test_collect_image_paths(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            valid1 = root / "a.png"
            valid2 = root / "sub" / "b.jpg"
            valid2.parent.mkdir(parents=True, exist_ok=True)
            Image.new("RGB", (1, 1), color=(1, 2, 3)).save(valid1)
            Image.new("RGB", (1, 1), color=(4, 5, 6)).save(valid2)

            paths = collect_image_paths(temp_dir)
            self.assertEqual(len(paths), 2)
            self.assertIn(str(valid1.resolve()), paths)
            self.assertIn(str(valid2.resolve()), paths)

    def test_compute_rgb_histograms_single_image(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            img_path = Path(temp_dir) / "single.png"
            pixels = [(0, 128, 255), (0, 128, 255), (255, 0, 128), (255, 0, 128)]
            self._create_image(img_path, pixels, size=(2, 2))

            hist = compute_rgb_histograms([str(img_path)])
            self.assertEqual(hist["red"][0], 2)
            self.assertEqual(hist["red"][255], 2)
            self.assertEqual(hist["green"][128], 2)
            self.assertEqual(hist["green"][0], 2)
            self.assertEqual(hist["blue"][255], 2)
            self.assertEqual(hist["blue"][128], 2)
            self.assertEqual(sum(hist["red"]), 4)
            self.assertEqual(sum(hist["green"]), 4)
            self.assertEqual(sum(hist["blue"]), 4)

    def test_dataset_rgb_histogram_total_pixels(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            img1 = root / "img1.png"
            img2 = root / "img2.png"
            self._create_image(img1, [(10, 20, 30)] * 4, size=(2, 2))
            self._create_image(img2, [(40, 50, 60)] * 2 + [(70, 80, 90)] * 2, size=(2, 2))

            dataset_hist = DatasetRGBHistogram.from_directory(str(root))
            self.assertEqual(dataset_hist.total_pixels(), 8)
            self.assertEqual(dataset_hist.red[10], 4)
            self.assertEqual(dataset_hist.red[40], 2)
            self.assertEqual(dataset_hist.red[70], 2)
            self.assertTrue(dataset_hist.validate(8))

    def test_plot_rgb_histogram_saves_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "histogram.png"
            hist = {"red": [0, 1, 0], "green": [1, 0, 1], "blue": [0, 1, 1]}
            result = plot_rgb_histogram(hist, output_path=str(output_path), show=False)
            self.assertEqual(result, str(output_path))
            self.assertTrue(output_path.exists())


if __name__ == "__main__":
    unittest.main()
