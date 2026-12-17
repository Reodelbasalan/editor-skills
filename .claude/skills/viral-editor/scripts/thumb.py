"""Scroll-stopping 9:16 (or 16:9) thumbnail for ANY brand/client, from the video's strongest frame.

python thumb.py --video <mp4> --at <sec> --lines "LEGIT BA" "'TO?" --tag "3 CHECKS BAGO BUMILI" \
    --accent "#FFC83D" --brand "#E31B23" --logo <logo.png> [--font <headline.ttf>] [--emoji 🧯] [--zoom 1.25 --focus 0.5,0.55]
    [--arrow] [--size 1080x1920] --out "<Title> vN thumbnail.jpg"

Recipe (Del 2026-11-16 + 2026-12-15 "super catchy"): punch-in on the subject (zoom/focus), contrast + saturation
boost, dark top/bottom gradient and vignette, logo, HUGE 2-line headline (line 1 white with a thick black stroke and
drop shadow, line 2 in the accent color on a brand-color pill, slightly tilted), tag pill, optional big emoji and
hand-drawn-style arrow/circle onto the subject, thick brand-color frame with an accent inner line.
Text stays in the safe zone (y 480-1440 on 1920). Uses the client's colors/logo/font (brand.json) — never Viral's on a
client. No price unless the ad itself says it; no fake proof.
"""
import argparse
import math
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.environ.get("STUDIO_ROOT", str(__import__("pathlib").Path(__file__).resolve().parents[4]))
DEF_FONT = os.path.join(ROOT, "assets", "fonts", "Poppins-Black.ttf")
EMOJI_FONT = r"C:\Windows\Fonts\seguiemj.ttf"

