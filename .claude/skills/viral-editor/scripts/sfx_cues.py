"""SFX source check + cue list for the editor.

python sfx_cues.py <project_dir> <id> [--manual]

- Lists which SFX libraries this PC has: the kit (reels/public/sfx/kit), the purchased CapCut Text Style pack
  (assets/sfx, Spanish-named folders), viral10k (assets/sfx/viral10k), mixkit (assets/sfx/mixkit).
- Writes <project>/work/<id>_sfx_cues.csv: time (s, timecode at 30 fps), sound, level, why, so an editor can drop
  the same sounds by hand in CapCut/Premiere (CapCut's own in-app SFX are fine there, inside CapCut).
- --manual: the editor wants to place SFX by hand; also strips the SFX from <id>_audio.json so mix.py renders
  VO + music only (foley kept). Re-run build.py to bring the auto SFX back.
Missing kit files are skipped by mix.py with a "missing sfx" line, so a PC without the kit still renders.
"""
import csv
import json
import os
import sys

ROOT = os.environ.get("STUDIO_ROOT", str(__import__("pathlib").Path(__file__).resolve().parents[4]))
sys.stdout.reconfigure(encoding="utf-8")

proj, ad_id = sys.argv[1], sys.argv[2]
manual = "--manual" in sys.argv
libs = {
    "kit (auto SFX)": os.path.join(ROOT, "reels", "public", "sfx", "kit"),
    "CapCut Text Style pack": os.path.join(ROOT, "assets", "sfx"),
    "viral10k": os.path.join(ROOT, "assets", "sfx", "viral10k"),
    "mixkit": os.path.join(ROOT, "assets", "sfx", "mixkit"),
}
for name, path in libs.items():
    n = sum(len(f) for _, _, f in os.walk(path)) if os.path.isdir(path) else 0
    print(f"{'OK ' if n else '-- '}{name}: {n} files" + ("" if n else " (not on this PC)"))

ap = os.path.join(proj, "work", f"{ad_id}_audio.json")
A = json.load(open(ap, encoding="utf-8"))
WHY = {"whoosh": "transition / line start", "pop": "sticker or text pop", "click": "UI / list item", "snap": "line accent",
       "hit": "reveal", "impact": "reveal", "riser": "build into the shift", "cash": "money word", "ding": "check / done",
       "notif": "notification card", "glitch": "glitch cut", "shutter": "photo / flash"}
out = os.path.join(proj, "work", f"{ad_id}_sfx_cues.csv")
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["time_s", "timecode_30fps", "sound", "level_db", "why"])
    for e in sorted(A["sfx"], key=lambda e: e["t"]):
        t = e["t"]; f = round(t * 30)
        why = next((v for k, v in WHY.items() if e["name"].startswith(k)), "accent")
        w.writerow([f"{t:.2f}", f"{f // 1800:02d}:{f // 30 % 60:02d}:{f % 30:02d}", e["name"], e.get("db", 0), why])
print(f"{len(A['sfx'])} cues -> {out}")
if manual:
    A["sfx"] = []
    json.dump(A, open(ap, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("manual mode: auto SFX removed from the mix (re-run build.py to restore)")
