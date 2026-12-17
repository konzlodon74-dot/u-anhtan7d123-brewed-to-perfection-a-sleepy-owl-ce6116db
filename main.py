"""Copy the sleepy owl barista entry image (entry.png) to the output location.

The destination defaults to /output/entry.png and can be overridden with
the OUTPUT_PATH environment variable.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    destination = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
