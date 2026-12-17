---
name: karatula-komiks
description: Del's own 2D Pinoy animation style, "Karatula Komiks" - flat 2D storytelling reels with a recurring morena cast (Juan, Aling Nena, Ate Joy, Del narrator, Mang Tonyo, Bea, Lola Caring, Kuya Migs, Toto, Ma'am Grace, Mr. Sure Win), Pinoy sets (sari-sari store, jeep, bahay sala, palengke, BPO office, kanto with tricycle, eskwela gate), jeepney route-sign titles, hand-painted karatula jokes, halftone komiks shading and die-cut sticker outlines, animated in Remotion with the local Del voice. Holds the full style bible (palette, type, character specs, sets, props, motion, audio), the episode workflow, and the mandatory TRIPLE CHECK of every look (tao, lugar, bagay, text, motion) before anything is sent. Use it whenever Del asks for a 2D animation, cartoon story, "animated na kwento", "Pinoy animation", "Karatula Komiks", "Biyaheng Ipon", a new character/set/prop for the cast, or a storytelling reel that should not show real footage, even if he only says "gawa tayo ng animation".
---

# Karatula Komiks: our own Pinoy 2D story style

Del asked for a 2D animation look that is Pinoy and that "wala tayong katulad" (2026-12-15). This is it. Every episode looks like it came from the same studio: same cast, same paper, same signs, same sounds. Consistency is the brand: viewers come back for the barkada.

**Source of truth for the look:** the design canvas https://claude.ai/artifact/C6U1dfeBc4DkhvZs83152Z and its files copied in `assets/canvas/` (style frame 9:16, cast sheets Cast + Cast2, style kit, one file per character, Mundo overview + one 482×530 file per set). Character SVGs: `assets/characters/*.svg` (200×300 viewBox, feet at y≈283). When the canvas and this file disagree, the newer one wins; update the other.

