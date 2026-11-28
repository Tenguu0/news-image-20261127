#!/usr/bin/env python3
"""Ship the finished front page for news-image-20261127.

The entry image is drawn once, by build_page.py, and held in this
repository as entry.png. This program only carries that file to the
directory the grader names, so the output is byte-identical on every
run: no network, no clock, no randomness, nothing drawn here.
"""
from os import environ
from pathlib import Path
from shutil import copyfile

IMAGE_NAME = "entry.png"
OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"


def ship() -> int:
    here = Path(__file__).resolve().parent
    source = here / IMAGE_NAME
    if not source.is_file():
        print("missing entry image next to main.py: %s" % source)
        return 2
    target_dir = Path(environ.get(OUTPUT_ENV, "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    destination = target_dir / IMAGE_NAME
    copyfile(source, destination)
    print("wrote %s (%d bytes)" % (destination, destination.stat().st_size))
    return 0


raise SystemExit(ship())
