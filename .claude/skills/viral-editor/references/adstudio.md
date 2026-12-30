# AdStudio engine: Edit Map → finished ad in the editor

AdStudio is the studio's own editor on the PC. Its connector gives Claude the tools below, and every part stays editable after. Use it when the AdStudio tools are in the session, when Del says "sa AdStudio", or when an editor has to keep changing the video by hand. The 7 laws and house rules in SKILL.md still decide; this file only says which tool does the job.

**Before the first edit:** `status` (app open, licence active) → `get_project` → save what is open if it matters, because `make_video` and `make_reel` replace the open project (undo brings it back). Tools missing or `status` fails: ask for AdStudio to be opened; don't edit blind.

## 1. Pick the start
| What you have | Start with |
|---|---|
| Client raw footage or a talking video (first choice for client ads) | footage already open → `get_transcript` → `cut_silence` → `cut_words` for retakes → `add_broll` from the client's own folder |
| Script only, no footage | `list_styles` → `make_video`, one line per scene, start a line with a prop: `[phone] Mag-message ka na` |
| Offer, sale, menu, listing or announcement | `list_reels` → `make_reel`; with `where: "end"` it becomes the end card of an open ad |
| No script yet | script-writer first; `write_ad` is only a first draft |

## 2. Edit Map row → tool
| Row field | Tool |
|---|---|
| anchor word (`t`) | the word's time in `get_transcript`; use it as `start` |
| cut, trim, order | `cut_words`, `split_item`, `update_items` {start, duration} |
| transition | `update_items` on the clip that comes in: `{"transitionIn": "x:whip"}` |
| camera move | `motion` (zoomin, punch, left, float…) |
| look or effect | `effect`: one moving effect and one picture style can be on a clip together |
| money-line text | `add_text`, or `animated_font` when the word itself is the event |
| captions | `add_captions`; the pair for the whole edit with `font_look` |
| sticker or CTA | `ad_sticker` with the real facts, one line per part |
| pointer on a button, chat or price | `cursor` with x, y and `at` (seconds into the clip) |
| voice | `add_voiceover`, only after the VO gate passes |
| client colours, logo, font | `apply_brand` |

`auto_motion` animates the whole edit in one go. Use it for a quick first pass, then fix by hand; don't stack it on rows already done one by one. `ad_kit` puts sample words on the video: replace every one with real facts or delete it.

## 3. Limits that keep it an ad, not an effects demo
- **One event per beat.** On a key word choose one: transition, animated font, sticker or cursor. Two together only at the hook payoff or the offer.
- Per 30 s: 4-6 stickers (kit pieces count), 1-2 animated fonts, 1-2 cursors, 2-3 moving effects, 2-3 kinds of transition. The rest are hard cuts on the word or beat.
- An effect needs a reason in the line: confetti on a win, glitch on a problem, money only when money is said. No reason: use `motion` instead.
- Picture styles (comicbook, vhs, noir…) belong on one beat, usually the PROBLEM or a flashback. Never on product, food, skin or property proof shots, where colour must be true.
- Captions keep one plain readable style. `animated_font` with `captions: true` is for hype pieces only.
- Keep shots at 1.2 s or longer, so a transition never eats the shot.

## 4. Effect palette per niche
Start here, then change what the brand card asks for. Add `x:` before a transition name.

| Niche | Transitions | Effects | Animated font | Stickers | Cursor |
|---|---|---|---|---|---|
| Food | whip, zoomin, smoke | sparkle, pulse | chocolate, honey, candy | menu, delivery, hours | tap |
| Reseller / product | slideleft, stamp, bag | pulse, confetti | sticker, stamp | bundle, checklist, message | tap |
| Real estate | doors, lightleak, fade | drift, pullout | gold, sweep | specs, address, message | point |
| Clinic / beauty | blur, flash, fade | bokeh, drift | rosegold, glow | checklist, address, message | tap |
| Supplements | flash, velocity, zoomin | pulse, rays | slam, boxed | checklist, delivery, payment | tap |
| Services / agency | phone, slideup, zoomin | tilt, floaty | typing, searchtype, selected | notif, chatpair, message | click, type |
| Safety / hardware | glitch, flash, stamp | shake, flash | stamp, label | alert, checklist, call | target |
| Automotive | velocity, streaks, warp | lines, flare | chrome, slam | address, call, message | point |
| Education / course | slideleft, cards, loading | tilt | marked, typewriter | step, checklist, tip | click, zoom |
| Spa / wellness | fade, lightleak, wave | petals, drift | glow, smoke | hours, address, message | none |
| E-commerce / gadgets | whip, cube, swirl | tilt, rays | block, neon | callouts, shopnow, delivery | tap |
| Events / travel | flythrough, lightleak, slideup | flare, balloons | fiesta, cinema | event, address, message | plane, route |
| Local services | wiperight, compare, slideup | sparkle, soap | marker, sticker | checklist, address, call | tap |

Policy still wins: no `beforeafter`, `beforekit` or `x:compare` for clinic, beauty and supplement ads. `reviewcard`, `stars`, `counter`, `stock` and `countdown` need a real review, number, stock level or deadline. Price stickers (`oldnew`, `burst`, `hangtag`, `strip`, `percent`) and price reels only for brands that allow prices; never for Viral UGC's own ads. Made-up chats and notifications say SAMPLE.

## 5. Order of work
1. Cut: dead air, retakes, order. Lock the timing before any effect.
2. Hook: first 1.5 s with moving picture, title of 6 words or fewer, and sound.
3. B-roll and camera moves, then transitions on the turns of the story (PROBLEM → SHIFT, SOLUTION → PROOF, into the CTA).
4. Captions and money lines, then stickers, fonts and cursor.
5. CTA in the last 2-3 s: one action, seen and spoken; `message` or `button` with a `tap` cursor. Organic: `comment1` with the keyword from `john-bojo\references\hook-body-cta.md`.
6. `check_ad`, fix what it finds, then **look**: `frame` at 0, 0.5, 1 and 1.5 s, at the middle of every transition, on every sticker and at the CTA. Text off the face, inside the safe area, nothing overlapping.
7. Score with `qc-scorecard.md`. Export only when asked: `export` (1080), or `export_versions` with 3 hooks from the playbook for testing.

**Replay build** (top of the editor) replays the edit with the cursors building it. It makes good behind-the-scenes content for our own page; it isn't part of a client ad.
