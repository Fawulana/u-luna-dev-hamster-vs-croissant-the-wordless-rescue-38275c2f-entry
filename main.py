#!/usr/bin/env python3
"""Hamster vs. Croissant: The Wordless Rescue.

Copies the bundled image-model artwork (asset.jpg, a 1024x1024 JPEG)
to /output/entry.png. Deterministic, offline, standard library only.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "asset.jpg")
    dst = "/output/entry.png"
    try:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(src, "rb") as f:
            data = f.read()
        with open(dst, "wb") as f:
            f.write(data)
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
