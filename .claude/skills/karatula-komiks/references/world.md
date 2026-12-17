# World: palette, type, sets, props, signs

## Tokens
| Token | Hex | Use |
|---|---|---|
| Jeepney red | #E63B2E | action, warning, captions shadow, awning |
| Araw yellow | #FFC93C | sky, highlights, route-sign letters, coins |
| Kalye blue | #1F4FA3 | walls, shorts, trust |
| Duster pink | #F28CB1 | Aling Nena, store accents |
| Morena skin | #C98B5B | all skin; shade #9C5F36 @30% |
| Papel cream | #FFF4DC | background, bubbles, signs |
| Tinta | #1B1410 | outlines, shadows, text |
| Kraft | #C99A5B | boxes, wood, shelves |
| Lupa | #D9B98A | ground, road |
| Window light | #FFE3A3 | store windows, interiors |
| Cast 2 mains | #4E9A5A green (Tonyo) · #7A4FB8 purple (Bea) · #1E8C8C teal (Lola) · #F07A2A orange (Migs) · #4FB3E8 sky (Toto, skies, windows) · #1F4FA3 blue (Grace) · #B5D334 lime (Sure Win) · #E0B341 gold (Sure Win phone) | one main per character, see cast.md |
| Support | #3A3440 charcoal · #B8B0A2 chrome/gray · #D9D2C6 light gray · #8FD3F4 day sky · #2E3A66 night wall · #6E6A72 asphalt · #8A8078 metal floor | sets only |

Background paper: #FFF4DC + dot grid `radial-gradient(#EAD6AC 1.3px, transparent 1.7px)` at 9 px. Sky panels: #FFC93C + cream halftone 11 px. Wall halftone: darker dots of the wall color on the shadow side.

Type: **Bungee** (Google Fonts) for route signs, karatula, captions, name plates, thumbnails. **Nunito 900** for dialogue bubbles and subtitles, Nunito 400/700 for small notes. All caps only in Bungee.

## Sets (build each once as a component, reuse)
1. **Sari-sari store (Aling Nena Store):** blue wall, red/cream striped awning with scallop circles, cream sign board "ALING NENA STORE" in red Bungee, window #FFE3A3 with shelf (kraft line) and bottles, two hanging tingi sachet strips (color blocks, no brands), grill bars only at the window edges (never across a face), red counter with kraft top plank, karatula on counter, lupa ground with cream road dashes. Layers: back (wall, window, sachets) → tindera → front (grill, counter, sign) → customers.
2. **Kalye/kanto:** electric post with tangled wires, basketball ring, sari-sari corner far away, a tricycle shape (no brand), karatula "BAWAL UMIHI DITO" type sign.
3. **Jeepney interior:** long side benches, silver halftone walls, route sign in front, "BAYAD PO" hands passing coins, "GOD BLESS OUR TRIP" style sign (write own text, no real slogans copied from a specific jeep).
4. **Bahay (sala):** electric fan (stand fan, blue), monobloc chair, wall calendar (generic), Sto. Niño shape kept respectful or skip, TV on a stand, sampayan outside the window.
5. **Palengke:** stalls with tarps, weighing scale, baskets of produce, price signs as blank cards (no prices: rule no-price-in-videos).
6. **Opisina/BPO:** cubicle, headset, monitor with a chart, coffee cup.
7. **ATM/bank pila:** generic ATM "ATM" text only, queue of side characters (simple silhouettes in cast style).
8. **Del's corner (aral scene):** cream paper with a big route-sign card, chalk-style list, Del on the right third.

## Built sets (canvas files, 2026-12-15)
Each is a 482×530 panel (same size as the store panel in Main), file `<Set>.dc.html` on the canvas "Locations" row and in `assets/canvas/`; regenerate with `scripts/make_sets.py <canvas folder>`. Every file has a `data-layer="back"` svg and a `data-layer="front"` svg: characters go BETWEEN them. Ground band y 458–530; characters stand with feet at y ≈ 500–516 (a 200×300 rig placed at top ≈ 214–236, scale 0.9–1). Pattern ids are prefixed with the set name. Overview board: `Mundo.dc.html` (each set with a resident).

