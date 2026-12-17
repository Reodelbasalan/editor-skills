"""Draft an Edit Map from a VO transcript, so the editor starts from a full plan instead of a blank page.

Usage:
  python draft_editmap.py <transcript.json> <out editmap.json> [--bpm 124] [--aspect 9:16] [--engine]

transcript.json: tools/transcribe.py output ([{start,end,text,words:[{s,e,w}]}]) or a flat word list ([{s,e,w}]).
Writes rows anchored to words: beat labels (HOOK/PROBLEM/SHIFT/SOLUTION/PROOF/CTA), a sticker + SFX for every keyword it knows,
a punch-in wherever nothing changes for > 3.5 s. Visuals and texts are left as TODO for the editor (they need judgement).
--engine also prints a `stickers=[...]` block for the portfolio engine (projects/*/build/build.py ADS entries).
Then: edit the TODOs, run check_editmap.py, translate to the engine.
"""
import sys as _s; _s.stdout.reconfigure(encoding="utf-8")
import json
import re
import sys
from pathlib import Path

# keyword (regex, lowercase, Taglish) -> (sticker kind, sticker text/emoji, sfx)
KEYWORDS = [
    (r"^(message|messages|inquir|leads?|chat|dm|pm)", ("bubble", "Hi! Available pa po? 😊", "pop2")),
    (r"^(notification|notif|order|orders|booking)", ("notif", "New message", "notif")),
    (r"^(ads?|campaign|boost|facebook|meta)$", ("ui", "Ad results", "ui_click")),
    (r"^(problema|problem|mali|mistake|sayang|wrong|hindi)$", ("x", "", "hit_deep")),
    (r"^(kasama|included|ready|done|tapos|approved|approve)", ("check", "", "click_soft")),
    (r"^(oras|time|busy|araw|daily|everyday|minutes?)", ("emoji", "⏰", "pop")),
    (r"^(pera|sales|kita|benta|profit|roi|budget)", ("emoji", "💰", "pop")),
    (r"^(ai|clone|avatar)$", ("badge", "AI CLONE", "pop_clean")),
    (r"^(team|kami|namin|editors?)$", ("emoji", "👥", "pop")),
    (r"^(idea|strategy|strategi|hooks?|concepts?)", ("emoji", "💡", "pop")),
    (r"^(video|videos|content|creatives?|reels?)$", ("emoji", "🎬", "pop")),
    (r"^(location|branch|lugar|dito|near)", ("pin", "Location", "pop")),
    (r"^\d[\d,]*\+?$", ("counter", "", "counting")),
]
SHIFT = {"pero", "but", "hindi", "actually", "ang", "kaya"}
SOLUTION = {"sa", "with", "kami", "we", "introducing"}
CTA = {"message", "comment", "click", "i-message", "dm", "book", "order"}
PROOF = {"clients", "results", "portfolio", "samples", "natulungan", "proven"}
MAX_GAP = 3.5


def load_words(p):
    d = json.loads(Path(p).read_text(encoding="utf-8"))
    if d and "words" in d[0]:
        return [w for seg in d for w in seg["words"]]
    return d


