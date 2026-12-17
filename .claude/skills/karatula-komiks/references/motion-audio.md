# Motion + audio rules

## Timing (30 fps master)
- Pose hold minimum 12 frames; a pose change = 3-frame anticipation (small squash opposite direction) → 4-frame move → 2-frame overshoot settle.
- Boing pop-in: scale 0 → 1.12 (6 f) → 0.96 (3 f) → 1 (3 f), with pop SFX on frame 0. Pop-out: scale 1 → 1.08 (2 f) → 0 (4 f), whoosh_soft.
- Idle: body bob 2 px over 40 frames (sine), blink every 2.5–4 s (2 frames closed, randomized per character with a fixed seed), fan/abaniko flutter ±8° at 6 Hz on Aling Nena.
- Boil: outline paths get ±0.6 px offsets that change every 3 frames (12 fps feel). Apply to characters and signs, not to text.
- Walk cycle: 8 drawings at 12 fps (each held 2.5 frames); feet never slide.
- Eyes lead: look toward the next speaker 4 frames before the cut.

## Lip-flap
- Mouth 0 (closed) to 4 (wide) from VO RMS per frame (same as `projects\del-cartoon-test\build\build.py`), O-shape on "o/u" vowels, closed on silences > 0.12 s.
- Only the speaking character's mouth moves. Non-speakers react (blink, brow, small nod) on the other's key words.

## Camera
- Moves are slow and purposeful: push-in 1.00 → 1.06 over a line; punch-in 1.0 → 1.18 in 5 frames on a punchline (with hit SFX); pan between two characters across a set on a dialogue turn.
- Every 2–4 s a visual change: cut, push, pop-in, caption, or prop. No shot shorter than 1.2 s.
- Transitions between scenes: "paper slide" (next scene slides in from the right like a komiks page, whoosh), "route sign flip" (title card flips on its X axis), "halftone wipe" (dot circles grow to fill the frame). Plain cuts inside a scene.

## Captions + bubbles
- One-word caption per beat (Bungee 120–150 px at 1080 w, cream fill, 6 px ink stroke, 10 px red offset), pops in on the spoken word (−2 to 0 frames), holds until the next beat.
- Bubbles appear 3 frames before the line starts, type-on is NOT used (full text pops), exit with the line.
- Subtitle line (Nunito 900, 34–40 px, ink on cream pill) for lines without a bubble, inside the safe zone.

## SFX map (kit = reels\public\sfx\kit, premium = assets\sfx\viral10k; game/cartoon rips banned)
| Event | Sound |
|---|---|
| character / bubble / prop pop-in | pop, pop2, pop_clean (rotate) |
| scene transition | whoosh, whoosh_soft, whoosh_sweep |
| punchline / karatula reveal | hit_bass or impact |
| caption word | click_soft (quiet) |
| coins / bills | cash/coin sound from viral10k (search catalog.json "coin") |
| gulat / realization | riser into hit |
| Del enters | whoosh_big + sparkle |
| lista writing | pencil/scribble from viral10k |

## Music + mix
- Light upbeat ukulele/marimba or lo-fi kalye beat, no lyrics, licensed pack only.
- Voices normalized to −16 LUFS; SFX about 20 dB under voice (kit × 0.4); music bed ~0.075 under voice, duck under every line; master −14 LUFS, −1.5 dBTP.
- VO pacing rules from `local-vo-pacing-rules` memory: no dead air, room tone under pauses, ~2.7 w/s.
