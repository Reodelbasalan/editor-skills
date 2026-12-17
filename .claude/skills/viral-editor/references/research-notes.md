# Research notes (2026-12-07)

## Katsten Grafica (PH DFY competitor)
- Known from our Ad Library scan (2026-10-26): "Brand Speaker Service": DFY script, shoot, edit with a hired speaker; pain line "hindi mo kailangang humarap sa camera"; also posts "Animated Commercial Video" on their FB page.
- Could not watch their ads this session: FB Ad Library returned 403 in the built-in browser and no written breakdown of their editing exists online.
- **To finish this section:** Del downloads 3–5 of their current ads (or screen-records them) into a folder; transcribe + contact-sheet them and log: cuts/min, hook archetype, text style, sticker types, SFX density, CTA. Then update hooks.md / stickers-text.md with anything we don't already do.

## Ka-Negosyo Buen (PH competitor, added by Del 2026-12-07)
- Known from our 2026-10-26 scan: real-shoot real estate video partner for the same buyer (business owners/agents), no AI.
- No editing breakdown online (web search 2026-12-07 found nothing). Same task as Katsten: Del downloads 3–5 of their ads → transcribe + contact sheet → log cuts/min, hook archetype, text style, stickers, SFX density, CTA, and what a real shoot gives them that our clone/AI edits must match (real locations, natural light, handheld energy).
- Edit lesson to take now: real-shoot competitors win on authenticity, so our edits keep real-looking b-roll, natural camera movement and light grading; don't over-decorate AI shots.

## What top ad-creative shops agree on (sources below)
- Hook decides most of the result; ~1.5 s scroll window; first frame must work sound-off.
- Hook = visual interrupt + relevance signal + promise + open loop (Admiral Media); Motion: 3 jobs of a hook.
- Text overlays: short, match the spoken words, sentence case, plain reading level; works sound-off and on.
- B-roll: 1–3 s product/in-use inserts throughout; slow zoom/pan on stills.
- Pacing: fast cuts synced to the music beat (KatKin example ≈15–20 cuts/min); low hold rate = slow body.
- Test 3–5 hook variants per body; judge hooks on the full chain (hook rate, hold rate, cost per message), not hook rate alone.
- Metrics: hook rate = 3 s views ÷ impressions (strong ≈30%+); hold rate = 15 s plays ÷ 3 s plays. Benchmarks vary by source; use our own tests.

## Our own proven inputs folded in
V4 effects menu (punch zooms, 3D UI cards, floating stickers, kinetic type), V5 add-on (effect on the word that names it, proof of process, loop ending), Andio-style split stage + hologram UI, Del's corrections: visuals match VO, no sub-1.2 s shots, 30 fps, energetic loud VO, SFX near voice level, unique clips per batch, Viral pro tone, no price.

## Sources
- https://motionapp.com/library/talk/creative-strategy-explained-the-3-jobs-of-a-hook-bootcamp-week-1-evan-lee-motion/
- https://motionapp.com/blog/key-creative-performance-metrics
- https://admiral.media/video-ad-hooks-mobile-apps/
- https://motionapp.com/library/katkin
- https://influee.co/blog/raw-ugc-to-ads
- https://marmalaide.ai/video-editing-tips-for-high-performing-ads/
- https://www.facebook.com/KatstenGrafica/videos/animated-commercial-video/528776211698385/