## The look in one breath
Flat 2D, cream paper background with a faint dot grid, thick ink outlines (#1B1410), jeepney colors, morena characters with big expressive eyes, white die-cut sticker border + hard ink offset shadow on every character, halftone dots ONLY on clothes, props and backgrounds (never on faces), Bungee for signs/titles/captions, Nunito Black for dialogue.

## The 8 signatures (never skip; they are what makes it ours)
1. **Die-cut sticker outline:** 3 px white outline + 5/6 px ink offset shadow on every character and hero prop (CSS `filter: drop-shadow(3px 0 0 #fff) drop-shadow(-3px 0 0 #fff) drop-shadow(0 3px 0 #fff) drop-shadow(0 -3px 0 #fff) drop-shadow(5px 6px 0 rgba(27,20,16,.85))`).
2. **Halftone komiks shading** on clothes, walls, props, sky. Faces get a soft solid shade (#9C5F36 at 30%) only. Dots on a face read as dirt/stubble: banned.
3. **Jeepney route sign** = the episode title card ("BIYAHENG IPON", "BIYAHENG NEGOSYO", "BIYAHENG TRABAHO"), black board, yellow Bungee, gold rivets, red offset shadow, route line under it ("SWELDO · SARI-SARI · UBOS").
4. **Karatula jokes:** at least one hand-painted sign in every scene that comments on the story ("BAWAL ANG UTANG!", "NO SALE ON CREDIT... SANA", "TODAY IS SUNDAY, BUKAS NA").
5. **One-word komiks caption** per VO beat: Bungee, cream fill, 3 px ink stroke, red 6 px offset shadow ("UTANG", "SWELDO", "IPON").
6. **Speech bubbles** komiks style: white/cream, 3–4 px ink border, 14–18 px radius, 4 px hard shadow, tail toward the speaker's mouth.
7. **Boil lines:** outlines wobble slightly at 12 fps (hand-drawn feel) while camera and motion run at 30 fps.
8. **Boing pop-ins:** characters, bubbles and props enter with squash-stretch (scale 0 → 1.12 → 0.96 → 1 over ~10 frames) and a pop SFX.

## Episode workflow
1. **Topic + angle.** Default page: Usapang Bulsa (money) or Del's own page; follow `usapang-bulsa-content-structure` (hook → intro → save/share → body → relate → aral → CTA). Hook rules: `fb-yt-hook-style` memory (unique hook type per episode).
2. **Script** (script-writer skill rules + these): everyday Taglish, 45–75 s, story first then aral. Beats: HOOK SCENE (a line of dialogue that stops the scroll) → PROBLEMA (lumalala) → TWIST → DEL (aral/tip) → SAVE + SHARE. Numbers in English words in VO text. No prices in videos. Write every line as `SPEAKER: line` with the scene, pose and caption word beside it (format in `references/episode-format.md`).
3. **Voices:** narrator/Del = local Del voice v6 (`del-voice` repo: `--lora lora/del_v6 --ref ref/el_s05.wav --gap 0.25`, `pick_best --f0 205`, no `--style`), CRITICAL CHECK must pass. Other characters: Del voice pitch-shifted is NOT allowed (sounds fake); use the local designed voices (VoxCPM2, `local-voice-clone-voxcpm2`) per character or keep their lines as bubbles + SFX only. Write the voice assignment in the episode sheet.
4. **Episode sheet** `projects\karatula-komiks\ep<NN>\episode.json`: beats with VO text, speaker, scene, poses, mouth track, caption word, props in/out, SFX, camera move.
5. **Build** in Remotion: engine `reels\src\komiks\` (characters as React SVG with `pose`, `mouth`, `blink`, `look`, `boil` props; sets as components; KomiksReel comp reads episode.json). If the engine is missing a pose/set/prop, add it there first and add it to `references/cast.md` / `references/world.md`.
6. **Render** the SAC-safe way (brand notes in docs\brands): `--sequence --muted --image-format=jpeg`, then mix VO + music + SFX with system ffmpeg, master, 30 fps, 1080×1920.
7. **TRIPLE CHECK** (`references/qc-triple-check.md`). Nothing goes to Del before all 3 passes are written down with their results.
8. **Deliver:** mp4 + eye-catchy thumbnail jpg (thumbnail = route sign + main character face + one-word caption) + 2–3 caption/title ideas (ad-captions skill). File + short "what changed" list only.

## Hard rules
- Cast looks are locked (`references/cast.md`): same outfit, colors, hair and signature item every episode unless the story changes it on purpose (and the sheet says so).
- All characters are morena Filipinos; skin #C98B5B, shade #9C5F36. No whitening, no skin tone as a joke, no "pango/kulot" jokes, no making fun of poverty or provinces. Humor comes from situations and signs, never from how someone looks.
- No real brands, logos, bank names or store names on screen (sachets are color blocks, store name = character's name). No real people except Del.
- Text on screen must be spelled right (Taglish dictionary check) and readable at phone size: min 28 px at 1080 width for dialogue, captions 120 px+.
- Safe zone 9:16: keep captions and faces out of the top 220 px and bottom 380 px of 1920 (FB/IG UI).
- No shot under 1.2 s; a visual change every 2–4 s; every pop/whoosh has a visual reason.

## References
- `references/cast3d.md`: the 3D PLYWOOD + PAHABA cast (Del's pick 2026-12-15): Cast3D/Props3D API, 30 poses, 12 drama expressions, walk/run/sit/kneel, 20 props, all 11 looks, QC sheet KKCastSheet. Read it for any 3D diorama episode.
- `references/cast.md`: every character's full spec (body, face, hair, outfit, colors, signature prop, poses, expressions, voice, personality, do/don't).
- `references/world.md`: sets (sari-sari store, kalye, jeep, bahay, palengke, opisina/BPO, ATM pila), props library, sign/karatula list, palette and type tokens.
- `references/motion-audio.md`: timing, easing, pose holds, lip-flap rules, camera moves, transitions, SFX map, music, mix levels.
- `references/episode-format.md`: episode.json fields + a worked example (EP 01 Utang sa tindahan).
- `references/qc-triple-check.md`: the 3-pass check (Itsura/Tao → Lugar/Bagay/Text → Galaw/Tunog/Render) with the exact items and how to prove each.
- `scripts/preview_canvas.py <dc folder> <out> [Name ...]`: renders the canvas files to PNG for the look pass: every non-character board at its own size (Main, Cast, Cast2, Kit, Mundo, each set) + a Chars close-up sheet of every 200×300 character. One Chrome at a time.
- `scripts/make_sets.py <dc folder>`: rebuilds the 6 location files (back/front layers).
- `references/qc-log-cast2.md`: the triple-check log of cast 2 + locations (template for the next additions).
