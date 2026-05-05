import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from rgb_histogram_skill.cli import main

if __name__ == "__main__":
    main()
