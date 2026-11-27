"""Entry for make.fun bounty "Sum up 26 November's world news in one image".

Copies the bundled entry.png (a front page summing up Thursday
26 November 2026) to /output/entry.png. Outside the grader,
MAKEFUN_OUTPUT_DIR stands in for /output.

Standard library only, no network, deterministic.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", OUTPUT_DIR / "entry.png")


if __name__ == "__main__":
    main()