ap = argparse.ArgumentParser()
ap.add_argument("--video", required=True)
ap.add_argument("--at", type=float, default=1.0)
ap.add_argument("--lines", nargs="+", required=True)
ap.add_argument("--tag", default="")
ap.add_argument("--accent", default="#FFC20E")
ap.add_argument("--brand", default="#111111")
ap.add_argument("--logo", default="")
ap.add_argument("--font", default=DEF_FONT)
ap.add_argument("--emoji", default="")
ap.add_argument("--zoom", type=float, default=1.2)
ap.add_argument("--focus", default="0.5,0.55", help="subject center as x,y fractions of the frame")
ap.add_argument("--place", type=float, default=0.5, help="where the subject lands in the output (y fraction); 0.78 = under the text")
ap.add_argument("--arrow", action="store_true", help="draw an accent arrow + circle onto the subject")
ap.add_argument("--size", default="1080x1920")
ap.add_argument("--out", required=True)
a = ap.parse_args()
W, H = map(int, a.size.lower().split("x"))
S = W / 1080 if H > W else H / 1080  # scale factor vs the 1080-wide design
hexc = lambda h: tuple(int(h.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
ACC, BR = hexc(a.accent), hexc(a.brand)
fx, fy = map(float, a.focus.split(","))

# 1. frame: punch-in on the subject
tmp = os.path.join(tempfile.gettempdir(), "_thumb_frame.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a.at), "-i", a.video, "-frames:v", "1", tmp], check=True)
im = Image.open(tmp).convert("RGB")
s = max(W / im.width, H / im.height) * a.zoom
im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
x = min(max(int(im.width * fx - W / 2), 0), im.width - W)
y = min(max(int(im.height * fy - H * a.place), 0), im.height - H)
im = im.crop((x, y, x + W, y + H))
im = ImageEnhance.Contrast(im).enhance(1.18)
im = ImageEnhance.Color(im).enhance(1.25)
im = ImageEnhance.Sharpness(im).enhance(1.4)

# 2. dark gradients top/bottom + vignette so the text pops
mask = Image.new("L", (W, H))
md = mask.load()
for yy in range(H):
    top = max(0.0, (0.40 * H - yy) / (0.40 * H))
    bot = max(0.0, (yy - 0.70 * H) / (0.30 * H))
    v = int(255 * min(0.88, max(top, bot) * 0.9))
    for xx in range(0, W, 1):
        dx = abs(xx - W / 2) / (W / 2)
        md[xx, yy] = min(255, v + int(90 * dx ** 3))
im = Image.composite(Image.new("RGB", (W, H), (8, 6, 6)), im, mask)
d = ImageDraw.Draw(im)


def font(size, path=a.font):
    try:
        return ImageFont.truetype(path, int(size))
    except OSError:
        return ImageFont.truetype(DEF_FONT, int(size))


def fit(text, max_w, start):
    size = start
    while size > 40 * S:
        f = font(size)
        if f.getbbox(text)[2] - f.getbbox(text)[0] <= max_w:
            return f
        size -= 4
    return font(size)


# 3. logo
yc = int((0.25 if H > W else 0.08) * H)
if a.logo and os.path.exists(a.logo):
    lg = Image.open(a.logo).convert("RGBA")
    lw = int(230 * S)
    lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
    im.paste(lg, ((W - lw) // 2, yc), lg)
    yc += lg.height + int(30 * S)

# 4. headline: line 1 white + black stroke + shadow; last line accent on a tilted brand pill
for i, line in enumerate(a.lines):
    last = i == len(a.lines) - 1
    f = fit(line, W * 0.88, (190 if last else 165) * S)
    bb = f.getbbox(line)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    if last and len(a.lines) > 1:
        pad = int(34 * S)
        layer = Image.new("RGBA", (tw + 2 * pad + 40, th + 2 * pad + 40), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle((20, 20, 20 + tw + 2 * pad, 20 + th + 2 * pad), int(30 * S), fill=BR + (255,), outline=(255, 255, 255, 255), width=int(7 * S))
        ld.text((20 + pad - bb[0], 20 + pad - bb[1]), line, font=f, fill=ACC + (255,))
        layer = layer.rotate(-3, resample=Image.BICUBIC, expand=True)
        sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
        sh.paste((0, 0, 0, 150), mask=layer.split()[3])
        sh = sh.filter(ImageFilter.GaussianBlur(12))
        px = (W - layer.width) // 2
        im.paste(sh, (px + 10, yc + 14), sh)
        im.paste(layer, (px, yc), layer)
        yc += layer.height + int(10 * S)
    else:
        xx = (W - tw) // 2 - bb[0]
        d.text((xx + int(8 * S), yc + int(10 * S) - bb[1]), line, font=f, fill=(0, 0, 0))
        d.text((xx, yc - bb[1]), line, font=f, fill=(255, 255, 255), stroke_width=int(9 * S), stroke_fill=(0, 0, 0))
        yc += th + int(36 * S)

# 5. tag pill
if a.tag:
    ft = font(50 * S)
    bb = ft.getbbox(a.tag)
    tw = bb[2] - bb[0]
    yc += int(26 * S)
    h = int(92 * S)
    d.rounded_rectangle(((W - tw) // 2 - int(40 * S), yc, (W + tw) // 2 + int(40 * S), yc + h), h // 2, fill=ACC, outline=(0, 0, 0), width=int(4 * S))
    d.text(((W - tw) // 2 - bb[0], yc + h // 2 - (bb[1] + bb[3]) // 2), a.tag, font=ft, fill=(15, 10, 10))
    yc += h

# 6. big emoji + arrow/circle onto the subject (lower half)
sx, sy = int(W * 0.5), int(H * max(a.place, 0.74))
if a.arrow:
    r = int(170 * S)
    d.ellipse((sx - r, sy - r * 0.8, sx + r, sy + r * 0.8), outline=ACC, width=int(12 * S))
    ax0, ay0, ax1, ay1 = int(W * 0.86), int(yc + 60 * S), sx + int(r * 0.75), sy - int(r * 0.7)
    d.line((ax0, ay0, ax1, ay1), fill=ACC, width=int(16 * S))
    ang = math.atan2(ay1 - ay0, ax1 - ax0)
    for da in (2.6, -2.6):
        d.line((ax1, ay1, ax1 + int(60 * S * math.cos(ang + da)), ay1 + int(60 * S * math.sin(ang + da))), fill=ACC, width=int(16 * S))
if a.emoji and os.path.exists(EMOJI_FONT):
    fe = ImageFont.truetype(EMOJI_FONT, 109)  # Segoe emoji renders at fixed strikes; scale after
    e = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(e).text((10, 10), a.emoji, font=fe, embedded_color=True)
    e = e.resize((int(230 * S), int(230 * S)), Image.LANCZOS).rotate(12, expand=True)
    im.paste(e, (int(W * 0.74), int(H * 0.15)), e)

# 7. frame: thick brand + thin accent line
d = ImageDraw.Draw(im)
fw = int(18 * S)
d.rectangle((0, 0, W - 1, H - 1), outline=BR, width=fw)
d.rectangle((fw, fw, W - 1 - fw, H - 1 - fw), outline=ACC, width=int(5 * S))
im.save(a.out, quality=93)
print("thumbnail ->", a.out)
