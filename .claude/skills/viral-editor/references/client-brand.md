# Client intake: their details, their raw, their brand

Every client ad must look and sound like **the client's** business, built from **their** footage and facts. Generic Viral styling on a client ad reads as a template and the owner won't trust it. Do this before the Edit Map.

## 1. Collect (check memory + John Bojo card first; ask Del only for what's missing)
| Item | Where it goes in the edit |
|---|---|
| Business name, page name (some clients forbid page names in copy) | logo bug, end card, VO |
| Logo (PNG, transparent) + logo animation if any | brand bug top-left, logo reveal card, end card badge |
| Colors (primary, secondary, accent) | theme `accent` / `accent2` / `glow` / `panel`, sticker colors, chips, highlight word |
| Fonts (or the closest free match) | theme `head` font; captions stay readable sans |
| Tagline, CTA wording, contact (Messenger/WhatsApp/number), branches/address | end card, CTA super, `pin` stickers |
| Products/services + exact names, offers, promo dates | supers, chips, checklist (no price unless the client ad allows it; Viral's own ads never show price) |
| Proof they own: real reviews, real numbers, certifications (FDA, permits) | badge stickers, counters; no invented proof, mock = SAMPLE |
| Raw footage/photos they sent | the main visuals (see order below) |
| Banned words / policy notes (clinics, supplements) | check every super and VO line |
| Audience + language/tone (Taglish level, English for intl) | text style and VO |

Save it as `projects\<job>\work\brand.json` so every ad in the batch uses the same kit:
```json
{"name": "Sample Spa", "logo": "src/brand/logo.png", "colors": {"accent": "#2F5D50", "accent2": "#F3EBDD", "glow": "#9DBFA8"},
 "font": "Newsreader", "tagline": "...", "cta": "Message us to book", "contact": "m.me/...", "branches": ["Cainta"],
 "products": ["..."], "proof": ["..."], "banned": ["..."], "tone": "calm English-leaning Taglish", "no_page_name": false}
```

## 2. Raw-first visual order
1. The client's own footage and photos (shop, product, team, process, real customers with consent).
2. Their past ads/posts (only clean frames; crop old prices, other pages' handles).
3. Our shoots or AI clone of the client (with approval).
4. Generated stills of *their* product (free_gen edit with their product photo), never a different product.
5. Stock only for the viewer's side (person scrolling, busy owner) — never as the client's shop, staff, product or result.
Sort their raw by the niche's proof shots (`niches.md`) and map each VO line to a clip before building. If a line has no matching raw, list it and ask Del for that shot instead of faking it.

## 3. Brand into the engine (portfolio theme)
```python
THEME = dict(accent=<primary>, accent2=<secondary>, glow=<accent>, panel=<dark of primary>, ink="#fff",
             head=<font family loaded in PortfolioAd>, logo="portfolio/brand/<client>_logo.png", badge="portfolio/brand/<client>_badge.png",
             tag="")   # tag "" = no "CONCEPT AD" label on real client ads
```
- Put logos in `reels\public\portfolio\brand\`. New fonts: add a FontFace in PortfolioAd.tsx and the file in `public\portfolio\fonts\`.
- Stickers take the theme colors automatically; pass `color=` only for semantic colors (red ✕, green ✓).
- Highlight word in supers/captions = client accent, not Viral gold.
- End card: client logo + their CTA + contact/branches. Viral's name appears nowhere on a client ad unless Del asks.

## 4. Brand check before render (add to QC line 9)
Logo correct and sharp · colors match the kit · client's product/shop is what's on screen · names/prices/branches exactly as given · no other brand's footage or handles · banned words absent · CTA = client's CTA.
