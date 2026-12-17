"""Render the Karatula Komiks canvas files (or any edited copy) to PNG for the look check.

Usage:
  python preview_canvas.py <folder with *.dc.html> <out folder> [Name ...]

- Every 200x300 artboard is a CHARACTER: all of them go on one close-up sheet
  (Chars.png, 1.8x on cream, 6 per row) for the face/anatomy pass.
- Every other artboard (Main, Cast, Cast2, Kit, Mundo, sets like Jeep/Sala...) is
  rendered on its own at its $preview size, with <dc-import> expanded.
- Give names to render only those boards (the Chars sheet is made when no names
  are given or when "Chars" is one of them).
Writes <name>.html + <name>.png (2x). Needs Google Chrome at the default path.
"""
import json, re, sys, pathlib, subprocess

src = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])
only = set(sys.argv[3:])
out.mkdir(parents=True, exist_ok=True)
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Bungee&family=Nunito:'
         'wght@400;700;900&display=swap" rel="stylesheet">')


def size_of(name):
    text = (src / f"{name}.dc.html").read_text(encoding="utf-8")
    m = re.search(r"data-props='([^']*)'", text)
    p = json.loads(m.group(1))["$preview"] if m else {"width": 0, "height": 0}
    return p["width"], p["height"]


NAMES = sorted(p.name[:-len(".dc.html")] for p in src.glob("*.dc.html"))
CHARS = [n for n in NAMES if size_of(n) == (200, 300)]
BOARDS = [n for n in NAMES if n not in CHARS]


def body_of(name):
    text = (src / f"{name}.dc.html").read_text(encoding="utf-8")
    return re.search(r"</helmet>\s*(.*)\s*</x-dc>", text, re.S).group(1)


def expand(html, depth=0):
    if depth > 4:
        return html
    return re.sub(r'<dc-import name="(\w+)"[^>]*></dc-import>',
                  lambda m: expand(body_of(m.group(1)), depth + 1), html)


def write(name, inner, w, h, bg=""):
    doc = (f"<!doctype html><html><head><meta charset='utf-8'>{FONTS}<style>body{{margin:0;"
           f"width:{w}px;height:{h}px;overflow:hidden;{bg}}}</style></head><body>{inner}</body></html>")
    page = out / f"{name}.html"
    page.write_text(doc, encoding="utf-8")
    png = out / f"{name}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=2", "--virtual-time-budget=8000",
                    f"--user-data-dir={(out / 'chromeprof').resolve()}", f"--window-size={w},{h}",
                    f"--screenshot={png.resolve()}", page.resolve().as_uri()],
                   check=False, capture_output=True)
    print(png, png.exists())


for n in BOARDS:
    if not only or n in only:
        w, h = size_of(n)
        write(n, expand(body_of(n)), w, h)

if CHARS and (not only or "Chars" in only):
    per = 6
    rows = (len(CHARS) + per - 1) // per
    cells = "".join(
        "<div style='width:400px;height:600px;display:flex;align-items:center;justify-content:center'>"
        f"<div style='transform:scale(1.8)'>{body_of(c)}</div></div>" for c in CHARS)
    write("Chars", cells, 400 * min(per, len(CHARS)), 600 * rows,
          "background:#FFF4DC;display:flex;flex-wrap:wrap")
    print("chars:", ", ".join(CHARS))
