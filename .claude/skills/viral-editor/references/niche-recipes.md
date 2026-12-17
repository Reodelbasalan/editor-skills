# Niche edit recipes (beat-by-beat + floating text), Del 2026-12-15

**Highlights beat after the hook (Del 2026-12-17):** right after the hook line, open a 5–7 s MUSIC-ONLY sizzle: VO `gaps={"<last hook word>": 6.2}`, 4–5 best shots (hero exterior/aerial, pool/amenity, balcony view, product/result money shot) at 1.2 s each anchored `w:<word>+0.75`, `+1.95`…, whip/punch cuts on the beat, `drone_boom` foley on the first, NO text (kinetic of the hook ends at the gap). Music unducks in the gap (musGap). Then the VO walkthrough resumes. DEFAULT only for real estate + travel/tour (Del 2026-12-17: "real estate and travel and tour muna, optional lng sa editor"); car, clinic, spa, product = OPTIONAL, editor's call per ad (samples exist: autodetail3, clinic3, seller3). Built: `realestate4`, `travel4`.

**Since 2026-12-16 every recipe leads with `kinetic` keyword text (Buen/CapCut style, brand colours first) + `kin_swoosh`/`kin_pop`; the pin label / tracker / type chip pieces below are extras for specs and steps, not the main text.**

Ready-to-use edit recipes for the niches Del sells most: **real estate, car/automotive, aesthetic clinic, wellness/spa, travel & tour, online selling products**. Each recipe = beat order (what the VO says → what we show) + the `motion=[...]` floating-text pieces (MotionFX: `float3d`, `wordpop`, `pinlabel`, `typechip`, plus `hud`, `stamp`, `burst`, `counter`, `tracker`) + transitions + SFX. Kinds and fields: `stickers-text.md` → "Floating text". Niche looks, proof and policy: `niches.md`.

Rules for every recipe: no price in VO or text (Del 2026-11-21; CTA sends price to DM/comments); every shot shows what the VO says; client footage first; real proof only (no fake reviews, mock stats say SAMPLE); client colors; text in y≈700–1250, never over the face or captions; 2–4 floating-text pieces per 30 s plus at most 1 sticker on screen; each piece on its spoken word with its SFX.

## 1. Real estate / property (built: `acu-portfolio` id `realestate2`, sample 2026-12-15)
**DEFAULT since 2026-12-16 = Buen's CapCut keyword style (`realestate3`)**: one `kinetic` keyword per idea (colour rotates, small white sub line on the next word), `kin_swoosh` + `kin_pop`, `drone_boom` on aerials, b-roll clean. The pin-label build below stays as the alt for interior/spec-heavy listings.
Beats: pain (renting, cold grade) → dream question (drone push-in, warm) → "Welcome home" (door-opening POV) → walkthrough in VO order (sala → rooms → T&B → kitchen → lot) → location (road/city) → financing help (agent face) → free tripping/viewing CTA.
- `float3d` hook question + "Sarili mo nang *bahay?*" + "Welcome *home.*" (y≈760, size 100–128, rotY ±14)
- `pinlabel` on every room the VO names (dot on the object, label beside it, sub = area name)
- `typechip` lot size / "Libre ang tripping"; `wordpop` "Bank o Pag-IBIG"
- Transitions: push, leak, zoomthru on the door, glare on exteriors. SFX: whoosh_soft, snap, chime/door foley. Pace 1.5–2.5 s per shot, golden-hour grade.

## 2. Car / automotive (upholstery, detailing, rental, dealers, parts)
Beats: problem close-up (worn seat, dull paint, sira) → "Ganito ang ginawa namin" → process montage (cut, stitch, polish, install; fast beat cuts) → REVEAL (wipe or speed-ramp to the finished car) → features → branches/service area → CTA.
- `hud` scan on the problem area ("CHECKING..."), then `stamp` "BAGO NA" / "DONE" on the reveal with `burst` + shake 12
- `pinlabel` on each feature (material, stitch, seat part, rim) with a sub ("ITALIAN LEATHER", "MACHINE-CUT")
- `wordpop` the promise line ("Parang bagong labas sa casa"); `typechip` car model/fit ("Fits Vios · Mirage · Innova")
- `tracker` 3 steps when the VO lists a process (sukat → tahi → install)
- Transitions: whip, punch on the reveal, stripes. SFX (Del 2026-12-16 "bitin sa sound effects" on v1 = UI pops only): REAL car foley on every beat, not just kit pops: engine swell on the hook, water/foam spray, polisher buzz, vacuum, riser_short into a rev that peaks on the reveal word + bass_drop + hit_metal + sparkle; hit_deep on each step; `mix.sfxUnder` 8. Sounds: `assets\sfx\mixkit\{engine,car,spray,drill,vacuum}` (see `autodetail` foley in acu-portfolio build.py). Pace 0.8–1.2 s on the montage, hold the reveal 2 s. Glossy dark grade. Real cars and work only.

