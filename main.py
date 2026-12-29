#!/usr/bin/env python3
"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Copies the finished illustration (entry.png, stored beside this file)
to /output/entry.png for the judge. Standard library only.
"""

import os
import shutil
import sys


def source_image():
    """Locate entry.png next to this script, falling back to the bot dir."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "entry.png")
    if os.path.isfile(candidate):
        return candidate
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.getcwd()
    return os.path.join(bot_dir, "entry.png")


def main():
    src = source_image()
    if not os.path.isfile(src):
        print(f"missing source image: {src}", file=sys.stderr)
        return 1
    # Sanity-check the PNG signature before handing it to the judge gate
    # (whole PNG, at most 1024x1024 and 1 MiB; ours is 1024x1024).
    with open(src, "rb") as fh:
        signature = fh.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        print(f"source is not a PNG: {src}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
