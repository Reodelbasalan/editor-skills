# B-roll + VO/visual/text/SFX alignment

## Edit Map format (`projects\<job>\work\editmap.json`)
```json
{
  "id": "sell6", "aspect": "9:16", "fps": 30, "bpm": 124, "duration": 28.4,
  "rows": [
    {"t": 0.00, "word": "Business", "beat": "HOOK",
     "visual": "s_man_laptop.mp4", "layout": "full", "motion": "punch-in", "trans": null,
     "text": "Iisang video|pa rin?", "text_y": 480, "sticker": null,
     "sfx": ["riser_short", "hit_metal"], "note": "archetype 2 pain in action"},
    {"t": 1.10, "word": "iisang", "beat": "HOOK",
     "visual": "s_laptop_graphs.mp4", "layout": "full", "motion": "push", "trans": "whip",
     "text": null, "sticker": "red ✕ on the single video", "sfx": ["whoosh_slice", "hit_deep"]}
  ]
}
```
- `t` = the word's start time from the VO transcript (seconds). The visual change lands on `t`; the SFX peak lands on `t` (whooshes peak ~0.12 s in, so start them 0.12 s early).
- One row per *change*. If nothing changes for > 4 s, add a row (zoom change, sticker, b-roll).
- `text` uses `|` for line breaks. `sfx` names are kit names (`reels\public\sfx\kit`).
- The checker (`scripts\check_editmap.py`) reads this file.

## B-roll rules
1. **Literal match.** Map the noun/verb in the VO to the shot: "nag-iisip ka" = person thinking at a laptop; "team" = people working together; "captions" = a caption being typed. If nothing literal exists, make it (free_gen still → animate, screen-record, UI mock) before settling for "nice".
2. **Source priority:** our Viral clips/samples → client-provided footage → screen recordings/UI mocks → Pexels/Mixkit (viewer's side only) → free_gen filler (people-free scenes). Never a stock person as testimonial or "I".
3. **Rhythm:** a new b-roll or layout every 2–4 s, never under 1.2 s. On a list ("hooks, concepts, formats") cut on each item only if each ≥1.2 s; otherwise keep one shot and pop chips per word.
4. **Layouts (vary them; layout change = pattern interrupt without a new clip):** full bleed · band (16:9 clip in the middle with blurred fill, supers above/below) · phone frame (sample ads) · split top/bottom (presenter + proof) · PiP presenter corner · cut-out presenter over b-roll · 2–3 tile grid (portfolio).
5. **Movement on every shot:** slow push 3–6% over the shot, or a punch-in on the key word (108–115%, 4 frames). Static footage reads as a slideshow.
6. **Grade by beat:** cold/desaturated for problem, bright/warm for solution, brand-tinted for offer. The viewer feels the turn.
7. **Continuity:** match screen direction across a whip; cut on motion (hand moving, camera pan) so cuts feel invisible.
8. **Clean:** crop client names/handles, blur notifications, no burnt-in AI text, no watermarks, 30 fps.

## Alignment rules (the heart of "pro" feel)
| Element | Lands on | Tolerance |
|---|---|---|
| Cut / transition midpoint | the first syllable of the anchor word, or the music beat nearest it | beat within ±0.15 s of the word: use the beat |
| Super (text) | first word it summarizes | −2 to 0 frames |
| Keyword highlight in a super | that word | 0 frames |
| Sticker in | the noun it shows | −2 to 0 frames |
| SFX peak | the visual event | ±1 frame (whoosh starts 0.12 s early) |
| Music drop | the SHIFT or the reveal | exact; pre-roll the riser into it |
| Captions | each word's start/end | Whisper timings |

## Beat sync
- Get the BPM + phase of the track (`beat_phase.py` in viral-mkt-package/build). Beat length = 60/BPM.
- Snap transitions to beats when a beat is within ±0.15 s of the anchor word; otherwise keep the word.
- Bigger moments (hook payoff, shift, offer reveal, CTA) on downbeats (bar 1). Put the track's drop on the shift/reveal; use `lpUntil` (low-pass) to keep the hook intimate, then open the music on the solution.

## SFX map (default picks)
| Event | SFX |
|---|---|
| hook open | riser_short → hit_metal / impact |
| whip / slide | whoosh_slice, whoosh_fast |
| zoom-through | zoom_in, whoosh_flyby |
| glitch / AI reveal | glitch2, glitch_tv |
| flash / camera | shutter_quick, camera_flash |
| sticker / chip | pop, pop2, pop_clean (rotate so they don't repeat) |
| checklist tick | click_soft |
| UI / button / cursor | ui_click, click_button |
| notification | notif |
| problem stamp | hit_deep, error |
| number/counter | counting, glitch_count |
| idea / strategy | idea, sparkle |
| offer reveal | impact + bass_drop (layered) |
| typing / caption demo | typing |
| circle / arrow draw | scribble |
| CTA | click_button + ding |

Levels: highlight SFX ≈ voice level (±2 dB over 100 ms) while talking, louder in gaps; small ticks/pops 4–6 dB under; never mask a word. Measure with stems; verify audible after changes.
