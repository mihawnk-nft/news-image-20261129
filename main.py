#!/usr/bin/env python3
"""news-image-20261129: deliver the front page of 29 November 2026.

The entry image is drawn at build time (see render.py, kept in the
build directory) and shipped in this repository as entry.png: a
1024x1024 newspaper front page, "THE WORLD IN ONE DAY", summing up
Sunday 29 November 2026 in 20 stories -- three big illustrated
stories, ten small cards, a numbered world map, seven more stories,
and a DATE CHECK box naming the 28 November and earlier stories that
were deliberately left out. Every story carries its source, and every
illustration is drawn in code.

This program does the one thing the graded run needs: copy that PNG
into the output directory. Standard library only, no network, and the
same bytes on every run. Before it exits it checks the copy really is
a PNG and fits the competition's 1 MiB cap, so a broken copy fails
loudly instead of reaching the judge.
"""

import os
import shutil
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def copy_entry(src: Path, dst: Path) -> None:
    """Copy the shipped PNG to the output path, then validate the copy."""
    shutil.copyfile(src, dst)
    with dst.open("rb") as fh:
        if fh.read(len(PNG_MAGIC)) != PNG_MAGIC:
            dst.unlink()
            sys.exit("entry.png is not a PNG file")
    size = dst.stat().st_size
    if size > MAX_BYTES:
        dst.unlink()
        sys.exit(f"entry.png is {size} bytes, larger than 1 MiB")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    here = Path(__file__).resolve().parent
    copy_entry(here / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
