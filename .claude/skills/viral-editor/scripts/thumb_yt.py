"""YouTube-style thumbnail (Del 2026-12-15: "parang pang-YT na looks", approved + polished same day), any brand/client.

python thumb_yt.py --video <clean clip> --at <sec> --lines "LEGIT" "BA 'TO?" --accent "#FFC83D" --brand "#C8141C" \
    [--logo <logo.png>] [--font <ttf>] [--emoji 🧯] [--badge "3 CHECKS"] [--arrow] [--size 1080x1920|1280x720] --out <jpg>
    [--subject <png with alpha or image to cut out>]   (default: cut the subject out of the frame)

Look: dark saturated background (brand glow behind the subject, soft accent rays, deep vignette), the SUBJECT CUT OUT big
(alpha eroded + feathered so no halo) with a clean white outline, accent rim light + glow and a drop shadow, 2-3 HUGE words
that fill the width (tight leading, heavy black stroke + 3D extrude, white / accent gradient with bevel, tilted), a glossy
3D badge placed where it does not cover the subject, optional emoji, a fat curved arrow that stops at the subject's edge,
a small logo in a free corner. Cutout = rembg isnet-general-use (Apache-2.0); never the bria model (non-commercial).
Client colors/logo/font only; no fake proof, no price unless the ad says it.
"""
import argparse
import math
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
os.environ.setdefault("U2NET_HOME", os.path.join(os.path.expanduser("~"), ".rembg", "models"))
ROOT = os.environ.get("STUDIO_ROOT", str(__import__("pathlib").Path(__file__).resolve().parents[4]))
DEF_FONT = os.path.join(ROOT, "assets", "fonts", "Poppins-Black.ttf")
EMOJI_FONT = r"C:\Windows\Fonts\seguiemj.ttf"

