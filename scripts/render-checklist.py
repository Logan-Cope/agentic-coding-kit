"""Render ship-checklist.md to the one-page Letter PDF (ship-checklist.pdf) and assets/ship-checklist.png.

Usage (from the repo root): uv run --with playwright --with pillow python scripts/render-checklist.py
Or: pip install playwright pillow && playwright install chromium, then python3 scripts/render-checklist.py.
The page is built from ship-checklist.md by assets/src/pages.py and rendered by assets/src/render.py,
which also renders the README images (run it with no arguments for all of them).
"""
import pathlib, sys

src = pathlib.Path(__file__).resolve().parent.parent / "assets" / "src"
sys.path.insert(0, str(src))
import render  # noqa: E402

render.main(["ship-checklist"])
