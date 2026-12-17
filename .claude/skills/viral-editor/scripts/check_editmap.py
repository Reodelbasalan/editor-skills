"""Check a Viral Edit Map (editmap.json) against the editing rules.

Usage: python check_editmap.py <editmap.json> [--kit <sfx kit dir>]
Prints PASS/WARN/FAIL lines and exits 1 if any FAIL.
"""
import sys as _s; _s.stdout.reconfigure(encoding="utf-8")
import json
import sys
from pathlib import Path

DEFAULT_KIT = Path(__file__).resolve().parents[4] / "reels" / "public" / "sfx" / "kit"
MIN_SHOT = 1.2        # Del: shots under ~1.2 s read as lag
MAX_GAP = 4.0         # pattern interrupt at least every 4 s
HOOK_TEXT_BY = 1.0    # on-screen hook title within the first second
HOOK_CHANGE_BY = 1.6  # first visual change by ~1.5 s
MAX_HOOK_WORDS = 6
MAX_SUPER_WORDS = 7
SAFE_Y = (480, 1440)  # 9:16 key text zone on 1920


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    kit = DEFAULT_KIT
    if "--kit" in args:
        i = args.index("--kit")
        kit = Path(args[i + 1])
        del args[i:i + 2]
    m = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    rows = sorted(m.get("rows", []), key=lambda r: r["t"])
    dur = float(m.get("duration") or (rows[-1]["t"] + 3 if rows else 0))
    vertical = m.get("aspect", "9:16") == "9:16"
    kit_names = {p.stem for p in kit.glob("*.wav")} if kit.exists() else set()
    out = []

    def add(level, msg):
        out.append((level, msg))

    if not rows:
        add("FAIL", "no rows")
    else:
        # hook text
        first_text = next((r for r in rows if r.get("text")), None)
        if not first_text or first_text["t"] > HOOK_TEXT_BY:
            add("FAIL", f"no hook title on screen by {HOOK_TEXT_BY}s")
        else:
            n = len(first_text["text"].replace("|", " ").split())
            add("PASS" if n <= MAX_HOOK_WORDS else "FAIL", f"hook title {n} words (max {MAX_HOOK_WORDS})")
        if rows[0]["t"] > 0.05:
            add("FAIL", "first row must start at 0 (frame 0 already moving)")
        if not rows[0].get("sfx"):
            add("WARN", "no sound on the hook open (riser/hit)")
        changes = [r for r in rows[1:] if r.get("visual") or r.get("sticker") or r.get("trans") or r.get("motion")]
        if not changes or changes[0]["t"] > HOOK_CHANGE_BY:
            add("FAIL", f"no visual change by {HOOK_CHANGE_BY}s")

        # shot lengths (visual rows only)
        vis = [r for r in rows if r.get("visual")]
        for a, b in zip(vis, vis[1:] + [None]):
            end = b["t"] if b else dur
            ln = end - a["t"]
            if ln < MIN_SHOT - 1e-6:
                add("FAIL", f"shot at {a['t']:.2f}s ({a.get('word')}) is {ln:.2f}s < {MIN_SHOT}s")

        # pattern interrupts
        times = [r["t"] for r in rows] + [dur]
        for a, b in zip(times, times[1:]):
            if b - a > MAX_GAP:
                add("FAIL", f"dead window {a:.2f}-{b:.2f}s ({b - a:.1f}s) - add a change")

        # per-row checks
        clips = {}
        for r in rows:
            tag = f"{r['t']:.2f}s {r.get('word', '')}"
            changed = r.get("trans") or r.get("sticker") or (r.get("visual") and r is not rows[0])
            if changed and not r.get("sfx"):
                add("FAIL", f"{tag}: change with no SFX")
            for s in r.get("sfx") or []:
                if kit_names and s not in kit_names:
                    add("WARN", f"{tag}: SFX '{s}' not in kit")
            if r.get("text"):
                n = len(r["text"].replace("|", " ").split())
                if n > MAX_SUPER_WORDS:
                    add("WARN", f"{tag}: super has {n} words - cut to the money line")
                y = r.get("text_y")
                if vertical and y is not None and not (SAFE_Y[0] <= y <= SAFE_Y[1]):
                    add("FAIL", f"{tag}: text y={y} outside safe zone {SAFE_Y}")
            if r.get("visual") and not str(r["visual"]).startswith("TODO"):
                key = (r["visual"], r.get("clip"))
                if key in clips:
                    add("WARN", f"{tag}: same clip/range reused (first at {clips[key]:.2f}s)")
                clips.setdefault(key, r["t"])
            if "price" in (r.get("text") or "").lower() or "₱" in (r.get("text") or ""):
                add("FAIL", f"{tag}: price on screen (no prices in videos)")

        # SFX on every line: no stretch > 1.8 s without a sound (Del 2026-12-07)
        st_ = sorted(r["t"] for r in rows if r.get("sfx"))
        for p_, q_ in zip(st_, st_[1:]):
            if q_ - p_ > 1.8:
                add("WARN", f"{p_:.2f}-{q_:.2f}s: {q_ - p_:.1f}s with no SFX (lineSfx=True fills it in the portfolio engine)")
        # stickers on screen at once (assume 2.5 s life unless 'until')
        st = [(r["t"], r.get("until", r["t"] + 2.5)) for r in rows if r.get("sticker")]
        for t, _ in st:
            live = sum(1 for a, b in st if a <= t < b)
            if live > 1:
                add("WARN", f"{t:.2f}s: {live} stickers on screen (max 1, motion first)")
                break
        dur_ = max([r["t"] for r in rows] + [1])
        cap_ = max(3, round(dur_ / 30 * 6))
        if len(st) > cap_:
            add("FAIL", f"{len(st)} stickers in {dur_:.0f}s (max {cap_}: 4-6 per 30 s, Del 2026-12-14); turn the rest into motion")

        # beats present
        beats = {r.get("beat") for r in rows}
        for b in ("HOOK", "CTA"):
            if b not in beats:
                add("WARN", f"no {b} beat labelled")

        # tail CTA
        last_text = [r for r in rows if r.get("text") and r["t"] >= dur - 3]
        if not last_text:
            add("WARN", "no CTA text in the last 3 s")

    fails = sum(1 for l, _ in out if l == "FAIL")
    todo = sum(1 for r in rows for k in ("visual", "text") if str(r.get(k) or "").startswith("TODO"))
    if todo:
        add("WARN", f"{todo} TODO fields left (visual/text)")
    for l, msg in out:
        print(f"{l:4}  {msg}")
    print(f"\n{len(rows)} rows, {dur:.1f}s, {fails} FAIL, {sum(1 for l, _ in out if l == 'WARN')} WARN")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