## 3. Aesthetic clinic (HIFU, laser, facials, slimming; Meta-safe)
Beats: soft hook on the treatment experience (device on skin, clinic glow) → "Ano ba talaga ang [treatment]?" → 3-step procedure (consult → treatment → aftercare) → clinic, staff, branches → consult CTA.
- `float3d` treatment name as the title ("*HIFU* facial", slow, rotY −10, size 110)
- `tracker` for the 3 steps with checks on each spoken step
- `pinlabel` on the device / treated area (sub "NON-INVASIVE" only if the client's list allows it); `typechip` "Licensed staff" / branch names
- `wordpop` the CTA ("Book your consult")
- NO before/after, no "you" body attributes, no results promises, no prices; use the client's banned-word list. Transitions: white flash, blur dissolve, leak. SFX: sparkle, soft ding, airy whoosh. Pace 1.2–2 s, cool-pink clean grade, fewer and softer pieces.

## 4. Wellness / spa / massage
Beats: slow sensory hook (oil pour, steam, hands) → "Kailan ka huling nag-pahinga?" → room + therapist → treatment close-ups → package names → booking CTA.
- `float3d` one calm title per beat (thin serif via theme `head`, no extrusion feel: size 90, rotY −8, slow)
- `pinlabel` on the room/feature ("PRIVATE ROOM", "HOT STONE"); `typechip` "Walk-in or book ahead"
- Skip stamps/bursts/shake here. Transitions: cross-dissolve, blur wipe. SFX: chime, water foley, soft pad. Pace 2–3 s, cream soft grade. No medical claims.

## 5. Travel & tour (packages, resorts, island hopping)
Beats: wide reveal hook (drone over water/sunset) → "Tara, [destination]!" → itinerary in VO order (Day 1 → Day 2 → spots) → inclusions (hotel, transfers, tours, meals) → people enjoying → book CTA.
- `float3d` the destination name big (size 130, y≈760) on the reveal
- `tracker` with labels for the itinerary days (DAY 1 · DAY 2 · DAY 3)
- `pinlabel` on each named spot (sub = area/island); `typechip` each inclusion as it is said ("Hotel ✓", "Airport transfer ✓"), or a checklist super
- `wordpop` the urgency line without fake scarcity ("Book na habang open ang dates" only if true)
- Transitions: drone push, whip between spots, leak on sunsets. SFX: whoosh_wipe, splash/wave foley, uplifting hit. Pace 1.5–2 s, vivid sunny grade. Real photos of the named places.

## 6. Online selling products (e-commerce, COD sellers, resellers)
Beats: scroll-stopper (product in motion: spin, pour, unbox, problem demo) → problem line → product solves it in use → 3 feature callouts → social proof only if real (real buyer clips/screens, else skip) → offer without price (COD, freebies, bundle) → "Order na / message us" CTA.
- `wordpop` the problem or hook line (pops per word, size 84)
- `pinlabel` on each feature on the product itself (arrow-like leader line; sub = benefit)
- `typechip` "COD nationwide" / "Free shipping" (only real offers); `stamp` "BESTSELLER" only when the client can show it
- `counter` only for real numbers (pcs sold, reviews) with the client's proof; otherwise none
- Transitions: beat cuts, snap zooms, spin match cuts. SFX: whoosh_fast, pop, snap, cash_register on the offer, box/tape foley. Pace 0.8–1.2 s, crisp bright grade.

## How to use
1. Pick the recipe for the client niche (closest one if new) and the matching `niches.md` row.
2. Write the Edit Map with these beats; put each floating-text piece on its exact word.
3. Copy the `motion=[...]` pattern from `realestate2` (acu-portfolio build.py) or another niche ad, change text/positions, check stills (`stills.sh <id> <secs>`) for edge clipping and caption overlap, then render.
