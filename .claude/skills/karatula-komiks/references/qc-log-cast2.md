# QC log: Cast 2 + Locations (2026-12-15)

Checked on RENDERED pixels (headless Chrome 2x via `scripts/preview_canvas.py`): Chars close-up sheet (1.8x), Cast2 board, each set at 482×530, Mundo overview, plus a phone-size pass (Mundo scaled to 900 px wide ≈ 266 px per panel; Chars at 1/4).
Canvas version after the last publish: `1797311933-180d`.

## Pass 1: ITSURA / TAO (7 characters)
| Item | Tonyo | Bea | Lola | Migs | Toto | Grace | Sure Win |
|---|---|---|---|---|---|---|---|
| Matches cast.md (hair, outfit, signature) | OK | OK | OK | OK | OK | OK | OK |
| Anatomy (2 eyes w/ pupils, 2 ears, 2 arms, hands on arms, feet on y 283) | OK | OK (ears under headset cups) | OK | OK | OK (kid proportions, same ground) | FIXED: hand sat in the middle of the clipboard → clipboard moved, hand grips its right edge | FIXED: thumbs-up read as a stick → bent arm, fist + thumb up, watch on the wrist |
| Skin #C98B5B everywhere, solid face shade, NO dots on faces | OK | OK | OK | OK | OK | OK | OK (shades cover eyes) |
| Face readable at phone size | OK | OK | OK | OK | OK | OK | OK |
| Sticker outline + offset shadow | OK | OK | OK | OK | OK | OK | OK |
| Respect (no colorism, age, body, poverty, job jokes) | OK | OK | OK (smart, dignified) | OK | OK | OK | OK (generic, no ethnic/region markers, not a real person) |
| Extra fixes | FIXED: added polo collar points | – | – | – | – | – | FIXED: removed a yellow "+" sparkle that sat on the cheek like a mark |

Cast2 board: FIXED 3 one-word widow lines (Tonyo, Bea, Toto role lines shortened). Main colors all different from cast 1 and each other.

## Pass 2: LUGAR / BAGAY / TEXT (6 sets + props)
| Set | Pinoy-accurate | No brand/logo/price | Layers / overlaps | Spelling (read aloud) | Fits / readable |
|---|---|---|---|---|---|
| Jeep | OK (banderitas, chrome rail, vinyl bench) | OK | OK; Mundo: FIXED Juan's cap covered "PO" → moved right/down | BARYA LANG PO / SA UMAGA ✓ | OK |
| Bahay sala | OK (capiz window, rattan, stand fan, doily) | OK (family photo abstract) | OK | PATAYIN ANG ILAW! / MAHAL ANG KURYENTE ✓ | FIXED: top line touched plaque edges → plaque widened, 2nd line 12→13 |
| Palengke | OK (tin roof, tarp, bilao, timbangan, sibuyas/bawang) | OK, no price cards | OK (counter = front layer) | TAWAD? / NGITI MUNA! ✓ | OK |
| BPO office | OK (night city, 3 AM, cubicle) | OK (monitor = plain chart) | OK (desk = front layer) | PAKI-HOLD / ANG ANTOK ✓ · 3:00 AM ✓ (clock hands at 3:00) | OK |
| Kanto + tricycle | OK (tangled wires, corrugated roofs, trike with roof) | OK (no plate number, no brand) | OK; Mundo: Tonyo lowered so his cap clears the board | BOUNDARY MUNA / BAGO KWENTO ✓ · MANG TONYO ✓ | FIXED: "BOUNDARY MUNA" touched the board edge → board widened; FIXED: trike read like a toy car → added handlebar + seat |
| Eskwela gate | OK (arch, open gate, uniform kid, fishball cart) | OK ("MABABANG PAARALAN" generic, no school name) | OK | MABABANG PAARALAN ✓ · MAY TIRA / SA BAON? / IPON 'YAN! ✓ · MIGS ✓ | FIXED: board too small at phone size (13 px) → bigger board 17/17/18 px |
| Character props | FISH/BALL ✓ · GUARANTEED! ✓ · ₱ coins ✓ · blank ID cards (no company) ✓ | | | | |

Text size note: smallest sign lines are 13–15 px on the 482 px panel (≈ 26–30 px at 1080 export). They are background signs; when a sign IS the joke beat, zoom/push in so it reads ≥ 40 px.

## Pass 3: RENDER
- All 22 canvas files render in Chrome with fonts (Bungee/Nunito) loaded; no missing imports; pattern ids unique per file (sheets that expand many files do not clash).
- canvas.json: 22 boards, every file listed in boards + order, overlap check = 0 overlaps.
- Motion/audio pass: N/A here (static designs). Run the full Pass 3 when these characters/sets go into an episode (poses, lip-flap, layers in Remotion).

## Not fixed / open
- Only the default pose exists for each new character; the other poses in cast.md still need building when an episode needs them.
- Karinderya, ATM pila and Del's corner sets are not built yet.
