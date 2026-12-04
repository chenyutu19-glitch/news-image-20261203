#!/usr/bin/env python3
"""Write one image summing up 3 December 2026 world news to /output/entry.png.

The image is bundled as entry.png (1024x1024, under 1 MiB). This program
copies it byte for byte, with no network access, so two runs write
identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst}")


if __name__ == "__main__":
    main()
