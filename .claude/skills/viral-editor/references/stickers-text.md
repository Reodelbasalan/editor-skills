# Floating stickers + important text

## Why stickers
A sticker turns an abstract word into something you can see in 0.2 s ("message" → a Messenger bubble, "ads" → an FB Ads icon, "team" → 3 avatar chips). It is also the cheapest pattern interrupt. Rule: **a sticker only appears when the VO names its thing**, on that word, and it leaves when the idea ends.

## Sticker library (what to use when)
| VO talks about | Sticker | Motion | SFX |
|---|---|---|---|
| messages, inquiries, leads | Messenger/chat bubble stack, notification banner | slide down + bounce, stack 2–3 | notif / pop |
| ads, campaign, boost | FB/Meta Ads UI card (SAMPLE numbers), ₱ chip | 3D tilt in, slow float | ui_click |
| video, creative, content | phone frame with the ad playing, film strip | scale from 0 with overshoot, bob ±6 px | pop_clean |
| more hooks/concepts/formats | chips row (one per word) | each chip pops on its word | pop, pop2, pop (alternate) |
| problem, mistake | red ✕, warning triangle, red circle on detail | stamp (scale 1.4→1, slight shake) | hit_deep / error |
| solution, done, included | gold ✓ checklist | ticks on each word | click_soft per tick |
| team, people | avatar chips / face cut-outs | pop in a row | pop |
| time, fast, every day | clock, calendar flip, speed lines | spin in | ding |
| money, sales, ROI | coins, upward arrow, counter | count up | counting / cash_register |
| idea, strategy | lightbulb, sparkle | glow pulse | idea / sparkle |
| AI, clone | glitch frame, scan line over face, "AI" badge | glitch in | glitch2 |
| pointing at something | hand-drawn arrow / circle / underline | draw-on (scribble) | scribble |
| CTA | "MESSAGE US" button pressed by a cursor | cursor glides, button squash | click_button |

## Motion spec (makes stickers feel premium, not cheap)
- In: 6–8 frames, scale 0→1.08→1 (spring), or slide 40 px + fade. Out: 5 frames scale to 0.9 + fade, or exit with the transition.
- While on screen: gentle float (y ±4–6 px, 2–3 s sine) or slow rotate ±2°. Never fully static, never wobbly.
- Drop shadow (soft, 20–30% black) + thin brand-color stroke so stickers sit on any footage.
- Max 2 stickers on screen + 1 text super. More is clutter.
- Place: around the subject, never on the face; inside y 480–1440; left 85% of width.
- Brand: Viral purple `#4F1D91` panels, gold `#C9A227` accents, violet `#8B5CF6` glow; client ads use the client's colors.

## Important text (supers) system
Three text layers, never confused:
1. **Hook title** (0–3 s): biggest, 2 lines, 1 gold word.
2. **Money-line supers** (each beat): 2–5 words that say the point of the beat: pain label ("AD FATIGUE"), shift ("Hindi targeting ang problema"), offer items as chips/checklist, proof numbers, CTA. Kicker label above (small caps, e.g. "THE FIX") helps scanning.
3. **Captions**: word-by-word or 1–3 words, active word gold, at y≈1150–1300, smaller than supers. Hide captions while a big super says the same words (avoid double text).

Rules:
- Supers appear on the first word they summarize and stay ≥1.2 s (reading time ≈ 0.3 s/word + 0.5 s).
- Kinetic, not static: words build in one by one, keyword scales/underlines/highlights on its spoken word.
- One idea per screen. If two supers fight, cut one.
- Numbers as digits ("3 ads", "200+"), not words, on screen.
- Fonts: pick the pair for the topic in `fonts.md` (client font first; Poppins Black is the house default), 1 accent style (italic serif or highlighter box). Strretch ligatures off.
- Contrast: text box or shadow on busy footage; check on the contact sheet at phone size.

