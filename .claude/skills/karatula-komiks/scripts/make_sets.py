"""Builds the Karatula Komiks location artboards (482x530 panel scenes).

Each set = BACK svg (walls, sky, signs) + FRONT svg (counter/desk/props that sit in
front of the characters). In Remotion, characters go between the two layers.
Stage floor: characters stand with feet at y ~500-516 (top of a 200x300 rig at y ~216-230).
"""
import pathlib, sys

# usage: python make_sets.py <out folder with the canvas *.dc.html>
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent / "project"
INK = "#1B1410"


def page(name, title, aria, bg, back, front):
    return f'''<!doctype html>
<html lang="fil">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Bungee&family=Nunito:wght@400;700;900&display=swap" rel="stylesheet">
<style>body{{margin:0}}</style>
</helmet>
<div role="img" aria-label="{aria}" style="width: 482px; height: 530px; position: relative; overflow: hidden; border-radius: 20px; background: {bg}; font-family: Nunito, sans-serif; color: #1B1410">
<svg data-layer="back" width="482" height="530" viewBox="0 0 482 530" aria-hidden="true" style="position: absolute; left: 0; top: 0">
{back}
</svg>
<svg data-layer="front" width="482" height="530" viewBox="0 0 482 530" aria-hidden="true" style="position: absolute; left: 0; top: 0; pointer-events: none">
{front}
</svg>
<div style="position: absolute; inset: 0; border: 5px solid #1B1410; border-radius: 20px; pointer-events: none"></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":482,"height":530}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''


SETS = {}

# 1. JEEP: interior, side view of the long bench
SETS["Jeep"] = ("Jeep interior", "Jeepney interior: banderitas, three windows with city view, BARYA LANG PO SA UMAGA sign, blue vinyl bench, chrome pole", "#E63B2E", f'''
<defs>
<pattern id="jeepFloor" width="18" height="18" patternUnits="userSpaceOnUse"><rect width="18" height="18" fill="#8A8078"></rect><path d="M0 18 L18 0" stroke="#6E655E" stroke-width="3"></path></pattern>
<pattern id="jeepInk" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.3" fill="{INK}" fill-opacity="0.28"></circle></pattern>
</defs>
<rect x="0" y="0" width="482" height="460" fill="#E63B2E"></rect>
<rect x="0" y="0" width="482" height="54" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></rect>
<path d="M0 30 H482" stroke="#D9D2C6" stroke-width="6"></path>
<g stroke="{INK}" stroke-width="2.5" stroke-linejoin="round">
<path d="M10 54 L30 54 L20 76 Z" fill="#FFC93C"></path><path d="M40 54 L60 54 L50 76 Z" fill="#1F4FA3"></path><path d="M70 54 L90 54 L80 76 Z" fill="#F28CB1"></path><path d="M100 54 L120 54 L110 76 Z" fill="#FFF4DC"></path>
<path d="M130 54 L150 54 L140 76 Z" fill="#FFC93C"></path><path d="M160 54 L180 54 L170 76 Z" fill="#1F4FA3"></path><path d="M190 54 L210 54 L200 76 Z" fill="#F28CB1"></path><path d="M220 54 L240 54 L230 76 Z" fill="#FFF4DC"></path>
<path d="M250 54 L270 54 L260 76 Z" fill="#FFC93C"></path><path d="M280 54 L300 54 L290 76 Z" fill="#1F4FA3"></path><path d="M310 54 L330 54 L320 76 Z" fill="#F28CB1"></path><path d="M340 54 L360 54 L350 76 Z" fill="#FFF4DC"></path>
<path d="M370 54 L390 54 L380 76 Z" fill="#FFC93C"></path><path d="M400 54 L420 54 L410 76 Z" fill="#1F4FA3"></path><path d="M430 54 L450 54 L440 76 Z" fill="#F28CB1"></path><path d="M460 54 L480 54 L470 76 Z" fill="#FFF4DC"></path>
</g>
<rect x="20" y="96" width="444" height="140" fill="#8FD3F4"></rect>
<g stroke="{INK}" stroke-width="3">
<ellipse cx="90" cy="124" rx="26" ry="10" fill="#FFF4DC"></ellipse><ellipse cx="380" cy="118" rx="30" ry="11" fill="#FFF4DC"></ellipse>
<rect x="28" y="170" width="44" height="66" fill="#5B8FD0"></rect><rect x="76" y="150" width="50" height="86" fill="#F28CB1"></rect><rect x="196" y="160" width="56" height="76" fill="#FFC93C"></rect>
<rect x="262" y="140" width="40" height="96" fill="#5B8FD0"></rect><rect x="330" y="176" width="60" height="60" fill="#FFF4DC"></rect><rect x="398" y="152" width="50" height="84" fill="#F28CB1"></rect>
</g>
<g fill="#FFF4DC">
<rect x="36" y="180" width="10" height="10"></rect><rect x="54" y="180" width="10" height="10"></rect><rect x="86" y="162" width="10" height="10"></rect><rect x="106" y="162" width="10" height="10"></rect>
<rect x="270" y="152" width="9" height="9"></rect><rect x="286" y="152" width="9" height="9"></rect><rect x="270" y="170" width="9" height="9"></rect><rect x="408" y="164" width="10" height="10"></rect><rect x="426" y="164" width="10" height="10"></rect>
</g>
<rect x="208" y="172" width="12" height="12" fill="#1F4FA3"></rect><rect x="228" y="172" width="12" height="12" fill="#1F4FA3"></rect>
<rect x="160" y="88" width="12" height="156" fill="#E63B2E" stroke="{INK}" stroke-width="4"></rect>
<rect x="312" y="88" width="12" height="156" fill="#E63B2E" stroke="{INK}" stroke-width="4"></rect>
<g fill="none" stroke="{INK}" stroke-width="5">
<rect x="20" y="96" width="140" height="140" rx="10"></rect><rect x="172" y="96" width="140" height="140" rx="10"></rect><rect x="324" y="96" width="140" height="140" rx="10"></rect>
</g>
<g fill="none" stroke="#FFC93C" stroke-width="3">
<rect x="26" y="102" width="128" height="128" rx="7"></rect><rect x="178" y="102" width="128" height="128" rx="7"></rect><rect x="330" y="102" width="128" height="128" rx="7"></rect>
</g>
<path d="M0 84 H482" stroke="{INK}" stroke-width="11"></path>
<path d="M0 84 H482" stroke="#D9D2C6" stroke-width="6"></path>
<path d="M0 266 H482" stroke="#FFC93C" stroke-width="8"></path>
<path d="M0 286 L12 276 L24 286 L36 276 L48 286 L60 276 L72 286 L84 276 L96 286 L108 276 L120 286 L132 276 L144 286 L156 276 L168 286 L180 276 L192 286 L204 276 L216 286 L228 276 L240 286 L252 276 L264 286 L276 276 L288 286 L300 276 L312 286 L324 276 L336 286 L348 276 L360 286 L372 276 L384 286 L396 276 L408 286 L420 276 L432 286 L444 276 L456 286 L468 276 L480 286" stroke="#D9D2C6" stroke-width="4" fill="none"></path>
<g transform="rotate(-3 241 250)">
<rect x="146" y="214" width="190" height="66" rx="6" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></rect>
<text x="241" y="244" text-anchor="middle" font-family="Bungee, sans-serif" font-size="21" fill="#E63B2E">BARYA LANG PO</text>
<text x="241" y="268" text-anchor="middle" font-family="Bungee, sans-serif" font-size="17" fill="{INK}">SA UMAGA</text>
</g>
<rect x="-4" y="304" width="490" height="74" fill="#1F4FA3" stroke="{INK}" stroke-width="4"></rect>
<path d="M60 308 V374 M140 308 V374 M220 308 V374 M300 308 V374 M380 308 V374 M460 308 V374" stroke="#163C80" stroke-width="4"></path>
<rect x="-4" y="376" width="490" height="34" fill="#2A5CB8" stroke="{INK}" stroke-width="4"></rect>
<rect x="-4" y="410" width="490" height="50" fill="#B92E24" stroke="{INK}" stroke-width="4"></rect>
<rect x="-4" y="410" width="490" height="50" fill="url(#jeepInk)"></rect>
<rect x="-4" y="458" width="490" height="80" fill="url(#jeepFloor)" stroke="{INK}" stroke-width="4"></rect>
''', f'''
<path d="M34 -4 V534" stroke="{INK}" stroke-width="14"></path>
<path d="M34 -4 V534" stroke="#D9D2C6" stroke-width="8"></path>
<path d="M31 -4 V534" stroke="#FFFFFF" stroke-width="2"></path>
''')

# 2. SALA: living room
SETS["Sala"] = ("Bahay sala", "Bahay sala: capiz window with pink curtains, PATAYIN ANG ILAW MAHAL ANG KURYENTE plaque, wall clock, family photo, stand fan, rattan sofa, tiled floor, low table with doily", "#FFE3A3", f'''
<defs>
<pattern id="salaStripe" width="28" height="28" patternUnits="userSpaceOnUse"><rect width="28" height="28" fill="#FFE3A3"></rect><rect width="10" height="28" fill="#F7D58A"></rect></pattern>
<pattern id="salaTile" width="48" height="48" patternUnits="userSpaceOnUse"><rect width="48" height="48" fill="#FFF4DC"></rect><rect width="24" height="24" fill="#E9C98F"></rect><rect x="24" y="24" width="24" height="24" fill="#E9C98F"></rect></pattern>
<pattern id="salaCapiz" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#FFF4DC"></rect><path d="M0 0 H22 V22" stroke="#C99A5B" stroke-width="3" fill="none"></path></pattern>
<pattern id="salaWeave" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#C99A5B"></rect><path d="M0 6 H12 M6 0 V12" stroke="#A97B42" stroke-width="2"></path></pattern>
<pattern id="salaInk" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.3" fill="{INK}" fill-opacity="0.28"></circle></pattern>
</defs>
<rect x="0" y="0" width="482" height="460" fill="url(#salaStripe)"></rect>
<rect x="-4" y="440" width="490" height="20" fill="#C99A5B" stroke="{INK}" stroke-width="4"></rect>
<rect x="30" y="76" width="130" height="170" fill="url(#salaCapiz)" stroke="{INK}" stroke-width="5"></rect>
<path d="M95 76 V246" stroke="{INK}" stroke-width="4"></path>
<path d="M18 66 H172" stroke="{INK}" stroke-width="6" stroke-linecap="round"></path>
<path d="M22 66 Q48 66 54 150 Q58 210 40 262 L18 262 Z" fill="#F28CB1" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"></path>
<path d="M168 66 Q142 66 136 150 Q132 210 150 262 L172 262 Z" fill="#F28CB1" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"></path>
<path d="M168 66 Q142 66 136 150 Q132 210 150 262 L172 262 Z" fill="url(#salaInk)"></path>
<path d="M30 100 Q38 180 30 250 M160 100 Q150 180 160 250" stroke="#E07AA0" stroke-width="3" fill="none"></path>
<g transform="rotate(-2 285 120)">
<rect x="184" y="80" width="202" height="80" rx="8" fill="#C99A5B" stroke="{INK}" stroke-width="4"></rect>
<rect x="192" y="88" width="186" height="64" rx="5" fill="#FFF4DC" stroke="{INK}" stroke-width="2.5"></rect>
<text x="285" y="116" text-anchor="middle" font-family="Bungee, sans-serif" font-size="16" fill="#E63B2E">PATAYIN ANG ILAW!</text>
<text x="285" y="140" text-anchor="middle" font-family="Bungee, sans-serif" font-size="13" fill="{INK}">MAHAL ANG KURYENTE</text>
</g>
<circle cx="424" cy="74" r="30" fill="#FFF4DC" stroke="#E63B2E" stroke-width="7"></circle>
<circle cx="424" cy="74" r="30" fill="none" stroke="{INK}" stroke-width="3"></circle>
<path d="M424 74 L424 54 M424 74 L438 82" stroke="{INK}" stroke-width="4" stroke-linecap="round"></path>
<circle cx="424" cy="74" r="3.5" fill="{INK}"></circle>
<rect x="392" y="126" width="68" height="76" rx="3" fill="#C99A5B" stroke="{INK}" stroke-width="4"></rect>
<rect x="400" y="134" width="52" height="60" fill="#8FD3F4"></rect>
<g stroke="{INK}" stroke-width="2">
<circle cx="414" cy="160" r="7" fill="#C98B5B"></circle><circle cx="438" cy="156" r="8" fill="#C98B5B"></circle><circle cx="426" cy="170" r="5.5" fill="#C98B5B"></circle>
<path d="M404 194 Q414 172 424 194 Z M428 194 Q438 168 448 194 Z" fill="#F28CB1"></path>
</g>
<path d="M440 300 V440" stroke="{INK}" stroke-width="9"></path><path d="M440 300 V440" stroke="#D9D2C6" stroke-width="4"></path>
<ellipse cx="440" cy="444" rx="30" ry="9" fill="#D9D2C6" stroke="{INK}" stroke-width="3.5"></ellipse>
<circle cx="440" cy="270" r="38" fill="#8FD3F4" stroke="{INK}" stroke-width="4"></circle>
<path d="M440 270 Q452 236 440 238 Q430 246 440 270 Z M440 270 Q474 280 472 268 Q466 258 440 270 Z M440 270 Q426 302 438 302 Q448 296 440 270 Z M440 270 Q406 262 408 274 Q414 284 440 270 Z" fill="#FFF4DC" stroke="{INK}" stroke-width="2.5"></path>
<circle cx="440" cy="270" r="38" fill="none" stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 5"></circle>
<circle cx="440" cy="270" r="7" fill="#E63B2E" stroke="{INK}" stroke-width="2.5"></circle>
<rect x="150" y="286" width="244" height="92" rx="14" fill="url(#salaWeave)" stroke="{INK}" stroke-width="4"></rect>
<rect x="170" y="314" width="96" height="58" rx="12" fill="#E63B2E" stroke="{INK}" stroke-width="3.5"></rect>
<rect x="278" y="314" width="96" height="58" rx="12" fill="#FFC93C" stroke="{INK}" stroke-width="3.5"></rect>
<rect x="150" y="370" width="244" height="40" rx="8" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></rect>
<rect x="132" y="330" width="28" height="96" rx="10" fill="url(#salaWeave)" stroke="{INK}" stroke-width="4"></rect>
<rect x="384" y="330" width="28" height="96" rx="10" fill="url(#salaWeave)" stroke="{INK}" stroke-width="4"></rect>
<path d="M164 410 V440 M380 410 V440" stroke="{INK}" stroke-width="8" stroke-linecap="round"></path>
<rect x="-4" y="458" width="490" height="80" fill="url(#salaTile)" stroke="{INK}" stroke-width="4"></rect>
''', f'''
<rect x="164" y="476" width="170" height="16" rx="4" fill="#C99A5B" stroke="{INK}" stroke-width="4"></rect>
<path d="M178 492 V536 M320 492 V536" stroke="{INK}" stroke-width="10"></path>
<path d="M178 492 V536 M320 492 V536" stroke="#A97B42" stroke-width="5"></path>
<ellipse cx="249" cy="476" rx="56" ry="9" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"></ellipse>
<path d="M202 476 Q206 486 212 478 Q218 488 224 478 Q230 488 236 478 Q242 488 248 478 Q254 488 260 478 Q266 488 272 478 Q278 488 284 478 Q290 488 296 476" stroke="{INK}" stroke-width="2" fill="#FFFFFF"></path>
<path d="M240 474 Q236 446 249 440 Q262 446 258 474 Z" fill="#4FB3E8" stroke="{INK}" stroke-width="3"></path>
<path d="M249 440 Q244 420 236 414 M249 440 Q256 420 266 416" stroke="#4E9A5A" stroke-width="3.5" fill="none" stroke-linecap="round"></path>
<circle cx="236" cy="412" r="7" fill="#F28CB1" stroke="{INK}" stroke-width="2.5"></circle>
<circle cx="267" cy="413" r="7" fill="#FFC93C" stroke="{INK}" stroke-width="2.5"></circle>
''')

# 3. PALENGKE: vegetable stall
SETS["Palengke"] = ("Palengke stall", "Palengke vegetable stall: tin roof, hanging bulbs, blue striped tarp, TAWAD? NGITI MUNA! cardboard sign, hanging onions and scale, counter with bilao of tomatoes, eggplants and kalamansi", "#FFE3A3", f'''
<defs>
<pattern id="palRoof" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#B8B0A2"></rect><rect width="5" height="14" fill="#9C948A"></rect></pattern>
<pattern id="palTarp" width="40" height="30" patternUnits="userSpaceOnUse"><rect width="20" height="30" fill="#1F4FA3"></rect><rect x="20" width="20" height="30" fill="#FFF4DC"></rect></pattern>
<pattern id="palWet" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#B9B2A6"></rect><circle cx="4" cy="4" r="1.4" fill="#9C948A"></circle></pattern>
</defs>
<rect x="0" y="0" width="482" height="460" fill="#FFE3A3"></rect>
<rect x="-4" y="-4" width="490" height="64" fill="url(#palRoof)" stroke="{INK}" stroke-width="4"></rect>
<path d="M120 60 V92 M362 60 V92" stroke="{INK}" stroke-width="3"></path>
<circle cx="120" cy="104" r="22" fill="#FFF4DC" fill-opacity="0.7"></circle><circle cx="362" cy="104" r="22" fill="#FFF4DC" fill-opacity="0.7"></circle>
<circle cx="120" cy="102" r="11" fill="#FFC93C" stroke="{INK}" stroke-width="3"></circle><circle cx="362" cy="102" r="11" fill="#FFC93C" stroke="{INK}" stroke-width="3"></circle>
<rect x="-4" y="150" width="70" height="250" fill="#D9B98A" stroke="{INK}" stroke-width="3"></rect>
<rect x="416" y="150" width="70" height="250" fill="#D9B98A" stroke="{INK}" stroke-width="3"></rect>
<path d="M-4 150 H66 M416 150 H486" stroke="#E63B2E" stroke-width="10"></path>
<rect x="60" y="112" width="16" height="348" fill="#C99A5B" stroke="{INK}" stroke-width="4"></rect>
<rect x="406" y="112" width="16" height="348" fill="#C99A5B" stroke="{INK}" stroke-width="4"></rect>
<rect x="50" y="110" width="382" height="34" fill="url(#palTarp)" stroke="{INK}" stroke-width="4"></rect>
<path d="M50 144 Q60 160 70 144 Q80 160 90 144 Q100 160 110 144 Q120 160 130 144 Q140 160 150 144 Q160 160 170 144 Q180 160 190 144 Q200 160 210 144 Q220 160 230 144 Q240 160 250 144 Q260 160 270 144 Q280 160 290 144 Q300 160 310 144 Q320 160 330 144 Q340 160 350 144 Q360 160 370 144 Q380 160 390 144 Q400 160 410 144 Q420 160 432 144 Z" fill="#1F4FA3" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"></path>
<path d="M96 156 V232 M118 156 V218" stroke="{INK}" stroke-width="2.5"></path>
<g stroke="{INK}" stroke-width="2.5">
<circle cx="96" cy="196" r="9" fill="#B5527A"></circle><circle cx="96" cy="214" r="9" fill="#B5527A"></circle><circle cx="96" cy="232" r="9" fill="#B5527A"></circle>
<circle cx="118" cy="184" r="8" fill="#FFF4DC"></circle><circle cx="118" cy="200" r="8" fill="#FFF4DC"></circle><circle cx="118" cy="216" r="8" fill="#FFF4DC"></circle>
</g>
<g transform="rotate(3 240 200)">
<rect x="160" y="168" width="160" height="74" rx="3" fill="#E9D29A" stroke="{INK}" stroke-width="4"></rect>
<path d="M166 172 L172 178 M314 172 L308 178" stroke="{INK}" stroke-width="2"></path>
<circle cx="170" cy="176" r="3" fill="#E63B2E"></circle><circle cx="310" cy="176" r="3" fill="#E63B2E"></circle>
<text x="240" y="204" text-anchor="middle" font-family="Bungee, sans-serif" font-size="24" fill="#E63B2E">TAWAD?</text>
<text x="240" y="230" text-anchor="middle" font-family="Bungee, sans-serif" font-size="17" fill="{INK}">NGITI MUNA!</text>
</g>
<path d="M366 156 V182" stroke="{INK}" stroke-width="3"></path>
<circle cx="366" cy="204" r="22" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></circle>
<circle cx="366" cy="204" r="22" fill="none" stroke="#E63B2E" stroke-width="3" stroke-dasharray="2 6"></circle>
<path d="M366 204 L378 192" stroke="#E63B2E" stroke-width="3" stroke-linecap="round"></path>
<path d="M352 226 L340 262 M380 226 L392 262" stroke="{INK}" stroke-width="2.5"></path>
<path d="M334 262 Q366 284 398 262 Z" fill="#D9D2C6" stroke="{INK}" stroke-width="3" stroke-linejoin="round"></path>
<rect x="-4" y="458" width="490" height="80" fill="url(#palWet)" stroke="{INK}" stroke-width="4"></rect>
<ellipse cx="90" cy="500" rx="40" ry="8" fill="#D5E9F2" stroke="{INK}" stroke-width="2"></ellipse>
<ellipse cx="400" cy="512" rx="32" ry="7" fill="#D5E9F2" stroke="{INK}" stroke-width="2"></ellipse>
''', f'''
<defs>
<pattern id="palWeave" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#C99A5B"></rect><path d="M0 0 L10 10 M10 0 L0 10" stroke="#A97B42" stroke-width="1.5"></path></pattern>
</defs>
<rect x="30" y="392" width="422" height="72" fill="#C99A5B" stroke="{INK}" stroke-width="4"></rect>
<path d="M30 416 H452 M30 440 H452" stroke="{INK}" stroke-width="3"></path>
<path d="M40 464 V534 M442 464 V534" stroke="{INK}" stroke-width="12"></path>
<path d="M40 464 V534 M442 464 V534" stroke="#A97B42" stroke-width="6"></path>
<rect x="22" y="380" width="438" height="16" fill="#E9D29A" stroke="{INK}" stroke-width="4"></rect>
<ellipse cx="102" cy="382" rx="62" ry="14" fill="url(#palWeave)" stroke="{INK}" stroke-width="3.5"></ellipse>
<g stroke="{INK}" stroke-width="2.5">
<circle cx="78" cy="368" r="12" fill="#E63B2E"></circle><circle cx="100" cy="364" r="12" fill="#E63B2E"></circle><circle cx="122" cy="368" r="12" fill="#E63B2E"></circle><circle cx="90" cy="352" r="12" fill="#E63B2E"></circle><circle cx="112" cy="350" r="12" fill="#E63B2E"></circle>
</g>
<path d="M74 358 l4 -4 M96 354 l4 -4 M118 358 l4 -4 M86 342 l4 -4 M108 340 l4 -4" stroke="#4E9A5A" stroke-width="3" stroke-linecap="round"></path>
<ellipse cx="241" cy="382" rx="62" ry="14" fill="url(#palWeave)" stroke="{INK}" stroke-width="3.5"></ellipse>
<g stroke="{INK}" stroke-width="2.5">
<ellipse cx="220" cy="362" rx="11" ry="22" transform="rotate(-30 220 362)" fill="#7A4FB8"></ellipse><ellipse cx="244" cy="358" rx="11" ry="22" transform="rotate(-10 244 358)" fill="#7A4FB8"></ellipse><ellipse cx="266" cy="362" rx="11" ry="22" transform="rotate(20 266 362)" fill="#7A4FB8"></ellipse>
</g>
<path d="M230 342 l-6 -8 M246 336 l0 -9 M262 342 l6 -8" stroke="#4E9A5A" stroke-width="4" stroke-linecap="round"></path>
<ellipse cx="380" cy="382" rx="62" ry="14" fill="url(#palWeave)" stroke="{INK}" stroke-width="3.5"></ellipse>
<g stroke="{INK}" stroke-width="2" fill="#4E9A5A">
<circle cx="356" cy="370" r="7"></circle><circle cx="370" cy="372" r="7"></circle><circle cx="384" cy="370" r="7"></circle><circle cx="398" cy="372" r="7"></circle><circle cx="412" cy="370" r="6"></circle>
<circle cx="364" cy="360" r="7"></circle><circle cx="378" cy="360" r="7"></circle><circle cx="392" cy="360" r="7"></circle><circle cx="404" cy="360" r="6"></circle><circle cx="384" cy="350" r="7"></circle>
</g>
''')

# 4. OFFICE: BPO floor at night
SETS["Office"] = ("BPO office (night shift)", "BPO office at night: window with moon and lit city, wall clock at 3:00 AM, PAKI-HOLD ANG ANTOK poster, cubicle partition, desk with monitor bar chart, keyboard and mug", "#2E3A66", f'''
<defs>
<pattern id="offFelt" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#8FA0C8"></rect><circle cx="3" cy="3" r="1.2" fill="#6F80AA"></circle></pattern>
<pattern id="offCarpet" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#4A5578"></rect><circle cx="3" cy="3" r="1.6" fill="#3A4466"></circle><circle cx="9" cy="9" r="1.6" fill="#3A4466"></circle></pattern>
</defs>
<rect x="0" y="0" width="482" height="460" fill="#2E3A66"></rect>
<rect x="28" y="36" width="262" height="214" fill="#1B2550" stroke="{INK}" stroke-width="5"></rect>
<circle cx="236" cy="82" r="22" fill="#FFF4DC"></circle><circle cx="246" cy="76" r="20" fill="#1B2550"></circle>
<g fill="#FFC93C"><circle cx="70" cy="70" r="2.5"></circle><circle cx="120" cy="58" r="2"></circle><circle cx="170" cy="86" r="2.5"></circle><circle cx="96" cy="110" r="2"></circle><circle cx="200" cy="124" r="2"></circle></g>
<g fill="#10162E" stroke="{INK}" stroke-width="2"><rect x="34" y="150" width="50" height="100"></rect><rect x="90" y="120" width="44" height="130"></rect><rect x="140" y="164" width="60" height="86"></rect><rect x="206" y="136" width="40" height="114"></rect><rect x="250" y="176" width="36" height="74"></rect></g>
<g fill="#FFC93C"><rect x="44" y="162" width="8" height="8"></rect><rect x="62" y="184" width="8" height="8"></rect><rect x="98" y="134" width="8" height="8"></rect><rect x="116" y="160" width="8" height="8"></rect><rect x="98" y="196" width="8" height="8"></rect><rect x="150" y="176" width="8" height="8"></rect><rect x="176" y="198" width="8" height="8"></rect><rect x="214" y="150" width="8" height="8"></rect><rect x="228" y="182" width="8" height="8"></rect><rect x="258" y="190" width="8" height="8"></rect></g>
<path d="M159 36 V250 M28 143 H290" stroke="{INK}" stroke-width="5"></path>
<rect x="28" y="36" width="262" height="214" fill="none" stroke="#B8B0A2" stroke-width="2.5"></rect>
<circle cx="392" cy="70" r="32" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></circle>
<path d="M392 70 V48 M392 70 H410" stroke="{INK}" stroke-width="4" stroke-linecap="round"></path>
<circle cx="392" cy="70" r="3.5" fill="{INK}"></circle>
<g stroke="{INK}" stroke-width="2.5" stroke-linecap="round"><path d="M392 42 V46 M420 70 H416 M392 98 V94 M364 70 H368"></path></g>
<rect x="356" y="108" width="72" height="24" rx="5" fill="#FFC93C" stroke="{INK}" stroke-width="3"></rect>
<text x="392" y="126" text-anchor="middle" font-family="Bungee, sans-serif" font-size="14" fill="{INK}">3:00 AM</text>
<g transform="rotate(2 384 196)">
<rect x="308" y="148" width="156" height="92" rx="4" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></rect>
<rect x="308" y="148" width="156" height="14" fill="#E63B2E" stroke="{INK}" stroke-width="3"></rect>
<text x="386" y="192" text-anchor="middle" font-family="Bungee, sans-serif" font-size="19" fill="#E63B2E">PAKI-HOLD</text>
<text x="386" y="222" text-anchor="middle" font-family="Bungee, sans-serif" font-size="19" fill="{INK}">ANG ANTOK</text>
</g>
<rect x="-4" y="262" width="490" height="12" fill="#B8B0A2" stroke="{INK}" stroke-width="3.5"></rect>
<rect x="-4" y="272" width="490" height="188" fill="url(#offFelt)" stroke="{INK}" stroke-width="4"></rect>
<path d="M160 272 V460 M320 272 V460" stroke="#6F80AA" stroke-width="5"></path>
<rect x="-4" y="458" width="490" height="80" fill="url(#offCarpet)" stroke="{INK}" stroke-width="4"></rect>
''', f'''
<rect x="-4" y="404" width="490" height="66" fill="#D9D2C6" stroke="{INK}" stroke-width="4"></rect>
<rect x="-4" y="404" width="490" height="66" fill="url(#offFelt)" fill-opacity="0.25"></rect>
<rect x="-4" y="390" width="490" height="16" fill="#C99A5B" stroke="{INK}" stroke-width="4"></rect>
<rect x="380" y="360" width="20" height="32" fill="#3A3440" stroke="{INK}" stroke-width="3"></rect>
<rect x="354" y="384" width="72" height="8" rx="3" fill="#3A3440" stroke="{INK}" stroke-width="3"></rect>
<rect x="316" y="272" width="148" height="96" rx="8" fill="#3A3440" stroke="{INK}" stroke-width="4"></rect>
<rect x="326" y="282" width="128" height="76" rx="3" fill="#1F4FA3"></rect>
<g fill="#FFF4DC"><rect x="340" y="324" width="16" height="26"></rect><rect x="364" y="312" width="16" height="38"></rect><rect x="388" y="300" width="16" height="50"></rect></g>
<rect x="412" y="290" width="16" height="60" fill="#FFC93C"></rect>
<path d="M336 304 L360 296 L384 284 L420 280" stroke="#FFC93C" stroke-width="3" fill="none" stroke-linecap="round"></path>
<rect x="130" y="380" width="150" height="12" rx="3" fill="#FFF4DC" stroke="{INK}" stroke-width="3"></rect>
<path d="M140 386 H270" stroke="#B8B0A2" stroke-width="3" stroke-dasharray="6 4"></path>
<path d="M46 352 Q40 334 48 326 M58 350 Q52 332 60 324" stroke="#FFF4DC" stroke-width="2.5" fill="none" stroke-linecap="round"></path>
<rect x="34" y="356" width="34" height="36" rx="5" fill="#FFF4DC" stroke="{INK}" stroke-width="3.5"></rect>
<path d="M68 364 Q82 366 80 378 Q78 386 68 386" stroke="{INK}" stroke-width="3.5" fill="none"></path>
<rect x="34" y="368" width="34" height="8" fill="#E63B2E"></rect>
''')

# 5. KANTO: street corner with tricycle
SETS["Kanto"] = ("Kanto na may tricycle", "Kanto street corner: colorful houses, electric pole with tangled wires, BOUNDARY MUNA BAGO KWENTO sign, green tricycle with MANG TONYO painted on the sidecar, sidewalk, road, potted plant", "#8FD3F4", f'''
<defs>
<pattern id="kanRoof" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#B8B0A2"></rect><rect width="4" height="12" fill="#9C948A"></rect></pattern>
<pattern id="kanInk" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.3" fill="{INK}" fill-opacity="0.28"></circle></pattern>
</defs>
<rect x="0" y="0" width="482" height="460" fill="#8FD3F4"></rect>
<g stroke="{INK}" stroke-width="3"><ellipse cx="90" cy="54" rx="34" ry="12" fill="#FFF4DC"></ellipse><ellipse cx="350" cy="40" rx="40" ry="13" fill="#FFF4DC"></ellipse></g>
<path d="M-4 150 L80 110 L164 150 Z" fill="url(#kanRoof)" stroke="{INK}" stroke-width="4" stroke-linejoin="round"></path>
<rect x="0" y="150" width="156" height="252" fill="#F28CB1" stroke="{INK}" stroke-width="4"></rect>
<rect x="30" y="190" width="84" height="66" fill="#FFE3A3" stroke="{INK}" stroke-width="4"></rect>
<path d="M58 190 V256 M86 190 V256 M30 223 H114" stroke="{INK}" stroke-width="3"></path>
<path d="M150 160 L240 116 L330 160 Z" fill="url(#kanRoof)" stroke="{INK}" stroke-width="4" stroke-linejoin="round"></path>
<rect x="156" y="160" width="168" height="242" fill="#FFC93C" stroke="{INK}" stroke-width="4"></rect>
<rect x="186" y="196" width="60" height="60" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></rect>
<path d="M200 196 V256 M216 196 V256 M232 196 V256" stroke="{INK}" stroke-width="2.5"></path>
<rect x="262" y="270" width="44" height="132" fill="#C99A5B" stroke="{INK}" stroke-width="4"></rect>
<circle cx="296" cy="338" r="3.5" fill="{INK}"></circle>
<path d="M318 150 L400 104 L486 150 Z" fill="url(#kanRoof)" stroke="{INK}" stroke-width="4" stroke-linejoin="round"></path>
<rect x="324" y="150" width="162" height="252" fill="#4FB3E8" stroke="{INK}" stroke-width="4"></rect>
<rect x="360" y="184" width="80" height="62" fill="#FFE3A3" stroke="{INK}" stroke-width="4"></rect>
<path d="M360 215 H440" stroke="{INK}" stroke-width="3"></path>
<rect x="116" y="12" width="14" height="392" fill="#B8B0A2" stroke="{INK}" stroke-width="4"></rect>
<rect x="84" y="34" width="78" height="10" fill="#B8B0A2" stroke="{INK}" stroke-width="3"></rect>
<g fill="none" stroke="{INK}" stroke-width="2.5">
<path d="M-4 70 Q50 96 88 40 Q160 92 250 70 Q360 50 486 88"></path>
<path d="M-4 84 Q60 110 100 42 Q170 104 260 84 Q370 66 486 104"></path>
<path d="M120 60 q-18 14 -2 24 q16 8 -4 20 q-14 10 6 16"></path>
<path d="M156 40 Q200 120 300 96 Q400 74 486 120"></path>
</g>
<g transform="rotate(-4 123 236)">
<rect x="20" y="202" width="206" height="66" rx="5" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></rect>
<text x="123" y="232" text-anchor="middle" font-family="Bungee, sans-serif" font-size="19" fill="#E63B2E">BOUNDARY MUNA</text>
<text x="123" y="256" text-anchor="middle" font-family="Bungee, sans-serif" font-size="16" fill="{INK}">BAGO KWENTO</text>
</g>
<rect x="-4" y="400" width="490" height="34" fill="#D9D2C6" stroke="{INK}" stroke-width="4"></rect>
<rect x="-4" y="432" width="490" height="106" fill="#6E6A72" stroke="{INK}" stroke-width="4"></rect>
<path d="M10 500 H60 M100 500 H150 M190 500 H240 M280 500 H330 M370 500 H420" stroke="#FFF4DC" stroke-width="5" stroke-linecap="round"></path>
<path d="M276 300 V350 M458 300 V350" stroke="{INK}" stroke-width="5"></path>
<path d="M254 296 Q258 280 280 278 L462 278 Q476 280 476 296 L476 306 L254 306 Z" fill="#2F6E3A" stroke="{INK}" stroke-width="4" stroke-linejoin="round"></path>
<path d="M254 300 H476" stroke="#FFC93C" stroke-width="3"></path>
<circle cx="440" cy="446" r="26" fill="{INK}"></circle><circle cx="440" cy="446" r="11" fill="#B8B0A2" stroke="{INK}" stroke-width="3"></circle>
<path d="M418 360 L452 360 L466 390 L466 432 L410 432 Z" fill="#E63B2E" stroke="{INK}" stroke-width="4" stroke-linejoin="round"></path>
<path d="M256 396 Q254 344 300 340 L420 340 L434 352 L434 434 L270 434 Q256 420 256 396 Z" fill="#4E9A5A" stroke="{INK}" stroke-width="4" stroke-linejoin="round"></path>
<path d="M296 434 L434 352 L434 434 Z" fill="url(#kanInk)"></path>
<rect x="306" y="348" width="104" height="40" rx="10" fill="#1B1410"></rect>
<rect x="316" y="356" width="84" height="26" rx="6" fill="#FFF4DC" stroke="{INK}" stroke-width="2.5"></rect>
<path d="M258 402 H434" stroke="#FFC93C" stroke-width="5"></path>
<text x="344" y="424" text-anchor="middle" font-family="Bungee, sans-serif" font-size="15" fill="#FFC93C">MANG TONYO</text>
<circle cx="292" cy="446" r="26" fill="{INK}"></circle><circle cx="292" cy="446" r="11" fill="#B8B0A2" stroke="{INK}" stroke-width="3"></circle>
<path d="M446 362 L458 332 L470 330" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>
<path d="M446 362 L458 332 L470 330" stroke="#B8B0A2" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>
<rect x="418" y="352" width="30" height="10" rx="5" fill="{INK}"></rect>
<circle cx="264" cy="380" r="7" fill="#FFF4DC" stroke="{INK}" stroke-width="3"></circle>
''', f'''
<path d="M6 466 L58 466 L52 530 L12 530 Z" fill="#C99A5B" stroke="{INK}" stroke-width="4" stroke-linejoin="round"></path>
<path d="M2 466 H62" stroke="{INK}" stroke-width="6" stroke-linecap="round"></path>
<path d="M32 466 Q10 440 14 412 Q30 430 32 466 M32 466 Q36 428 58 414 Q60 444 32 466 M32 466 Q28 430 34 398 Q44 430 32 466" fill="#4E9A5A" stroke="{INK}" stroke-width="3" stroke-linejoin="round"></path>
''')

# 6. ESKWELA: school gate with Kuya Migs' cart
SETS["Eskwela"] = ("Eskwela gate", "Elementary school gate: blue arch MABABANG PAARALAN, open yellow gate, MAY TIRA SA BAON? IPON 'YAN! board, trees, schoolyard building, Kuya Migs fishball cart with orange umbrella", "#8FD3F4", f'''
<defs>
<pattern id="eskInk" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.3" fill="{INK}" fill-opacity="0.28"></circle></pattern>
<pattern id="eskUmb" width="24" height="30" patternUnits="userSpaceOnUse"><rect width="12" height="30" fill="#F07A2A"></rect><rect x="12" width="12" height="30" fill="#FFF4DC"></rect></pattern>
</defs>
<rect x="0" y="0" width="482" height="460" fill="#8FD3F4"></rect>
<g stroke="{INK}" stroke-width="3"><ellipse cx="60" cy="50" rx="34" ry="12" fill="#FFF4DC"></ellipse><ellipse cx="420" cy="38" rx="36" ry="12" fill="#FFF4DC"></ellipse></g>
<g stroke="{INK}" stroke-width="4">
<circle cx="40" cy="170" r="50" fill="#4E9A5A"></circle><circle cx="96" cy="150" r="44" fill="#4E9A5A"></circle>
<circle cx="390" cy="160" r="46" fill="#4E9A5A"></circle><circle cx="450" cy="176" r="44" fill="#4E9A5A"></circle>
</g>
<circle cx="40" cy="170" r="50" fill="url(#eskInk)"></circle><circle cx="450" cy="176" r="44" fill="url(#eskInk)"></circle>
<rect x="136" y="210" width="208" height="210" fill="#FFE3A3"></rect>
<rect x="170" y="232" width="140" height="120" fill="#C99A5B" stroke="{INK}" stroke-width="3.5"></rect>
<path d="M164 232 L240 204 L316 232 Z" fill="#E63B2E" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"></path>
<g fill="#FFF4DC" stroke="{INK}" stroke-width="2.5"><rect x="182" y="250" width="26" height="22"></rect><rect x="226" y="250" width="26" height="22"></rect><rect x="270" y="250" width="26" height="22"></rect><rect x="182" y="290" width="26" height="22"></rect><rect x="270" y="290" width="26" height="22"></rect></g>
<rect x="228" y="296" width="24" height="56" fill="#1F4FA3" stroke="{INK}" stroke-width="2.5"></rect>
<rect x="136" y="352" width="208" height="68" fill="#D9B98A"></rect>
<rect x="-4" y="208" width="114" height="214" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></rect>
<rect x="372" y="208" width="114" height="214" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></rect>
<rect x="-4" y="198" width="114" height="14" fill="#FFC93C" stroke="{INK}" stroke-width="3.5"></rect>
<rect x="372" y="198" width="114" height="14" fill="#FFC93C" stroke="{INK}" stroke-width="3.5"></rect>
<rect x="-4" y="372" width="114" height="50" fill="#1F4FA3" stroke="{INK}" stroke-width="4"></rect>
<rect x="372" y="372" width="114" height="50" fill="#1F4FA3" stroke="{INK}" stroke-width="4"></rect>
<rect x="100" y="120" width="40" height="302" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></rect>
<rect x="342" y="120" width="40" height="302" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></rect>
<rect x="94" y="110" width="52" height="16" fill="#1F4FA3" stroke="{INK}" stroke-width="3.5"></rect>
<rect x="336" y="110" width="52" height="16" fill="#1F4FA3" stroke="{INK}" stroke-width="3.5"></rect>
<path d="M104 128 Q241 50 378 128 L378 160 Q241 88 104 160 Z" fill="#1F4FA3" stroke="{INK}" stroke-width="4" stroke-linejoin="round"></path>
<rect x="150" y="100" width="182" height="30" rx="6" fill="#1F4FA3"></rect>
<text x="241" y="122" text-anchor="middle" font-family="Bungee, sans-serif" font-size="15" fill="#FFF4DC">MABABANG PAARALAN</text>
<g stroke="{INK}" stroke-width="5"><path d="M140 300 V420 M150 296 V420 M160 292 V420 M170 288 V420"></path><path d="M342 300 V420 M332 296 V420 M322 292 V420 M312 288 V420"></path></g>
<g stroke="#FFC93C" stroke-width="2.5"><path d="M140 300 V420 M150 296 V420 M160 292 V420 M170 288 V420"></path><path d="M342 300 V420 M332 296 V420 M322 292 V420 M312 288 V420"></path></g>
<path d="M140 300 L170 288 M140 360 L170 352 M342 300 L312 288 M342 360 L312 352" stroke="{INK}" stroke-width="5"></path>
<g transform="rotate(-3 80 272)">
<rect x="2" y="214" width="158" height="116" rx="5" fill="#FFF4DC" stroke="{INK}" stroke-width="4"></rect>
<circle cx="14" cy="226" r="3.5" fill="#E63B2E"></circle><circle cx="148" cy="226" r="3.5" fill="#E63B2E"></circle>
<text x="81" y="250" text-anchor="middle" font-family="Bungee, sans-serif" font-size="17" fill="{INK}">MAY TIRA</text>
<text x="81" y="276" text-anchor="middle" font-family="Bungee, sans-serif" font-size="17" fill="{INK}">SA BAON?</text>
<text x="81" y="312" text-anchor="middle" font-family="Bungee, sans-serif" font-size="18" fill="#E63B2E">IPON 'YAN!</text>
</g>
<rect x="-4" y="420" width="490" height="40" fill="#D9D2C6" stroke="{INK}" stroke-width="4"></rect>
<path d="M440 300 V420" stroke="{INK}" stroke-width="5"></path>
<path d="M386 312 Q440 262 494 312 Z" fill="url(#eskUmb)" stroke="{INK}" stroke-width="4" stroke-linejoin="round"></path>
<rect x="396" y="360" width="90" height="56" rx="6" fill="#F07A2A" stroke="{INK}" stroke-width="4"></rect>
<rect x="396" y="350" width="90" height="12" fill="#B8B0A2" stroke="{INK}" stroke-width="3.5"></rect>
<text x="440" y="396" text-anchor="middle" font-family="Bungee, sans-serif" font-size="17" fill="#FFF4DC">MIGS</text>
<circle cx="412" cy="424" r="12" fill="{INK}"></circle><circle cx="412" cy="424" r="4.5" fill="#B8B0A2"></circle>
<path d="M410 348 Q406 336 412 328 M426 348 Q422 336 428 328" stroke="#FFF4DC" stroke-width="2.5" fill="none" stroke-linecap="round"></path>
<rect x="-4" y="458" width="490" height="80" fill="#D9B98A" stroke="{INK}" stroke-width="4"></rect>
<path d="M20 500 H70 M110 500 H160 M200 500 H250 M290 500 H340 M380 500 H430" stroke="#FFF4DC" stroke-width="5" stroke-linecap="round"></path>
''', f'''
<rect x="-4" y="480" width="96" height="54" fill="#C99A5B" stroke="{INK}" stroke-width="4"></rect>
<path d="M-4 482 Q10 452 26 470 Q38 444 56 466 Q72 446 92 482 Z" fill="#4E9A5A" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"></path>
<circle cx="30" cy="466" r="5" fill="#F28CB1" stroke="{INK}" stroke-width="2"></circle>
<circle cx="66" cy="470" r="5" fill="#FFC93C" stroke="{INK}" stroke-width="2"></circle>
''')

for name, (title, aria, bg, back, front) in SETS.items():
    (OUT / f"{name}.dc.html").write_text(page(name, title, aria, bg, back.strip(), front.strip()),
                                         encoding="utf-8", newline="\n")
    print("wrote", name)
