# TRIPLE CHECK (mandatory before anything goes to Del)

Del (2026-12-15): "make sure triple check test mo lahat ng mga itsura, tao, lugar, bagay". Reading code is not checking. Each pass looks at RENDERED pixels: canvas PNGs (`scripts/preview_canvas.py`) for designs, a frame contact sheet for videos. Write the result of every item in `ep<NN>\qc.md` (OK / FIXED: what / N/A). Fix, re-render, and re-run the pass that failed before moving on.

Make the contact sheet: `ffmpeg -i final.mp4 -vf "fps=2,scale=270:-1,tile=6x5" -q:v 3 sheet_%02d.jpg` plus full-size stills of every new pose, set and prop at 1080×1920.

## Pass 1: ITSURA / TAO (every character, every pose)
1. Matches `cast.md` exactly: hair, outfit colors, signature item, accessories (Juan cap sideways, Nena curlers/earrings/fan, Joy clip/box, Del glasses/chain).
2. Anatomy: 2 eyes with pupils + highlight, 2 ears, 2 arms, 2 hands (no hand floating off an arm), 2 legs, feet on the ground line (no floating, no sinking), neck hidden behind the collar.
3. Skin: all #C98B5B morena, same on face, arms and legs; face shade is the soft solid, NOT dots; no gray/green cast after color changes.
4. Face reads at phone size (check the 270 px contact sheet): eyes, mouth and expression readable; expression matches the line (gulat on surprise, side-eye on sarcasm).
5. Sticker outline + offset shadow present on every character in every shot; not cut off by the frame or other layers.
6. Respect: no colorism, no body/age/accent jokes, no poverty mockery, OFW dignity kept.
7. Lip-flap: only the speaker's mouth moves; closed on silences; no frozen open mouth.

## Pass 2: LUGAR / BAGAY / TEXT (every set, prop and word)
1. The visual matches what the VO says at that moment (`visuals-match-vo`): utang → lista/Nena; sweldo → payslip/calendar 15/30; padala → envelope/box.
2. Pinoy-accurate details: tingi sachets, grill, monobloc, electric fan, tsinelas. Nothing that reads foreign by mistake (snow, dollar signs, US plugs).
3. No real brands, logos, bank names, bill artwork, store names or slogans; no prices (₱ symbol on a coin is OK).
4. Layers: nobody stands inside the counter/wall; grill bars never across a face; props held by a hand actually touch the hand; shadows go the same direction.
5. Every on-screen word spelled right (read each one aloud): Bungee signs, captions, bubbles, route sign. Taglish spelling consistent ("sumweldo", not "mag-sweldo" when a hyphen would break a line).
6. Text fits: no clipping, no awkward line break, min sizes (dialogue ≥ 28 px, captions ≥ 120 px at 1080 w), inside the safe zone (top 220 px / bottom 380 px clear).
7. Speech bubble tails point at the right speaker; bubbles never cover a face or the karatula joke.

## Pass 3: GALAW / TUNOG / RENDER (the moving file)
1. Watch the full mp4 once at 1x with sound, once muted. Muted: story still understandable from captions/bubbles/signs.
2. Timing: no shot < 1.2 s; a change every 2–4 s; pops land on the word (−2 to 0 frames); no jitter/stutter (30 fps, frames from JPEG sequence, not html5 video).
3. Audio: VO CRITICAL CHECK passed (first/last words, names "Aling Nena", "Juan", "Ate Joy" heard right), every pop/whoosh has a visual, no SFX louder than voice, no dead air, music ducks under lines, master −14 LUFS.
4. File: 1080×1920, 30 fps, H.264 + AAC, starts on the hook frame (no black frame 0), ends on the CTA hold ≥ 1.5 s; light phone copy (≤ 15 MB) beside the master.
5. Thumbnail: route sign + main character face + one-word caption, readable at 160 px wide, no text in the bottom 20%.

Only when all three passes are OK (or FIXED and re-checked) does the file go to Del, with the qc.md summary as 2–3 bullets.
