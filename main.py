#!/usr/bin/env python3
"""Entry program: copy the finished front page to the output directory.

The image is drawn by draw.py (PIL, run locally) and shipped in this
repository as entry.png, so this program needs no network, no fonts and
no third-party packages: it writes byte-identical output on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"),
                os.path.join(OUT, "entry.png"))
print("wrote", os.path.join(OUT, "entry.png"))