## In the portfolio engine
- `supers` kinds: `hook`, `title` (kicker + lines), `chips` (items `"w:word|LABEL"`), `check`, `steps`, `words`, `label`, `offer`.
- Icon stickers come from card kinds (`chat`, `gear`, `cart`, `sparkle`, `house`, `map`, `wave`, …).
- **Floating stickers** (since 2026-12-07, `reels\src\portfolio\Stickers.tsx`): add `stickers=[...]` to the ad dict. Each is `dict(at="w:Word", kind=..., x=, y=, until=2.5 or "w:Other", size=1, rot=0, sfx=None|"name"|False, ...)`; x/y are the sticker centre on 1080×1920. Pop-in with overshoot, bob + tilt while on screen, pop-out; SFX auto from `STICKER_SFX` in `acu-portfolio\build\build.py` (override with `sfx="name"`, mute with `sfx=False`). Kinds:
  - `notif` text, sub, app="fb"|"gmail" → notification banner (slides down) · `bubble` text, flip=True for a white customer bubble
  - `x` / `check` / `warn` (+ optional text label) → stamps · `badge` text → pill (e.g. "SAMPLE", "FDA")
  - `arrow` (rot to aim) / `circle` w, h, color → draw-on marks · `emoji` text="💡"
  - `counter` value, prefix, suffix, text → counts up · `ui` value, text, sub="SAMPLE" → 3D stat card with bars
  - `img` img="file.png" (under the project's src) → framed photo/cut-out · `pin` text → map-pin label
- Placement: headline supers sit at y≈380–620 and captions at y≈1150–1300, so stickers go in y≈700–1100 or beside the subject (x 250–830); a notif over the headline hides it (seen in the 2026-12-07 test). Check the stills.
- Every UI/stat sticker with numbers that aren't real results says SAMPLE.

## Floating text (MotionFX, DEFAULT on every edit since 2026-12-15, Del "i-roll out")
Technique taken from Ka-Negosyo Buen's real estate edit (no copy of his footage/brand/designs). Code: `reels\src\portfolio\MotionFX.tsx`, plan key `motion=[...]`; SFX auto from `MOTION_SFX` in `acu-portfolio\build\build.py`. Words in `*stars*` get the accent color + an underline that draws on. All theme-colored, brand-neutral.
- `float3d` text, x, y, size=96, rotY=-16, rotX=8 → text sitting "in" the scene: perspective tilt, words rise out of a mask one by one, slow drift + bob, extruded shadow, blur-lift exit. SFX whoosh_soft. Use for the hook line, the section title and the save/CTA line (replaces flat `title`/`hook` supers there).
- `wordpop` text, steps=["w:a","w:b",...] (one per word), x, y, size=84 → each word pops on its spoken word, the newest on an accent pill. SFX pop per word. Use for the key instruction line (max 5 words, fits one line).
- `pinlabel` x, y (point in the shot), tx, ty (label), text, sub → pulsing dot + leader line + label that wipes open and bobs. SFX snap. Use to name a thing in the shot (room, feature, license no., gauge, amenity, product part); replaces flat `label` supers.
- `typechip` text, x, y, size=50 → glass chip that types itself out with a caret. SFX typing. Use for a short spec/feature ("Brand-new units", "2BR · 48 sqm", "Free quotation").
Rules: 2–4 floating-text pieces per 30 s on top of supers/stickers (still max 1 sticker on screen); anchor `at` on the spoken word; keep them in y≈700–1250 or beside the subject, never over the face or the captions (~y 1340–1400), check stills.

### kinetic (Buen / CapCut keyword text, added 2026-12-16)
**AUTO mode (2026-12-17, start here):** `motion="auto"` in the PortfolioAd dict -> `build.py` picks one keyword per clause from the aligned VO (skips Una/Pangalawa + Tagalog fillers, pairs "Hot Stone"/"Swedish Massage"/"3 Bedrooms", no repeats, hook = pain word + "?"), sub line = next <=4 words, colours rotate brand/brandLight/brand/brandMix, stops at the end card. Build prints `auto-kinetic t  TEXT  sub` lines: read them, then copy into hand `_K(...)` pieces only where a pick is weak. Options: `motion=dict(auto=True, y=640, maxSub=4)`, extra non-kinetic pieces in `motionExtra=[...]`. Tested: spa3, travel5, clinic4.
**FULL AUTO draft (2026-12-17):** `shots="auto", motion="auto", niche="spa"` + `brollPrefer=[folder bits]`, `brollQuery="niche words"`, `brollAvoid=[...]` -> one b-roll per VO clause (clauses > 3.4 s split in two; text + b-roll share the split) picked from `assets\broll\_index.json` (`tools\broll_index.py`, re-run after adding clips) via a Taglish->English lexicon (`_LEX` in build.py) on file names; no clip twice; `assets\broll\_casting_avoid.txt` = ids the picker never uses (casting). Build prints `auto-broll` lines: CHECK STILLS before rendering (names can't show casting/logos). Tests: `spaauto`, `travelauto`. `render_fast.sh` now writes `<name> vN thumbnail.jpg` after every master (`build\auto_thumb.py`: best clean shot frame + hook headline/sub + brand; override `ADS[id]["thumb"]=dict(lines=[..], emoji=.., src=.., at=..)`; `NO_THUMB=1` to skip).
**Hook variants for A/B (2026-12-17):** same body, new spoken hook. 1) local TTS of the hook line (`del-voice/local_tts.py` + `pick_best.py`) -> `vo/<base>_hX_hook.mp3`; 2) `python build/hook_splice.py <base> <hook.mp3> <base>_hX_del_local_v1.mp3` (cuts the base VO after its first sentence); 3) `ADS["<base>hX"] = _hook_variant(base, hook_text, vo, shot0=dict(src=..), kin0=_K(0.05, "w:<first body word>", ...))` (auto-shifts body anchors when a hook word repeats in the body). Hook types to test: pain question (A), audience callout (B), benefit/result (C). Name "<Title> Hook B vN". Built: spa2hB, spa2hC.
**Niche SFX:** `niche="car|realestate|travel|clinic|spa|seller"` adds that niche's ambience under the hook, a niche accent on every 2nd kinetic headline and a closer on the end card (`NICHE_SFX` in build.py; foley ~16 dB under the VO). Hand foley still adds on top.
`dict(at="w:Word", until="w:Next", kind="kinetic", text="Keyword", color="purple|blue|orange|pink|green|sky|gold|white", sub="small line", steps=["w:Word","w:SubWord"], y=640, size=132)`
One huge gradient keyword per idea, letters rise + unblur one by one, sheen, optional small white sub line on its own word.
**Colours = BRAND FIRST (Del 2026-12-16):** rotate `brand` (accent gradient), `brandLight` (accent2 → white), `brandMix` (accent → accent2); default is `brand`. Rainbow names (purple/blue/orange/pink/green/sky/gold) only for a rare one-off pop. Upper third (y 560–760). SFX automatic: `kin_swoosh` on the word, `kin_pop` on the sub line.
Pair with `drone_boom` foley on aerial reveals. Default floating-text look for EVERY niche since 2026-12-16 (Del: "ma-implement mo den sa other niches"); built samples realestate3, travel3, clinic2. See research-notes "Buen real estate".

