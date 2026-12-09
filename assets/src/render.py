"""Render the kit's images and PDFs from the HTML sources in this folder.

    uv run --with playwright --with pillow python assets/src/render.py         # everything
    uv run --with playwright --with pillow python assets/src/render.py hero    # one or more by name

Or: pip install playwright pillow && playwright install chromium, then python3 assets/src/render.py.
repo-map and ship-checklist are rebuilt from repo-map.md and ship-checklist.md first, so edit the markdown, not the HTML.
"""
import pathlib, sys

from pages import build_checklist, build_repo_map

SRC = pathlib.Path(__file__).resolve().parent
ASSETS = SRC.parent
ROOT = ASSETS.parent

# name: (source, themes, device scale, outputs). README images get a light and a dark version for <picture>.
TARGETS = {
    "hero":           ("hero.html",           ["light", "dark"], 2, "png"),
    "how-it-works":   ("how-it-works.html",   ["light", "dark"], 2, "png"),
    "before-after":   ("before-after.html",   ["light", "dark"], 2, "png"),
    "social-preview": ("social-preview.html", ["light"],         1, "png"),
    "repo-map":       ("repo-map.html",       ["light"],         2, "png+pdf"),
    "ship-checklist": ("ship-checklist.html", ["light"],         2, "png+pdf"),
}
BUILDERS = {"repo-map": build_repo_map, "ship-checklist": build_checklist}


def out_paths(name, theme, kind):
    themed = len(TARGETS[name][1]) > 1
    png = ASSETS / (f"{name}-{theme}.png" if themed else f"{name}.png")
    # The checklist PDF lives at the repo root, where the README and older links point.
    pdf = (ROOT if name == "ship-checklist" else ASSETS) / f"{name}.pdf"
    return png, (pdf if "pdf" in kind else None)


def shrink(png, limit_kb=380):
    """Big flat pages go to a 256-colour palette, which keeps text crisp at a fraction of the size."""
    if png.stat().st_size <= limit_kb * 1024:
        return
    try:
        from PIL import Image
    except ImportError:
        print(f"  {png.name} is over {limit_kb} KB; install pillow to shrink it")
        return
    im = Image.open(png)
    im.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(png, optimize=True)


def main(names):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name in names:
            src, themes, scale, kind = TARGETS[name]
            if name in BUILDERS:
                BUILDERS[name](ROOT, SRC / src)
            for theme in themes:
                page = browser.new_page(device_scale_factor=scale, viewport={"width": 1400, "height": 1000})
                page.goto((SRC / src).as_uri() + f"?theme={theme}")
                page.wait_for_selector("body[data-ready]")
                over = page.evaluate("(() => { const a = document.getElementById('art');"
                                     " return a.scrollHeight - a.clientHeight; })()")
                if over > 0:
                    sys.exit(f"{name}: content runs {over}px past the page. Shorten it or tighten the type.")
                png, pdf = out_paths(name, theme, kind)
                page.locator("#art").screenshot(path=str(png), omit_background=True)
                shrink(png)
                print("wrote", png.relative_to(ROOT), f"{png.stat().st_size // 1024} KB")
                if pdf:
                    page.pdf(path=str(pdf), format="Letter", print_background=True,
                             margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
                    print("wrote", pdf.relative_to(ROOT), f"{pdf.stat().st_size // 1024} KB")
                page.close()
        browser.close()


if __name__ == "__main__":
    asked = sys.argv[1:] or list(TARGETS)
    unknown = [a for a in asked if a not in TARGETS]
    if unknown:
        sys.exit(f"Unknown: {', '.join(unknown)}. Pick from: {', '.join(TARGETS)}")
    main(asked)
