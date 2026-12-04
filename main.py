"""Place the finished picture where the grader expects to find it.

This entry ships one completed image, ``entry.png``, stored in the same
folder as this script.  The script's whole purpose is to hand that image
over untouched: it locates the bundled file, works out the results folder
from the environment (falling back to ``/output``), and drops an exact
duplicate of the picture there under the same name.
"""

import os
import shutil
import sys
from pathlib import Path


def find_bundled_picture() -> Path:
    folder = Path(__file__).resolve().parent
    return folder / "entry.png"


def find_results_folder() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if chosen:
        return Path(chosen)
    return Path("/output")


def run() -> int:
    picture = find_bundled_picture()
    if not picture.is_file():
        print(f"bundled picture not found: {picture}", file=sys.stderr)
        return 1

    results = find_results_folder()
    results.mkdir(parents=True, exist_ok=True)

    target = results / "entry.png"
    if target.resolve() == picture.resolve():
        print(f"already in place: {target}")
        return 0
    shutil.copyfile(picture, target)
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