## V5 signature kinds (PortfolioAd motion, `reels/src/portfolio/MotionFX2.tsx`, 2026-12-17)
Each one goes in `motion=[dict(at=, until=, kind=..., ...)]`. Brand colours come from the theme. Keep everything inside y 480–1440, clear of the captions (≈ y 1340). Optional on any kind:
- `pill="01 Orbit"`: numbered name pill at the top. Showcase/self-demo rule: put the effect on the word that names it. Move it with `pillY`.
- `src` / `srcs`: images or clips (a still is taken at 1 s), relative to `projects/acu-portfolio/src` or absolute. The build publishes them to `public/portfolio/<id>/`.

The SFX and per-step sounds are set automatically in build.py (`MOTION_SFX` + `V5_STEP_SFX`).

| kind | params | when to use |
|---|---|---|
| `phone` | `text`=app title, `labels`=chat bubbles at `steps`, `sub`=notification, `src`=screen image | chat/DM proof of an inquiry (label SAMPLE if mock), booking app, sellers, clinics "message us" flow |
| `headlines` | `labels`=banners at `steps`, `text`=tag (BREAKING) | news/trend hooks, "bagong batas/promo" angles, edu reels |
| `growth` | `to`, `text`=unit, `sub="REAL"` only for real data | results / views / sales curve. Shows SAMPLE unless REAL. Never fake proof |
| `rawedit` | `srcs=[raw, edited]` or `src`, `labels=[RAW, EDITED]` | editing services, before/after of EDITS (not bodies). Clinics: never body before/after |
| `prompt` | `text`=prompt typed, `sub`=result card, `steps[1]`=result time | AI tutorials, "gamit ang AI" angles, ACU/Viral explainers |
| `cardstack` | `labels` + `srcs` cards, flick at `steps` | portfolios, menus, room types, packages, product variants |
| `glass` | `labels` panels at `steps`, `y` | 3-step process, inclusions, premium spa/clinic/real estate lists |
| `ring` | `x,y`=head, `w`=radius, `text` | spotlight the speaker / product. Talking heads, testimonials (real only) |
| `viewfinder` | `x,y` focus, `to`=zoom, `text` | "behind the scenes", shoot-day, camera/creator content |
| `progress` | `to` of `total`, `text` | challenges, "day 7/30", course progress, checklists of steps done |
| `counterhud` | `text`, `to`, `x,y` | running count of tips/effects/items in listicles |
| `orbit` | `labels` (short words), `x,y`=head, `w,h` ellipse | creator/talking-head hook, skills or tools around the person |
| `studio` | `text` | announcements, launches, "live na", podcast/interview intros |
| `magazine` | `text`=masthead, `labels`=cover lines, `sub`=issue line | beauty/fashion/salon/personal brand. Title sits on top (no matte yet) |
| `checkpop` | `labels` at `steps`, `x` column | inclusions / benefits beside a talking head |
| `comment` | `text`=keyword, `sub`=what they get | comment-keyword CTA (e.g. EDIT; no price keywords), last 2–3 s |