## Ad Library check, 2026-12-08 (watched frame by frame in the PH Ad Library, logged out)
**Katsten Grafica**: 1 active ad (since Oct 18, 2026), 1:10 long, "Brand Speaker Service".
- Open + close on a real presenter walking and talking outdoors (lav mic), the hook keyword as a big glowing two-tier title ("BUSINESS?", "For your / BUSINESS").
- Middle: stock/AI b-roll per phrase (stressed owner at laptop, editing desk, products flat-lay), then speaker samples from their own clients as proof.
- Captions: one white word at a time, mid-low. Few or no stickers, no UI cards, slow pacing (3–5 s shots).
**Ka-Negosyo Buen**: 13 active ads (since Oct 16, 2026), 33–49 s, all aimed at real estate agents/brokers ("1 video creative lang ba?", "Gumagastos ka sa Meta Ads?").
- Real on-site property walkthrough with the presenter's back to camera; bold italic CapCut-style captions with the key word in green ("PAULIT-ULIT NA", "REAL ESTATE ADS", "CONCEPT AT ANGLES").
- Big green top text on the number ("5-video"), ends on a round badge with his face + "Message now!".
- Captions double as the money line; few stickers, no UI, no SFX layer visible (sound not checked).
**What we beat them on:** stickers on the word, SFX on every line, UI/notif proof cards, 2–4 s pattern interrupts, sound-off money lines.
**What to copy:** (1) a real face (presenter or clone) in the first and last 2 s builds trust; use client or Del/clone A-roll when it exists. (2) One niche per ad, named in the hook ("Real estate agents!"). (3) Captions with the keyword in a second color AND bigger, CapCut-style. (4) End card with a face/badge, not only a logo.

## Buen real estate (real-estate agent reel, reviewed 2026-12-16)
47 s, 720×1280. Agent on the beach for the hook (0–7 s) and the CTA (41–46 s); drone/resort b-roll in between.
Ref copy: `projects/buen-ref/` (contact sheets, transcript, split bg audio). Built as the `kinetic` MotionFX kind; sample `realestate3`.

**Floating text (the CapCut keyword look)**
- Only the KEY word of each line appears in the talking-head parts: Property, DITO, PROJECT NAME / PROVINCE, MISSING OUT, best,
  lifestyle, Welcome, WHAT / are you / waiting / for, PROJECT NAME, is / Waiting / for you, Message / me today.
- Huge (≈ 12–15% of frame width per letter), heavy sans, gradient fill, colour changes every keyword (purple, blue,
  orange+red, pink/magenta+green, sky blue, violet). Brand name gets its own two-tone (CAMA**YA** in red).
- 2-line stacks: big word + small white line under or over it, the second line landing on its own spoken word.
- Entry: letters rise + unblur one after another (CapCut "typewriter blur"), slight scale-down, sheen; exit: letters lift + fade.
- Placement: upper third over sky/sea, beside the head, never on the face; drift a little with the camera.
- B-roll parts: NO big text, just a thin small white word-by-word caption at centre; the drone shots carry the story.

**SFX**
- Every keyword = a bright short CapCut text sound (spectral centroid 4–6 kHz, 60–220 ms: swoosh/pop/shine) on the word.
- Second line of a stack = its own small pop.
- Drone section: low soft booms (~200–300 Hz, 300 ms) on big aerial reveals and section changes; music carries the rest.
- Hook opens on a low whoosh/boom (0.0 s). No foley, no risers.

**Our rule from it**: real estate talking head / VO = `kinetic` keyword per idea (colour rotates, sub line on the next
word) + `kin_swoosh` per keyword + `kin_pop` per sub line + `drone_boom` on aerials. Keep pin labels only for specs on
interior shots; b-roll stays clean.

## Real-estate agent highlights reel (reviewed 2026-12-17)
51 s. Hook 0–6 s: agent on the beach, 3 questions as kinetic keywords ("Retirement goals, weekend getaways, or negosyo
someday?" → "Pwede lahat yan sa isang property!"). Then ~6–16 s: NO VO, music only, a sizzle of the best shots (waterpark
aerial, slides, pool, beach, view) one cut per ~1 s with motion-blur whips. VO resumes over b-roll with small bold white
captions (no big text), lists the products (condo / residential / commercial lots) and amenities, two big kinetic lines at
the close ("Give your future more possibilities", "Site viewing / Call us today / See you there"), logo + agent
contact end card. Our rule: hook → music-only highlights → walkthrough VO (niche-recipes.md top).
