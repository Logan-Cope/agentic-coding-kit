"""Render ship-checklist.md to a one-page Letter PDF with headless Chrome.

Usage (from the repo root): python3 scripts/render-checklist.py
Needs Google Chrome or Chromium. Set CHROME=/path/to/chrome if it isn't found.
"""
import html, os, re, shutil, subprocess, sys, tempfile, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
md = (root / "ship-checklist.md").read_text()

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r" ?\(((?:A|LLM)\d\d(?:, (?:A|LLM)\d\d)*)\)", r' <span class="tag">\1</span>', s)
    return s

title, intro, sections, sources, cur = "", "", [], [], None
in_sources = False
for line in md.splitlines():
    if line.startswith("# "):
        title = line[2:]
    elif line.startswith("## "):
        cur = {"h": line[3:], "items": []}
        sections.append(cur)
    elif line.startswith("- [ ] "):
        cur["items"].append({"text": inline(line[6:]), "check": ""})
    elif line.startswith("  - Check: "):
        cur["items"][-1]["check"] = inline(line[len("  - Check: "):])
    elif line.startswith("**Sources**"):
        in_sources = True
    elif in_sources and line.startswith("- "):
        label, url = line[2:].rsplit(": ", 1)
        sources.append(f'{html.escape(label)}: <a href="{url}">{url.replace("https://", "")}</a>')
    elif line.strip() and title and cur is None and not intro:
        intro = inline(line)

def section(s):
    h = html.escape(s["h"]).replace(' (&quot;', ' <span class="aside">(&quot;').replace('&quot;)', '&quot;)</span>')
    items = "".join(
        f'<li><div class="t">{i["text"]}</div><div class="c"><span class="k">Check</span> {i["check"]}</div></li>'
        for i in s["items"])
    return f"<section><h2>{h}</h2><ul>{items}</ul></section>"

split = 2
left = "".join(section(s) for s in sections[:split])
right = "".join(section(s) for s in sections[split:])
src = " &nbsp;·&nbsp; ".join(sources)

page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<style>
@page {{ size: Letter; margin: 0.36in 0.42in 0.32in; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font: 8.1pt/1.32 -apple-system, "Helvetica Neue", Arial, sans-serif; color: #1b1d21; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
header {{ border-bottom: 2px solid #1b1d21; padding-bottom: 5px; margin-bottom: 6px; }}
.kicker {{ font-size: 7pt; font-weight: 600; color: #2f6b4f; margin-bottom: 2px; }}
h1 {{ font-size: 17pt; line-height: 1.1; margin: 0; letter-spacing: -0.01em; }}
.intro {{ margin: 0 0 7px; color: #3d4148; }}
.cols {{ display: grid; grid-template-columns: 1fr 1fr; gap: 0 18px; }}
section {{ margin-bottom: 6px; }}
h2 {{ font-size: 9pt; margin: 0 0 3px; padding-bottom: 2px; border-bottom: 1px solid #d5d8dd; }}
h2 .aside {{ font-weight: 500; color: #5b616b; font-size: 7.6pt; }}
ul {{ list-style: none; margin: 0; padding: 0; }}
li {{ position: relative; padding-left: 13px; margin: 0 0 4.5px; break-inside: avoid; }}
li::before {{ content: ""; position: absolute; left: 0; top: 1.5px; width: 7.5px; height: 7.5px; border: 1.1px solid #1b1d21; border-radius: 1.5px; }}
.t strong {{ font-weight: 650; }}
.c {{ color: #474c55; margin-top: 1px; }}
.k {{ font-size: 6pt; font-weight: 700; color: #2f6b4f; text-transform: none; letter-spacing: .02em; margin-right: 2px; }}
code {{ font: 7.1pt/1.32 "SF Mono", Menlo, Consolas, monospace; background: #f1f2f4; padding: 0 2px; border-radius: 2px; overflow-wrap: anywhere; }}
.tag {{ font-size: 6.2pt; font-weight: 600; color: #2f6b4f; white-space: nowrap; }}
footer {{ margin-top: 3px; border-top: 1px solid #d5d8dd; padding-top: 4px; font-size: 6.3pt; color: #5b616b; }}
footer a {{ color: #2f6b4f; text-decoration: none; }}
.by {{ margin-top: 3px; display: flex; justify-content: space-between; }}
</style></head><body>
<header><div class="kicker">The "eyes open" agentic coding kit</div><h1>{html.escape(title)}</h1></header>
<p class="intro">{intro}</p>
<div class="cols"><div>{left}</div><div>{right}</div></div>
<footer><strong>Sources</strong> &nbsp; {src}
<div class="by"><span>Built by Logan Cope / Kings Flow, kingsflow.co</span><span>YouTube: @logancope21</span></div></footer>
</body></html>"""

chrome = os.environ.get("CHROME") or next(
    (c for c in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                 shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")]
     if c and os.path.exists(c)), None)
if not chrome:
    sys.exit("Chrome or Chromium not found. Set CHROME=/path/to/chrome.")

with tempfile.TemporaryDirectory() as tmp:
    src_html = pathlib.Path(tmp) / "ship-checklist.html"
    src_html.write_text(page)
    subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={root / 'ship-checklist.pdf'}", src_html.as_uri()],
                   check=True, capture_output=True)
print("wrote", root / "ship-checklist.pdf")