### V5 matte shot effects (`reels/src/portfolio/MatteFX.tsx`, batch 2, 2026-12-17)
These go on a SHOT, not in `motion`. Add `mfx="kind"` or `mfx=dict(kind=..., text=, sub=, y=, size=)`. build.py cuts the person out with `tools/matte_cut.py` (rembg isnet, CPU ~1.8 s a frame, cached as `<clip>_matte.webm`/`.png`). Pick shots with ONE clear person and a plain background. Use `kind="pill"` in `motion` for a name pill with no effect.

| mfx | what | when |
|---|---|---|
| `behind` | big `text` between the shot and the person (`y`, `size`, `sub`) | hook titles, brand name, keyword (EDIT; never a price) on talking heads |
| `escape` | the shot shrinks into a framed card, the person stays full size and breaks out of it | reveals, "pumasok ka sa mundo namin", creator intros |
| `shards` | escape + the frame cracks, glass shards fly (impact + glitch SFX) | pattern interrupt, "breaking the rules" lines |
| `paper` | brand paper background + white-bordered sticker person, stop-motion jitter | playful edu reels, food/seller, kids/family |
| `illus` | drawn brand scene (sky, sun, halftone, hills, speed lines) behind the person | travel, dream/goal lines, motivational |
| `dolly` | background recedes, the person keeps their size (`x`, `ay` = subject centre %) | realisation moments, "teka...", dramatic hooks |
| `trans="portal"` | transition: the new shot opens through a growing gold ring | chapter changes, "papasok sa bagong eksena", before → after of places |
