import os
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

try:
    from PIL import Image
except ImportError as exc:
    raise ImportError(
        "Pillow is required to run rgb_histogram_skill. Install it with `pip install Pillow` "
        "or `conda install pillow` in your Python environment."
    ) from exc

DEFAULT_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}


def collect_image_paths(root_path: str, extensions: Optional[Iterable[str]] = None) -> List[str]:
    if extensions is None:
        extensions = DEFAULT_IMAGE_EXTENSIONS
    extensions = {ext.lower() if ext.startswith(".") else f".{ext.lower()}" for ext in extensions}

    root = Path(root_path)
    if not root.exists() or not root.is_dir():
        raise ValueError(f"root_path must be an existing directory: {root_path}")

    image_paths: List[str] = []
    for entry in root.rglob("*"):
        if entry.is_file() and entry.suffix.lower() in extensions:
            image_paths.append(str(entry.resolve()))
    image_paths.sort()
    return image_paths


def _load_image_rgb(image_path: str) -> List[Tuple[int, int, int]]:
    with Image.open(image_path) as img:
        rgb = img.convert("RGB")
        return list(rgb.getdata())


def compute_rgb_histograms(image_paths: Iterable[str], bin_count: int = 256) -> Dict[str, List[int]]:
    if bin_count <= 0:
        raise ValueError("bin_count must be positive")

    red = [0] * bin_count
    green = [0] * bin_count
    blue = [0] * bin_count

    for image_path in image_paths:
        for r, g, b in _load_image_rgb(image_path):
            red[r] += 1
            green[g] += 1
            blue[b] += 1

    return {"red": red, "green": green, "blue": blue}


def plot_rgb_histogram(
    histograms: Dict[str, List[int]],
    output_path: Optional[str] = None,
    title: str = "RGB Histogram",
    figsize: Tuple[int, int] = (10, 6),
    show: bool = True,
) -> Optional[str]:
    try:
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise ImportError(
            "matplotlib is required to visualize histograms. Install it with `pip install matplotlib` "
            "or `conda install matplotlib` in your Python environment."
        ) from exc

    red = histograms.get("red")
    green = histograms.get("green")
    blue = histograms.get("blue")

    if red is None or green is None or blue is None:
        raise ValueError("Histograms must contain 'red', 'green', and 'blue' keys")
    if not (len(red) == len(green) == len(blue)):
        raise ValueError("All histogram channels must have the same bin count")

    x = list(range(len(red)))
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(x, red, color="red", label="Red")
    ax.plot(x, green, color="green", label="Green")
    ax.plot(x, blue, color="blue", label="Blue")
    ax.set_xlabel("Intensity")
    ax.set_ylabel("Pixel Count")
    ax.set_title(title)
    ax.legend()
    ax.set_xlim(0, len(red) - 1)

    if output_path:
        fig.savefig(output_path, bbox_inches="tight")
    if show:
        plt.show()
    else:
        plt.close(fig)

    return str(output_path) if output_path else None


class DatasetRGBHistogram:
    def __init__(self, red: List[int], green: List[int], blue: List[int]):
        if not (len(red) == len(green) == len(blue)):
            raise ValueError("All histograms must have the same bin count")
        self.red = red
        self.green = green
        self.blue = blue

    @classmethod
    def from_directory(
        cls,
        root_path: str,
        extensions: Optional[Iterable[str]] = None,
        bin_count: int = 256,
    ) -> "DatasetRGBHistogram":
        image_paths = collect_image_paths(root_path, extensions=extensions)
        histograms = compute_rgb_histograms(image_paths, bin_count=bin_count)
        return cls(histograms["red"], histograms["green"], histograms["blue"])

    def total_pixels(self) -> int:
        return sum(self.red)

    def to_dict(self) -> Dict[str, List[int]]:
        return {"red": self.red, "green": self.green, "blue": self.blue}

    def plot(
        self,
        output_path: Optional[str] = None,
        title: str = "RGB Histogram",
        figsize: Tuple[int, int] = (10, 6),
        show: bool = True,
    ) -> Optional[str]:
        return plot_rgb_histogram(
            self.to_dict(), output_path=output_path, title=title, figsize=figsize, show=show
        )

    def validate(self, expected_pixel_count: int) -> bool:
        return self.total_pixels() == expected_pixel_count