1. **Jeep (interior)** · resident Juan/Bea. Back: cream ceiling with chrome stripe, banderitas row (yellow/blue/pink/cream triangles), chrome hand-rail at y 84, red wall, 3 windows (yellow inner frame) with day city (blue/pink/yellow blocks, cream clouds), yellow band + chrome zigzag, blue vinyl backrest with tuft lines, blue seat, dark red bench front with halftone, metal floor with diagonal ridges. Front: chrome pole at x 34 (with white glint). Karatula: **"BARYA LANG PO / SA UMAGA"** (cream board, red + ink Bungee 21/17, rotated -3, over the middle window). Use for: commute, pamasahe, sukli, budget per day.
2. **Bahay sala** · resident Lola Caring. Back: yellow striped wall, capiz window (cream panes, kraft grid) with pink curtains, wooden plaque **"PATAYIN ANG ILAW! / MAHAL ANG KURYENTE"**, red-rim wall clock, family photo (abstract heads, no real faces), blue stand fan, rattan sofa (weave pattern) with red + yellow cushions, kraft baseboard, cream/kraft checker tiles. Front: low wooden table with crochet doily and a blue vase with 2 flowers. Use for: bills, family budget, ipon talk, Lola's advice.
3. **Palengke stall** · resident Kuya Migs / Aling Nena. Back: corrugated tin roof, 2 hanging bulbs with glow, side stalls (muted kraft, red trim), wooden posts, blue/cream striped tarp with scalloped edge, hanging sibuyas (purple) and bawang (cream) strings, hanging scale (red needle, tray), cardboard sign **"TAWAD? / NGITI MUNA!"** pinned with red tacks, wet concrete with puddles. Front: wooden counter with 3 bilao (woven trays) of tomatoes, eggplants and kalamansi. No price cards. Use for: tawad, palengke budget, tingi vs. bulk, small negosyo.
4. **BPO office (night)** · resident Bea / Ma'am Grace. Back: navy wall, window with night city (lit yellow windows, moon, stars), wall clock at 3:00 with tag **"3:00 AM"**, poster **"PAKI-HOLD / ANG ANTOK"**, cubicle partition (felt halftone, chrome rail), carpet. Front: desk (kraft top, gray panel), monitor on the right with a cream bar chart + yellow trend line (no app/logo), keyboard, mug with steam. Use for: sweldo, night differential, credit card, overtime vs. rest.
5. **Kanto + tricycle** · resident Mang Tonyo. Back: day sky with clouds, 3 houses (pink, yellow with door, sky blue) with corrugated roofs, electric pole with crossbar and tangled wires, board on the pole **"BOUNDARY MUNA / BAGO KWENTO"**, sidewalk, asphalt road with cream dashes, Tonyo's tricycle (green sidecar with yellow stripe, dark roof canopy, cream seat in the window, red motorcycle part with handlebar, 2 wheels) painted **"MANG TONYO"** on the side, no plate number, no brand. Front: potted plant at bottom-left. Use for: daily income, boundary, emergency fund, utang sa operator.
6. **Eskwela gate** · resident Toto. Back: sky, trees (halftone), cream school wall with yellow coping and blue base, two pillars with an arch **"MABABANG PAARALAN"** (no real school name), open yellow gate leaves, schoolyard building (kraft with red roof, blue door), board **"MAY TIRA / SA BAON? / IPON 'YAN!"** on the left wall, Kuya Migs' cart at the right (orange/cream umbrella, steam, **"MIGS"**). Front: flower box at bottom-left. Use for: baon, ipon for kids, needs vs. wants, parents' budget.

Still to build when an episode needs it: ATM/bank pila, Del's corner (aral scene), karinderya (kaldero row, "LUTONG BAHAY" sign).

## Props library
Coins (gold circle + ₱), alkansya with coin dropping (Lola), keys + bimpo (Tonyo), headset + blank ID lace + tumbler (Bea), tongs + fishball + FISH/BALL stick sign (Migs), backpack + baon coin (Toto), clipboard with checks + red pen (Grace), gold phone + "GUARANTEED!" bubble (Sure Win), bills (rect, color per denomination but no real bill art: 20 orange, 50 red, 100 violet, 500 yellow, 1000 blue), small notebook "LISTA", sobre/envelope, phone (rounded rect with a chat bubble), calculator, alkansya (pig bank, pink), balikbayan box, tingi sachets, softdrink bottle (no brand, red cap), payong, bayong, electric fan, wall clock, calendar with "15" / "30" circled (payday), jeep coin hands.

## Karatula ideas (write new ones per episode, keep the list growing)
BAWAL ANG UTANG! · NO SALE ON CREDIT... SANA · BUKAS NA LANG ANG UTANG · PAY DAY = PAY DEBT · TODAY IS SWELDO, TOMORROW IS UBOS · BAYAD MUNA BAGO KILIG · MAY LISTA PO KAYO · BARYA LANG PO SA UMAGA (jeep) · PATAYIN ANG ILAW! MAHAL ANG KURYENTE (sala) · TAWAD? NGITI MUNA! (palengke) · PAKI-HOLD ANG ANTOK (BPO) · BOUNDARY MUNA BAGO KWENTO (kanto) · MAY TIRA SA BAON? IPON 'YAN! (eskwela) · GUARANTEED! = RED FLAG (scam ep).

## Episode title cards (route signs)
BIYAHENG IPON (savings, budgeting) · BIYAHENG UTANG (debt) · BIYAHENG NEGOSYO (small business) · BIYAHENG TRABAHO (jobs, sweldo, benefits) · BIYAHENG PADALA (OFW, remittance) · BIYAHENG SCAM (scam awareness). The route line under the title lists 3 stops of the story.
