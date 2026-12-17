# Quality, SFX source, voice and motion (Del, 2026-12-14)

Del: "kaya nya i-4K quality yung visuals… use sound effects from CapCut or repo… pede den wala, i-manual ni editor… reliable lagi mga scene… sa voice wala tayo issue… wag masyado mag-sticker… focus den sa motion."

## 1. 4K-quality visuals
- Every source clip/photo is at least the output size before it goes in: check `ffprobe` width/height. Anything under 1080×1920 (user videos, FB/TikTok rips, AI clips) → `freegen\venv\Scripts\python.exe tools\enhance.py <in> <out> --size 1080x1920` (images: 4x-UltraSharp). For a 4K master use `--size 2160x3840`.
- Full-frame raw is the default (`creatives-full-screen-raw` rule); no small cards to hide low resolution.
- 4K master: `SCALE=2 bash scripts/render_chunks.sh <id> "<out>.mp4" <project>` renders 2160×3840 (Remotion `--scale`; text and motion stay sharp because they are drawn, not upscaled). Deliver 4K + the usual 1080p phone copy. Use 4K when Del or the client asks, or for hero ads; 1080p stays the everyday default (faster, half the RAM).
- Never stretch a 720p clip to 4K without enhance.py, never zoom past ~1.3× on 1080p sources in a 4K master.
- QC: the contact sheet at full size on one frame per beat; look for soft edges, banding, compression blocks.

## 2. SFX source: repo, CapCut pack or manual
Order of sources (all already licensed for us):
1. Kit `reels\public\sfx\kit` (auto, used by lineSfx/stickers/supers).
2. Purchased CapCut Text Style pack `assets\sfx\<Spanish folders>` (6k files) and `assets\sfx\viral10k` (catalog.json); add any to the kit with `tools\add_kit_sfx.py <name> <src>`.
3. Mixkit SFX `assets\sfx\mixkit`.
Never game/cartoon rips from the zips. CapCut's own in-app SFX are fine only when the editor finishes inside CapCut.

Editor on another desktop/laptop:
- Run `python scripts/sfx_cues.py <project> <id>`: it prints which libraries the PC has and writes `work\<id>_sfx_cues.csv` (time, timecode, sound, level, why).
- No kit on that PC → mix.py skips the missing files ("missing sfx" lines) and the render still works; the editor adds sounds from the cue list.
- Editor wants to do SFX by hand → `sfx_cues.py <project> <id> --manual` removes auto SFX from the mix (VO + music + foley only) and keeps the cue list as a guide. Re-run build.py to bring them back.

## 3. Reliable scenes, aligned to the line
- Each shot shows what the VO says at that moment (`visuals-match-vo`). Client raw that matches first; if the client has plenty, the whole ad is their raw.
- No client shot → reliable online source (Pexels, Mixkit, Wikimedia Commons with credit) → motion graphic → free AI filler (people-free). Details and licenses in `materials.md`; log each source in `work\sources.md`.
- Before the build, write the line→shot table and read it once: any shot that is "close enough" gets replaced.

## 4. Voice: no VO issues
Before any visual work, the VO must pass all of these (from Del's past VO corrections):
- Local Del clone v6 by default (`voice-always-free-local`); ElevenLabs only if Del names it.
- `pick_best.py` log shows `CRITICAL CHECK: OK` (first 2 words, last 2 words, brand names, "ka-negosyo"); new brand words go in `del-voice\lexicon.json`.
- Numbers and codes written as English words in the TTS text ("M-P two", "eight years").
- Pace ~2.7 words/s, no stops between sentences, no dead air, room tone under added pauses (never digital silence): `local-vo-pacing-rules` settings.
- Energetic, loud, on top of the mix (VO ≈ −14/−16 LUFS before mixing), and say simple words the clone handles ("Gluta", not "Glutathione").
- Re-transcribe the final VO and diff it against the script; any wrong, missing or swallowed word → regenerate that take, never deliver.

## 5. Fewer stickers, more motion
Stickers are accents, not the show. Limits per 30 s ad: **4–6 stickers max**, never two on screen at once, never one on every line. Keep one only where it makes a noun concrete (notification, chat bubble, check on a claim, arrow to the CTA).
The energy comes from motion instead:
- Camera moves on every shot (push-in, slow pan, punch-in on the key word, speed ramp into a cut).
- Kinetic money-line text (supers): slide/scale in on the word, one highlight word in the brand color.
- Motion cards for abstract lines: steps, checklist, counter, UI/dashboard, map, comparison, offer.
- Transitions on the beat (whip, zoom, flash, glare, burn), each with its whoosh/hit.
- Light FX layers: film burn/light leak overlays from `assets\overlays\premium`, subtle grain, glow on the brand color.
SFX still follow every visual change (lineSfx stays on); they now sit on motion events, not on stickers.

## 6. Sound on every transition + VO emphasis (Del, 2026-12-15)
- Every shot change: named transition → its kit SFX (whip→whoosh_fast, punch→impact, zoomthru→zoom_in, leak→whoosh_soft, push→whoosh_slice, flash→camera_flash, glare→whoosh, glitch→glitch, burn→whoosh_sweep); plain cuts → whoosh_soft (auto with lineSfx; `cutSfx=True` in other ads).
- Every spoken clause: lineSfx accent (whoosh_soft/pop_clean/click_soft/whoosh_slice/pop2/snap), no stretch > 1.8 s without a sound.
- Every money word: `emphSfx` drops a `hit_deep` 6 dB under the other SFX on the first spoken word a hook/title/label/words super repeats. Other engines: add the same by hand in the Edit Map (`sfx: hit_deep` on the stressed word).
- Never let SFX mask the VO: the voice stays clearly on top; if a word gets buried, lower that SFX, don't drop the VO.

## 7. Thumbnail that stops the scroll
`scripts/thumb.py` (any brand: client colors, logo, font). Clean source frame of the hero/proof shot, punch-in, ≤6-word headline in 2 lines, tag pill, emoji, arrow+circle on the proof detail, brand frame. Make 2, keep the stronger, view at phone size. 

Default since 2026-12-15 = YouTube look: `scripts/thumb_yt.py` (rembg isnet-general-use cutout, Apache-2.0; never the bria model, non-commercial). `thumb.py` stays as the flat/text-over-frame option. 

## 8. ACU Premium Short-Form Prompt V2 (Del, 2026-12-17): talking-head checklist
Full text: `Desktop\claude projects editing raw\prompts\ACU Premium Short-Form Prompt V2.md`. What it adds to the rules above:
- Face framing: medium close-up, comfortable headroom, digital punch-in about 105–115 % only when the source resolution holds up. Punch only to stress a line, open a point or hide a jump cut. Never cut off the forehead or chin.
- Every b-roll carries an INFORMATIVE graphic (takeaway → concise graphic on the word → SFX → back to the speaker), never plain b-roll.
- Visual change every 2–4 s in energetic parts (V4 says 5–8 s for calmer edits).
- SFX map: hook = clean impact, text = soft pop, arrow = whoosh, check = click, zoom = swoosh, tool icon = UI click, section = sweep, CTA = branded reveal. Use fewer during dense explanations.
- Screen recordings: zoom to the button named, add a "STEP 01 — GENERATE" card, no transitions mid-demo.
- Name the export `ACU_ShortContent_[Topic]_Premium_V1.mp4` when Del asks for this prompt's format.
