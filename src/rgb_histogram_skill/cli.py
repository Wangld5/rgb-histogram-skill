import argparse
from pathlib import Path

from .rgb_histogram import DatasetRGBHistogram, plot_rgb_histogram


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="RGB histogram dataset analysis")
    parser.add_argument("--dataset", required=True, help="Image dataset root directory")
    parser.add_argument("--output", help="Output histogram image path")
    parser.add_argument("--bin-count", type=int, default=256, help="Number of bins per channel")
    parser.add_argument(
        "--no-show",
        action="store_true",
        default=False,
        help="Do not display the histogram interactively",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    root_path = Path(args.dataset)
    if not root_path.exists() or not root_path.is_dir():
        raise SystemExit(f"Dataset path does not exist or is not a directory: {root_path}")

    dataset_hist = DatasetRGBHistogram.from_directory(str(root_path), bin_count=args.bin_count)
    output = args.output
    if output:
        output_path = Path(output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plot_rgb_histogram(
            dataset_hist.to_dict(),
            output_path=str(output_path),
            title=f"RGB Histogram for {root_path.name}",
            show=not args.no_show,
        )
        print(f"Saved histogram image to: {output_path}")
    else:
        print(f"Dataset: {root_path}")
        print(f"Total pixels: {dataset_hist.total_pixels()}")
        print(f"Red channel nonzero bins: {sum(1 for v in dataset_hist.red if v > 0)}")
        print(f"Green channel nonzero bins: {sum(1 for v in dataset_hist.green if v > 0)}")
        print(f"Blue channel nonzero bins: {sum(1 for v in dataset_hist.blue if v > 0)}")
        if not args.no_show:
            plot_rgb_histogram(dataset_hist.to_dict(), title=f"RGB Histogram for {root_path.name}", show=True)