ap = argparse.ArgumentParser()
ap.add_argument("--video", required=True)
ap.add_argument("--at", type=float, default=1.0)
ap.add_argument("--lines", nargs="+", required=True)
ap.add_argument("--accent", default="#FFD400")
ap.add_argument("--brand", default="#D7141C")
ap.add_argument("--logo", default="")
ap.add_argument("--font", default=DEF_FONT)
ap.add_argument("--emoji", default="")
ap.add_argument("--badge", default="")
ap.add_argument("--arrow", action="store_true")
ap.add_argument("--subject", default="")
ap.add_argument("--size", default="1080x1920")
ap.add_argument("--out", required=True)
a = ap.parse_args()
W, H = map(int, a.size.lower().split("x"))
WIDE = W > H
S = min(W, H) / 1080 if not WIDE else H / 720
hexc = lambda h: tuple(int(h.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
ACC, BR = hexc(a.accent), hexc(a.brand)
mix = lambda c1, c2, t: tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
WHITE, BLACK = (255, 255, 255), (0, 0, 0)


def font(size):
    try:
        return ImageFont.truetype(a.font, int(size))
    except OSError:
        return ImageFont.truetype(DEF_FONT, int(size))


def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def lmask(arr):
    return Image.fromarray(np.clip(arr * 255, 0, 255).astype(np.uint8), "L")


def solid(col, size=None):
    return Image.new("RGB", size or (W, H), col)


# frame
tmp = os.path.join(tempfile.gettempdir(), "_thumbyt_frame.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a.at), "-i", a.video, "-frames:v", "1", tmp], check=True)
fr = Image.open(tmp).convert("RGB")
cx, cy = (int(W * 0.70), int(H * 0.55)) if WIDE else (W // 2, int(H * 0.66))
R = max(W, H) * 0.55
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
dist = np.sqrt(((xx - cx) / R) ** 2 + ((yy - cy) / R) ** 2)

# 1. background: blurred frame pushed toward a dark brand tone (no muddy greys), brand glow + hot core behind the
#    subject, soft accent rays that fade at the centre and the edges, deep elliptical vignette
bg = cover(fr, W, H).filter(ImageFilter.GaussianBlur(int(30 * S)))
bg = ImageEnhance.Contrast(ImageEnhance.Color(bg).enhance(1.6)).enhance(1.15)
bg = ImageEnhance.Brightness(bg).enhance(0.55)
bg = Image.blend(bg, solid(mix(BR, BLACK, 0.8)), 0.40)
bg = Image.composite(solid(BR), bg, lmask(np.clip(1 - dist, 0, 1) ** 1.5 * 0.88))
bg = Image.composite(solid(mix(BR, WHITE, 0.35)), bg, lmask(np.clip(1 - dist / 0.42, 0, 1) ** 2 * 0.45))
ang = np.arctan2(yy - cy, xx - cx)
ray = np.clip((np.cos(ang * 16) - 0.55) / 0.45, 0, 1)
bg = Image.composite(solid(ACC), bg, lmask(ray * 0.20 * np.clip(dist * 2.2, 0, 1) * np.clip(1.5 - dist, 0, 1)))
vd = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
bg = Image.composite(solid(BLACK), bg, lmask(np.clip((vd - 0.50) / 0.75, 0, 1) ** 1.4 * 0.92))

# 2. subject cutout: erode + feather the matte (kills the plastic-wrap halo), white outline, accent rim + glow, shadow
if a.subject and a.subject.lower().endswith(".png") and Image.open(a.subject).mode == "RGBA":
    cut = Image.open(a.subject).convert("RGBA")
else:
    from rembg import new_session, remove
    src = Image.open(a.subject).convert("RGB") if a.subject else fr
    cut = remove(src, session=new_session("isnet-general-use"))
# drop stray specks (crumbs, plate bits): keep blobs >= 4% of the biggest one
_m = (np.asarray(cut.split()[3]) > 40).astype(np.uint8)
try:
    from scipy import ndimage
    lab, nlab = ndimage.label(ndimage.binary_closing(_m, iterations=3))
    if nlab > 1:
        sizes = ndimage.sum(_m, lab, range(1, nlab + 1))
        keep = np.isin(lab, 1 + np.nonzero(sizes >= sizes.max() * 0.04)[0])
        cut.putalpha(Image.fromarray((np.asarray(cut.split()[3]) * keep).astype(np.uint8), "L"))
except ImportError:
    pass
bbox = cut.split()[3].point(lambda v: 255 if v > 40 else 0).getbbox()
cut = cut.crop(bbox)
cut = ImageEnhance.Contrast(cut).enhance(1.15)
cut = ImageEnhance.Color(cut).enhance(1.25)
target_h = H * (0.80 if WIDE else (0.58 if a.badge else 0.62))
target_w = W * (0.50 if WIDE else 0.92)
s = min(target_h / cut.height, target_w / cut.width)
cut = cut.resize((int(cut.width * s), int(cut.height * s)), Image.LANCZOS)
al = cut.split()[3].point(lambda v: 0 if v < 48 else v)
for _ in range(2 if S >= 0.9 else 1):
    al = al.filter(ImageFilter.MinFilter(3))
al = al.filter(ImageFilter.GaussianBlur(0.9 * S))
cut.putalpha(al)
ow = int(15 * S)
outline = al.filter(ImageFilter.MaxFilter(ow * 2 + 1)).filter(ImageFilter.GaussianBlur(3 * S))
outline = outline.point(lambda v: 255 if v > 110 else 0).filter(ImageFilter.GaussianBlur(1.2))
px = int(W * 0.98 - cut.width) if WIDE else (W - cut.width) // 2
if not WIDE and a.badge and cut.width < W * 0.78:   # 9:16: slide the subject right so the badge gets a clear lane
    px = int(W * 0.98 - cut.width)
py = int(H - cut.height - (0.02 if WIDE else 0.05) * H)
subj = Image.new("L", (W, H), 0)
subj.paste(outline, (px, py))
SUBJ = np.asarray(subj, dtype=np.float32) / 255
# rim light: the inner edge of the subject picks up the accent colour
edge = ImageChops.subtract(al, al.filter(ImageFilter.MinFilter(int(5 * S) * 2 + 1))).filter(ImageFilter.GaussianBlur(4 * S))
rim = ImageChops.screen(cut.convert("RGB"), solid(ACC, cut.size))
cut = Image.composite(Image.merge("RGBA", (*rim.split(), al)), cut, edge.point(lambda v: int(v * 0.55)))
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
shadow.paste((0, 0, 0, 200), (px + int(20 * S), py + int(26 * S)), outline)
shadow = shadow.filter(ImageFilter.GaussianBlur(int(20 * S)))
im = bg.convert("RGBA")
im = Image.alpha_composite(im, shadow)
for grow, blur, alpha in ((ow * 3, 48, 210), (ow, 14, 255)):   # wide soft glow + tight hot rim
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gl.paste(ACC + (alpha,), (px, py), outline.filter(ImageFilter.MaxFilter(grow // 2 * 2 + 1)))
    im = Image.alpha_composite(im, gl.filter(ImageFilter.GaussianBlur(int(blur * S))))
im.paste(Image.new("RGBA", outline.size, WHITE + (255,)), (px, py), outline)
im.alpha_composite(cut, (px, py))

# 3. logo first (top corner that does not touch the subject), then the headline below it
logo_box = None
if a.logo and os.path.exists(a.logo):
    lg = Image.open(a.logo).convert("RGBA")
    lw = int((120 if WIDE else 150) * S)
    lg = lg.resize((lw, max(1, int(lg.height * lw / lg.width))), Image.LANCZOS)
    m = int(28 * S)
    corners = [(m, m), (W - lw - m, m), (m, H - lg.height - m), (W - lw - m, H - lg.height - m)]
    lx, ly = min(corners, key=lambda c: SUBJ[c[1]:c[1] + lg.height, c[0]:c[0] + lw].mean())
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 160), (lx + int(4 * S), ly + int(5 * S)), lg.split()[3])
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6 * S)))
    im.alpha_composite(lg, (lx, ly))
    logo_box = (lx, ly, lx + lw, ly + lg.height)


def word_layer(line, size, col, tilt):
    """Text with heavy stroke, 3D extrude, soft shadow and a vertical gradient fill with bevel."""
    f = font(size)
    sw = max(3, int(size * 0.075))
    ex = max(2, int(size * 0.05))
    bb = f.getbbox(line, stroke_width=sw)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad = sw + ex + int(20 * S)
    lw_, lh_ = tw + 2 * pad, th + 2 * pad
    org = (pad - bb[0], pad - bb[1])

    def mask(stroke):
        mk = Image.new("L", (lw_, lh_), 0)
        ImageDraw.Draw(mk).text(org, line, font=f, fill=255, stroke_width=stroke, stroke_fill=255)
        return mk
    ms, mf = mask(sw), mask(0)
    lay = Image.new("RGBA", (lw_, lh_), (0, 0, 0, 0))
    sh = Image.new("RGBA", (lw_, lh_), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 170), (ex + int(6 * S), ex + int(10 * S)), ms)
    lay = Image.alpha_composite(lay, sh.filter(ImageFilter.GaussianBlur(10 * S)))
    for k in range(ex, 0, -1):                       # extrude: stacked dark copies down-right
        lay.paste((14, 14, 14, 255), (k, k), ms)
    lay.paste((0, 0, 0, 255), (0, 0), ms)
    fb = f.getbbox(line)
    t0, t1 = org[1] + fb[1], org[1] + fb[3]
    g = np.clip((np.arange(lh_, dtype=np.float32) - t0) / max(1, t1 - t0), 0, 1)
    if col == WHITE:
        top, mid, bot = WHITE, (250, 250, 252), (205, 212, 225)
    else:
        top, mid, bot = mix(col, WHITE, 0.55), col, mix(col, (120, 40, 0), 0.30)
    stops = np.array([top, mid, bot], np.float32)
    rows = np.where(g[:, None] < 0.45, stops[0] + (stops[1] - stops[0]) * (g[:, None] / 0.45),
                    stops[1] + (stops[2] - stops[1]) * ((g[:, None] - 0.45) / 0.55))
    grad = Image.fromarray(np.repeat(rows[:, None, :], lw_, axis=1).astype(np.uint8), "RGB")
    off = max(2, int(size * 0.035))
    top_band = ImageChops.subtract(mf, ImageChops.offset(mf, 0, off)).filter(ImageFilter.GaussianBlur(1.5))
    bot_band = ImageChops.subtract(mf, ImageChops.offset(mf, 0, -off)).filter(ImageFilter.GaussianBlur(1.5))
    grad = Image.composite(solid(WHITE, grad.size), grad, top_band.point(lambda v: int(v * 0.55)))
    grad = Image.composite(solid(mix(bot, BLACK, 0.45), grad.size), grad, bot_band.point(lambda v: int(v * 0.65)))
    lay.paste(grad.convert("RGBA"), (0, 0), mf)
    w0, h0 = lay.size
    lay = lay.rotate(tilt, resample=Image.BICUBIC, expand=True)
    # where the glyph top-left sits inside the rotated layer (approx.: centre-preserving rotation)
    return lay, (lay.width - w0) // 2 + pad, (lay.height - h0) // 2 + org[1] + fb[1], fb[3] - fb[1]


n = len(a.lines)
box_w = W * (0.56 if WIDE else 0.95)
avail_h = H * (0.41 if WIDE else 0.27)
y = int(H * (0.15 if WIDE else 0.18))
if logo_box and logo_box[0] < box_w + W * 0.03 and logo_box[1] < H * 0.5:
    y = max(y, logo_box[3] + int(14 * S))
text_box = [W, H, 0, 0]
for i, line in enumerate(a.lines):
    size = min((240 if WIDE else 330) * S, avail_h / (n * 0.74))
    tilt = 3.5 if i % 2 == 0 else -2
    while size > 40:
        sw = max(3, int(size * 0.075))
        b = font(size).getbbox(line, stroke_width=sw)
        rw = (b[2] - b[0]) * math.cos(math.radians(abs(tilt))) + (b[3] - b[1]) * math.sin(math.radians(abs(tilt)))
        if rw <= box_w:
            break
        size -= 3
    lay, ox, oy, cap = word_layer(line, size, WHITE if i % 2 == 0 else ACC, tilt)
    x = int(W * 0.03) if WIDE else (W - lay.width) // 2
    im.alpha_composite(lay, (max(0, x), max(0, y - oy)))
    text_box = [min(text_box[0], max(0, x) + ox), min(text_box[1], y), max(text_box[2], max(0, x) + lay.width - ox),
                max(text_box[3], y + cap)]
    y += int(cap * 1.16)                              # tight leading: strokes nearly touch

# 4. badge (glossy 3D coin, placed where it covers the least subject/text), arrow, emoji
d = ImageDraw.Draw(im)
badge_c = None
if a.badge:
    r = int((106 if WIDE else 118) * S)
    TXT = np.zeros((H, W), np.float32)
    TXT[text_box[1]:text_box[3], text_box[0]:text_box[2]] = 1
    occ = SUBJ + TXT
    if WIDE:
        cands = [(int(W * fx), int(H * fy)) for fx in (0.13, 0.20, 0.30, 0.42) for fy in (0.82, 0.74)]
    else:
        cands = [(int(W * fx), int(H * fy)) for fy in (0.58, 0.50, 0.66, 0.74, 0.82) for fx in (0.17, 0.83)]
    disk = (np.mgrid[-r:r, -r:r] ** 2).sum(0) <= r * r

    def cost(c):
        x0, y0 = c[0] - r, c[1] - r
        reg = occ[max(0, y0):y0 + 2 * r, max(0, x0):x0 + 2 * r]
        dk = disk[max(0, -y0):max(0, -y0) + reg.shape[0], max(0, -x0):max(0, -x0) + reg.shape[1]]
        return (reg * dk).sum() / disk.sum()
    bx, by = min(cands, key=lambda c: cost(c) + 0.001 * cands.index(c))
    badge_c = (bx, by)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((bx - r + 10 * S, by - r + 16 * S, bx + r + 10 * S, by + r + 16 * S), fill=(0, 0, 0, 190))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(14 * S)))
    d = ImageDraw.Draw(im)
    d.ellipse((bx - r - 9 * S, by - r - 9 * S + 6 * S, bx + r + 9 * S, by + r + 9 * S + 6 * S), fill=mix(BR, BLACK, 0.6))
    d.ellipse((bx - r - 9 * S, by - r - 9 * S, bx + r + 9 * S, by + r + 9 * S), fill=BLACK)
    by_, bx_ = np.mgrid[-r:r, -r:r].astype(np.float32)
    dd = np.sqrt(((bx_ + r * 0.35) / (r * 1.7)) ** 2 + ((by_ + r * 0.40) / (r * 1.7)) ** 2)
    t = np.clip(dd, 0, 1)[..., None]
    c0, c1 = np.array(mix(BR, WHITE, 0.30), np.float32), np.array(mix(BR, BLACK, 0.35), np.float32)
    coin = Image.fromarray((c0 + (c1 - c0) * t).astype(np.uint8), "RGB")
    cm = Image.new("L", (2 * r, 2 * r), 0)
    ImageDraw.Draw(cm).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
    im.paste(coin, (bx - r, by - r), cm)
    gloss = Image.new("L", (2 * r, 2 * r), 0)
    ImageDraw.Draw(gloss).ellipse((r * 0.22, r * 0.08, r * 1.78, r * 1.0), fill=70)
    gloss = ImageChops.multiply(gloss.filter(ImageFilter.GaussianBlur(6 * S)), cm)
    im.paste(Image.new("RGB", (2 * r, 2 * r), WHITE), (bx - r, by - r), gloss)
    d = ImageDraw.Draw(im)
    d.ellipse((bx - r, by - r, bx + r, by + r), outline=WHITE, width=int(8 * S))
    words = a.badge.split()[:3]
    fs = (58 if len(words) < 3 else 48) * r / 118
    while fs > 14 and max(font(fs).getbbox(w_)[2] - font(fs).getbbox(w_)[0] for w_ in words) > r * 1.72:
        fs -= 2
    fb, lh = font(fs), fs * 1.12
    for j, wd in enumerate(words):
        b = fb.getbbox(wd)
        tx = bx - (b[2] - b[0]) // 2 - b[0]
        ty = by + (j - (len(words) - 1) / 2) * lh - (b[1] + b[3]) // 2
        d.text((tx + 3 * S, ty + 4 * S), wd, font=fb, fill=mix(BR, BLACK, 0.7))
        d.text((tx, ty), wd, font=fb, fill=WHITE)

