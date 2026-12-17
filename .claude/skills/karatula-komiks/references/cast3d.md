# Cast 3D bible: PLYWOOD + PAHABA (Karatula Diorama 3D)

Del picked this look on 2026-12-15: thick hand-painted plywood cutouts with a layered plywood edge, brass split-pins at the joints, flat painted komiks faces. Heads and bodies are pahaba (tall, narrow blocks). No round heads; Toon3D (vinyl round heads) is not used for Karatula.

## Code (Remotion, `reels\src\komiks3d\`)
- `Cast3D.tsx`: the rig + all 11 looks (`CAST`, `CAST_ORDER`), poses (`PLY_POSES`, `POSE_LIST`), expressions (`EXPRS`), legs, `SEAT_Y`.
- `Props3D.tsx`: storytelling hand props.
- `CastSheet.tsx`: comp `KKCastSheet` (1800×1800, 6 frames). These are the QC sheets: 0 cast, 1–2 expressions, 3 drama poses, 4 legs, 5 props.
- `DioramaTest.tsx`: the approved v3 test scene (Juan + Aling Nena at the sari-sari store).
- Stills: `GL=angle node stills_komiks.mjs KKCastSheet "<abs out dir>" 1 0 1 2 3 4 5`. Run it from `reels\` and give an absolute output path.
- Renders must be SAC-safe: `--sequence --muted --image-format=jpeg --gl=angle --public-dir=public_komiks`, then mux with system ffmpeg.
- Sheets and backups are in `projects\karatula-komiks\cast3d-qc\`. That includes `bible\`, `tools\arm_ik.mjs` (arm angles for new hand targets) and the `.bak` copies of v2/v3.

## Props API (`<Cast3D look={CAST.juan} ... />`)
- **Arms:** `pose` (+ `pose2`/`poseT` blend). `poseL` / `poseR` pose one arm on its own; a one-arm pose works on either arm. `wave` sways the waving arm.
- **Face:** `mouth` 0–4 (lip-flap from VO RMS; 4 = O), `blink` (.5 half, 1 closed), `brow` (±), `look2` [x, y], `expr` (drama face), `fxT` (seconds; animates the tear drops, sweat and zzz).
- **Head and body:** `headTilt` / `headTurn` / `headNod`, `bodyTurn`, `bob`, `lean`.
- **Legs:** `legs` = stand | walk | run | sit | kneel. `walkT` is the stride phase (+1 per stride; walk ≈ 1.6/s). `swing` scales the arm swing, 0–1. Sit puts the hips at `SEAT_Y` × scale, so a bench top goes at `SEAT_Y - 0.08`.
- **Props:** `holdL` / `holdR` take Props3D items at the fist center. `propL` / `propR` use the old wrist origin, for Fan and Envelope from Diorama.
- `position`, `scale`.

## Poses (30)
- **Original:** idle, point, think, thumbs, explain, wave, shrug, lapel, akimbo.
- **Drama:** beg (hands together, "please"), gulat (both hands up), celebrate (fist up), kamot (scratch head), facepalm, cry (fists at face; add `headNod` .15–.2), crossed (arms crossed).
- **Holding:** hold (small item, both hands), holdR, carry (box or alkansya gripped at the sides), phone (looking at the phone), show (item at face height), raise (item raised: keys, coin, pen).
- **Other:** count (bills), pointView (point at the viewer), tired (+ `lean` .06, `headNod` .12), peace, drive (handlebar), reach (hug or abot), lap (hands on lap, for sitting), heart (hand on chest), fingerUp (Del's "explain" finger).
- Heads are tall, so hands cannot reach the top of the head. Kamot and facepalm sit at the side or lower face. For new hand targets, run `tools\arm_ik.mjs`.

## Expressions (12)
- neutral, happy (^^), sad (brows inner-up, frown), cry (>< eyes, wavy mouth, blue tears + falling drops), angry (brows down, red vein), shock (big eyes, small pupils, O mouth).
- worried (wavy mouth + sweat drop), smug (half lids, smirk), tired (half lids, flat mouth, sweat), kilig (^^ + big blush), gloom (blue gloom lines, nanlumo), sleep (closed eyes, O mouth, floating Zz).
- `mouth` > 0 still lip-flaps over any expression. Ate Joy and Lola Caring rest on ^^ eyes for `neutral`. Mr. Sure Win's eyes never show (shades); he acts with brows + grin.

## Cast (11), all morena skin #C98B5B
| Who | Head (pahaba) | Look | Signature (Props3D) |
|---|---|---|---|
| Juan | tallest, 1.0 | yellow side cap + brass pin, white sando with red J, blue shorts, red tsinelas | wave; Bills, Phone |
| Aling Nena | wide-ish 0.86 | perm + 7 curlers, gold ball earrings, blue lids, floral pink duster, cream apron, blue tsinelas | Fan (propR) + akimbo, smug; Notebook "LISTA" |
| Ate Joy | 0.92 | long straight hair + side bang + yellow clip, ^^ eyes, blush, red jacket over cream, jeans, sneakers | BalikbayanBox (carry), Phone (video call) |
| Del | 0.98 | fringe, round steel glasses, charcoal blazer, gold chain, cream shirt, dark pants, sneakers | fingerUp, explain |
| Mang Tonyo | 0.96 | faded blue cap worn forward (brim to camera), mustache, smaller eyes, open green polo over white sando, white bimpo with blue stripe, brown pants, kraft tsinelas | Keys (raise), drive |
| Bea | 0.9 | bangs + high ponytail, purple scrunchie, charcoal headset with mic, purple hoodie (pocket, strings), red lace + blank ID, jeans, sneakers with purple sole | peace + Tumbler; Card, Mug |
| Lola Caring | 0.84, scale .95 | white hair + bun, gray brows, ^^ eyes behind red oval glasses + gold chain, pearl earrings, teal cardigan, terracotta long skirt with yellow hem, teal tsinelas | Alkansya (carry), wise fingerUp |
| Kuya Migs | 0.96 | red polka-dot bandana + knot + tails, cream tee with orange trim, orange bib apron + yellow pocket, charcoal pants, orange clogs | Tongs + fishball (raise), SignStick "FISH / BALL" |
| Toto | kid: scale .68, head ×1.3 | boy-cut + cowlick, white polo uniform (collar, ink buttons, sky pocket, no logo), navy shorts, white socks, black shoes, sky backpack + yellow straps | Coin (raise), Alkansya |
| Ma'am Grace | 0.92 | black bob, side sweep, pearl earrings, red lips, one brow up, blue blazer, cream blouse, charcoal pencil skirt with slit, red flats, yellow lanyard + blank ID (blue top) | Pen (raise) + Clipboard (holdL), Paper "PAYSLIP" |
| Mr. Sure Win | 0.96, scale 1.02 | slicked hair + shine, black wraparound shades + glints (eyes never shown), raised brows, toothy grin, lime tropical print shirt (open collar), cream slacks, black belt + gold buckle, gold watch (left), black shoes | Phone gold + bubble "GUARANTEED!" + thumbs; MoneyBag + run ("BYE!") |

## Props3D
- Phone (`gold`, `bubble`), Coin, Bills (plain play money with ₱), Alkansya (`coin` 0–1 drop), BalikbayanBox (`label`), Keys (`t` jingles), Tongs (`ball`, `t` steam).
- Clipboard, Pen, Tumbler, Notebook (`label`, `color`), Panyo, Paper (`label`: PAYSLIP / BILL / RESIBO / SULAT), MoneyBag, Card (plain, chip only), Mug (`t` steam), Calculator (`show`), SignStick.
- Bubble (`text`), plus Fan and Envelope from Diorama.
- Never put a real bank, brand, company, school, government logo or a real banknote design on any prop.

## Adding a 3D character
1. Spec it in `cast.md` first (2D bible), with one main color no one else owns.
2. Add a `PlyLook` to `CAST`: head table (w ≈ .29–.32, top .8–1.0, fy ≈ .55 × top), brow, rest mouth, hair style, outfit fields. Reuse the existing parts; add a new hairStyle or outfit part only when needed.
3. Add the character to the `SIG` row in `CastSheet.tsx`, render frames 0 and 1–2 (expressions), and triple-check on the rendered pixels (`qc-triple-check.md`) before anything goes to Del.

## World pack (2026-12-15, v2): more cast, extras, places, gamit, partner beats
QC comp `KKWorld` (1080², 20 frames, `src/komiks3d/WorldSheet.tsx`) → `projects/karatula-komiks/cast3d-qc/world/`.

**More cast (CAST_MORE):** ramon (Mang Ramon, tatay, blue polo, mustache), linda (Aling Linda, nanay, bun + sky floral duster), ambo (Lolo Ambo, white hair, cream barong-look, glasses), ising (girl, pink dress, ponytail + bow, scale .64), rina (Dra. Rina, white coat over teal scrubs, glasses, ID), berto (Mang Berto, tanod: orange vest "T", navy cap, no gov logo), ben (Kuya Ben, OFW: red cap, green hoodie, backpack), liza (dalaga, yellow blouse, long hair + clip), rico (Boss Rico, dark suit, slick hair, smirk: amo/landlord/kontrabida).
**Extras:** `extraLook(i)` = seeded crowd look (hair, cap, glasses, top/bottom colors, kid/old variants), all morena. Use for pila, pasahero, mamimili, kapitbahay.

**Partner beats (poses):** hug, akbay, shake, pat, holdHand, mano, give, stop, pray. Rule: screen-left person uses poseL, screen-right person poseR (the arm on the partner's side); turn each ~0.3 toward the other (wrap in `<group rotation={[0, ±0.3, 0]}>`), stand 0.33–0.45 apart. Never turn plywood past ~0.6 (edge-on looks bad).
**Higa (lying):** `<Kama rotation={[0, PI/2, 0]} position={X} />` + `<Higa position={X}><Cast3D pose="lap" expr="sleep" /></Higa>`: body lies on its side in the picture plane, face to camera. `<Higa floor>` for banig/floor.
**Sitting on furniture:** char at chair position, 0.10 behind the seat center, y = seatTop − 0.34 (Monobloc/Sofa: y 0; jeep bench: y .13). Chairs face the camera (behind tables), never sideways.

**Places (`Sets3D.tsx`, SETS + SPOTS):** BahaySala, Kusina, Kwarto, Kanto, JeepLoob (cut-away: back bench faces camera), Palengke, BPOOffice, Eskwela, ATMPila, Karinderya (cook on a step behind the counter), Terminal, Klinika, DelCorner. Each takes `t`, `mood` and children. Moods: `<MoodLights mood>` + `<MoodBG mood>` (day/sunset/night/rain) and `<Rain t>` outdoors. Camera that fits a set in 1:1: pos [0,4.4,10.6] → target [0,1.45,-1.7], fov 40 (9:16: widen fov or push in on the action).
**Gamit (`Gamit3D.tsx`):** Monobloc, Sofa, Mesa, Bangko, Kama, Higa, Aparador, Banig, TV, StandFan, Ref, Kalan, Kaldero, Lababo, Galon, Bigas, Plato, Lampara, WallClock, PictureFrame, Calendar · Tricycle, Jeep, Motor · Maleta, Payong (canopy clears the head when held), Bayong, Pitaka, Cake, Regalo, Gamot, Laptop, Kandila, Bouquet, RingBox, TissueBox. Vehicles are painted boxes (no plywood edge on long sides), no brands.