def clean(w):
    return re.sub(r"[^\w\d+,'-]", "", w.lower()).strip(",")


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__)
        sys.exit(2)
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    words = load_words(a[0])
    bpm = float(opt("--bpm", 0) or 0)
    rows, used = [], set()
    # sentence starts = after a word ending in . ? !
    starts = [0] + [i + 1 for i, w in enumerate(words[:-1]) if re.search(r"[.?!]$", w["w"].strip())]
    nsent = len(starts)
    beat_of = {}
    for k, i in enumerate(starts):
        first = clean(words[i]["w"])
        sent = " ".join(clean(w["w"]) for w in words[i:(starts[k + 1] if k + 1 < nsent else len(words))])
        if k == 0:
            b = "HOOK"
        elif k == nsent - 1 or any(c in sent.split() for c in CTA):
            b = "CTA"
        elif first in SHIFT and k <= 2:
            b = "SHIFT"
        elif any(p in sent.split() for p in PROOF):
            b = "PROOF"
        elif first in SOLUTION or k >= nsent // 2:
            b = "SOLUTION"
        else:
            b = "PROBLEM"
        beat_of[i] = b
    beat = "HOOK"
    for i, w in enumerate(words):
        cw = clean(w["w"])
        if i in beat_of:
            beat = beat_of[i]
            row = {"t": round(w["s"] if i else 0.0, 2), "word": w["w"].strip(), "beat": beat,
                   "visual": "TODO literal shot", "layout": "full", "motion": "punch-in" if i == 0 else "push",
                   "trans": None if i == 0 else "whip", "text": "TODO hook ≤6 words" if i == 0 else "TODO money line",
                   "text_y": 480, "sticker": None,
                   "sfx": ["riser_short", "hit_metal"] if i == 0 else (["whoosh_slice", "impact"] if beat in ("SHIFT", "CTA") else ["whoosh_fast"])}
            if beat == "CTA":
                row.update(sticker={"kind": "arrow"}, text="TODO one-line CTA", sfx=["whoosh_big", "click_button"])
            rows.append(row)
            continue
        for rx, (kind, txt, sfx) in KEYWORDS:
            if re.search(rx, cw) and kind + cw not in used:
                used.add(kind + cw)
                st = {"kind": kind}
                if txt:
                    st["text"] = txt
                if kind == "counter":
                    st["value"] = int(re.sub(r"\D", "", cw) or 0)
                    st["suffix"] = "+" if cw.endswith("+") else ""
                rows.append({"t": round(w["s"], 2), "word": w["w"].strip(), "beat": beat, "sticker": st, "sfx": [sfx]})
                break
    rows.sort(key=lambda r: r["t"])
    # motion first (Del 2026-12-14): stickers >= 5 s apart, max ~6 per 30 s; extra keyword rows become punch-ins (motion)
    dur = round(words[-1]["e"] + 2.5, 2)
    cap = max(3, round(dur / 30 * 6))
    out, last_st, n_st = [], -9, 0
    for r in rows:
        if r.get("sticker") and not r.get("visual") and r.get("note") != "hook change":
            if r["t"] - last_st < 5 or n_st >= cap:
                r = {**r, "sticker": None, "motion": "punch-in"}
            else:
                last_st = r["t"]; n_st += 1
        out.append(r)
    filled = []
    for r, nxt in zip(out, out[1:] + [{"t": dur}]):
        filled.append(r)
        t = r["t"]
        while nxt["t"] - t > MAX_GAP:
            t = round(t + MAX_GAP * 0.8, 2)
            wi = min(words, key=lambda w: abs(w["s"] - t))
            if wi["s"] <= r["t"] or wi["s"] >= nxt["t"]:
                break
            t = round(wi["s"], 2)
            filled.append({"t": t, "word": wi["w"].strip(), "beat": r["beat"], "motion": "punch-in", "sfx": ["whoosh_soft"], "note": "pattern interrupt"})
    if not any(0.3 <= r["t"] <= 1.6 for r in filled[1:]):  # hook law: a second change by 1.5 s
        wi = min(words, key=lambda w: abs(w["s"] - 1.0))
        filled.insert(1, {"t": round(wi["s"], 2), "word": wi["w"].strip(), "beat": "HOOK", "motion": "punch-in",
                          "sticker": {"kind": "TODO hook sticker (x / emoji / notif)"}, "sfx": ["whoosh_slice", "pop"], "note": "hook change"})
    em = {"id": Path(a[1]).stem, "aspect": opt("--aspect", "9:16"), "fps": 30, "bpm": bpm or None, "duration": dur, "rows": filled}
    Path(a[1]).write_text(json.dumps(em, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(filled)} rows, {sum(1 for r in filled if r.get('sticker'))} stickers, {dur}s -> {a[1]}")
    if "--engine" in a:
        print("stickers=[")
        cnt = {}
        for r in filled:
            st = r.get("sticker")
            if not st:
                continue
            n = cnt[r["word"]] = cnt.get(r["word"], 0) + 1
            anchor = f'w:{r["word"]}' + (f"#{n}" if n > 1 else "")
            extra = "".join(f", {k}={json.dumps(v, ensure_ascii=False)}" for k, v in st.items() if k != "kind")
            print(f'    dict(at="{anchor}", kind="{st["kind"]}", x=540, y=900{extra}),')
        print("],")


if __name__ == "__main__":
    main()