if a.arrow:
    left = px + cut.width / 2 > W / 2                # arrow comes from the free side, below the headline
    if WIDE:
        p0 = (min(text_box[2] + W * 0.01, px - W * 0.16), min(text_box[3] + H * 0.13, H * 0.74))
        p2 = (px + cut.width * 0.30, py + cut.height * 0.36)
    else:
        p0 = (W * (0.10 if left else 0.90), max(H * 0.44, text_box[3] + H * 0.05))
        p2 = (px + cut.width * (0.30 if left else 0.70), py + cut.height * 0.24)
    # stop the tip just outside the white outline
    steps = 200
    for k in range(steps + 1):
        t = k / steps
        qx, qy = p0[0] + (p2[0] - p0[0]) * t, p0[1] + (p2[1] - p0[1]) * t
        if 0 <= int(qy) < H and 0 <= int(qx) < W and SUBJ[int(qy), int(qx)] > 0.5:
            p2 = (p0[0] + (p2[0] - p0[0]) * max(0, t - 0.03), p0[1] + (p2[1] - p0[1]) * max(0, t - 0.03))
            break
    L = math.hypot(p2[0] - p0[0], p2[1] - p0[1])
    nx, ny = -(p2[1] - p0[1]) / L, (p2[0] - p0[0]) / L
    bend = 0.22 * L * (1 if (p2[0] > p0[0]) else -1)
    p1 = ((p0[0] + p2[0]) / 2 + nx * bend, (p0[1] + p2[1]) / 2 + ny * bend)
    bez = lambda t: ((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                     (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1])
    hl = 92 * S
    tip = bez(1.0)
    tx_, ty_ = bez(0.97)
    an = math.atan2(tip[1] - ty_, tip[0] - tx_)
    tb = 0.85
    for k in range(101):                              # shaft ends where the head starts
        if math.hypot(bez(k / 100)[0] - tip[0], bez(k / 100)[1] - tip[1]) < hl * 0.75:
            tb = k / 100
            break
    pts = [bez(tb * k / 60) for k in range(61)]

    def head(grow):
        h_ = hl + grow
        return [(tip[0] + grow * 0.9 * math.cos(an), tip[1] + grow * 0.9 * math.sin(an)),
                (tip[0] - h_ * math.cos(an - 0.52), tip[1] - h_ * math.sin(an - 0.52)),
                (tip[0] - h_ * math.cos(an + 0.52), tip[1] - h_ * math.sin(an + 0.52))]
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.line([(x + 8 * S, y + 12 * S) for x, y in pts], fill=(0, 0, 0, 170), width=int(40 * S), joint="curve")
    sd.polygon([(x + 8 * S, y + 12 * S) for x, y in head(14 * S)], fill=(0, 0, 0, 170))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(9 * S)))
    d = ImageDraw.Draw(im)
    for wdt, grow, col in ((int(40 * S), 14 * S, BLACK), (int(24 * S), 0, ACC)):
        d.line(pts, fill=col, width=wdt, joint="curve")
        rr = wdt / 2
        d.ellipse((pts[0][0] - rr, pts[0][1] - rr, pts[0][0] + rr, pts[0][1] + rr), fill=col)
        d.polygon(head(grow), fill=col)
    hi = [(x - 4 * S * math.sin(an), y - 4 * S) for x, y in pts[2:-6]]
    d.line(hi, fill=mix(ACC, WHITE, 0.6), width=max(2, int(6 * S)), joint="curve")

if a.emoji and os.path.exists(EMOJI_FONT):
    fe = ImageFont.truetype(EMOJI_FONT, 109)
    e = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(e).text((10, 10), a.emoji, font=fe, embedded_color=True)
    e = e.resize((int(200 * S), int(200 * S)), Image.LANCZOS).rotate(-12, expand=True)
    es = Image.new("RGBA", e.size, (0, 0, 0, 0))
    es.paste((0, 0, 0, 150), (0, 0), e.split()[3])
    # sits on the top-right corner of the headline, overlapping it a little
    ex = int(min(W - e.width - 10 * S, text_box[2] - e.width * 0.45))
    ey = int(max(H * 0.01, text_box[1] - e.height * 0.62))
    if logo_box and ex < logo_box[2] and ey < logo_box[3]:
        ey = logo_box[3] + int(6 * S)
    im.alpha_composite(es.filter(ImageFilter.GaussianBlur(6 * S)), (ex + int(6 * S), ey + int(9 * S)))
    im.alpha_composite(e, (ex, ey))

out = ImageEnhance.Sharpness(im.convert("RGB")).enhance(1.25)
out = ImageEnhance.Contrast(out).enhance(1.04)
out.save(a.out, quality=94)
print("thumbnail ->", a.out)
