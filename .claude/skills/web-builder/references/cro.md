# Expert CRO, design and performance playbook

What conversion specialists, UX designers and performance engineers check that average page builders skip.

## 1. Conversion psychology (LIFT-style audit, run on every draft)
| Factor | Question | Typical fix |
|---|---|---|
| Value proposition | Why this, from us, now? Is it obvious in 5 s? | Sharper headline: outcome + who + how |
| Relevance | Does the page continue the ad's exact promise and visual? | Reuse the ad hook as headline; same hero image/video frame |
| Clarity | Can they say what it is and what to do after one glance? | Cut words, one CTA, visual hierarchy |
| Anxiety | What scares them? (scam, price, "di ako techy", data) | Proof near the CTA, payment options, real contact info, privacy line |
| Distraction | What competes with the CTA? | Remove nav, extra links, sliders, popups |
| Urgency | Why now? | Real deadline/slots only; otherwise use cost-of-waiting copy |

Principles that move numbers: message match, one goal per page, specificity, proof next to the ask, friction removal, CTA visible at every scroll depth (sticky bar), risk reversal when real.

## 2. Copy craft for pages
- Headline: outcome the visitor wants + timeframe/mechanism. ≤12 words. Test it as a 5-second test: hide the page after 5 s, can a stranger say what it is?
- Subhead: the how (mechanism) or the who.
- Bullets: outcome first, feature second ("Hindi mo na kailangan mag-shoot → gamit yung AI clone mo").
- CTA buttons: first person, outcome verb ("Gusto ko ng sample", "I-reserve ang slot ko"). A micro-line under it removes anxiety ("Libre ang consultation · Walang bayad para magtanong").
- Proof copy: specific (who, what result, how long), with a face/name/logo when permitted.
- FAQ answers objections in the customer's words, shortest answer first.
- Use the same words as the ad and the chat opener (scent trail).

## 3. Visual design system
- **Hierarchy:** one dominant element per screen (headline or CTA); size, weight and contrast decide what's read first. Squint test: the CTA must still stand out.
- **Type scale:** ~1.25 ratio (e.g. 16 / 20 / 25 / 31 / 39 / 49). Body 16-18 px, line-height 1.5-1.7, line length 45-75 characters.
- **Spacing:** 8-pt grid (8, 16, 24, 32, 48, 64). More space between sections than inside them.
- **Color:** 60-30-10 (background / surface / accent). The accent color is reserved for CTAs and key highlights only.
- **Layout:** single column on mobile; Z-pattern hero on desktop (headline left, visual right or centered stack); F-pattern for text sections.
- **Imagery:** real photos/footage of the product, team, result or process beat stock. Faces looking toward the CTA. No stock people as customers.
- **Motion:** subtle only (fade/slide 200-300 ms, respect `prefers-reduced-motion`). No auto-sliders/carousels for key info.
- **Consistency:** same button style, radius and icon set everywhere.

## 4. Performance budget (Core Web Vitals)
- Targets: LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1 on a mid-range Android over 4G.
- Hero image: WebP/AVIF, ≤150 KB, `fetchpriority="high"`, not lazy. Everything below the fold lazy.
- Width/height (or `aspect-ratio`) on every image, video and embed to stop layout shift.
- Fonts: max 2 weights preloaded; `display=swap`; system font fallback.
- JS: vanilla, deferred, <30 KB of our own. Third-party embeds (YouTube, maps, chat widgets) load on click (facade pattern): show a poster, swap in the iframe on tap.
- Compress: `ffmpeg` for MP4 (H.264, CRF 26-28, `-movflags +faststart`, 720p for mobile hero); images to WebP with Pillow (`Image.open(p).save(out, 'WEBP', quality=78)`) or `ffmpeg -i in.png -q:v 78 out.webp` (`cwebp` isn't installed).

## 5. Facebook / Instagram in-app browser quirks
- Most PH ad traffic opens inside the FB/IG in-app browser: test there in mind.
- Use `100svh`/`100dvh` or no full-height hero; `100vh` jumps when the toolbar hides.
- Autoplay works only muted + `playsinline`.
- `target="_blank"` and popups can be blocked; m.me links may open the Messenger app: that's fine, but keep the CTA a plain link, not a JS popup.
- Third-party cookies are limited: rely on Pixel + Conversions API for tracking, pass `fbclid`/UTMs through.
- No "download our app", no forced login, no interstitials.

## 6. Forms and lead capture
- Fewest fields that qualify: name + mobile/Messenger (+ 1 qualifying question). Each extra field costs leads.
- Labels above fields, correct `inputmode`/`type` (tel, email), autocomplete attributes, big tap targets, inline errors.
- PH Data Privacy Act (RA 10173, NPC Circular 2023-04): at the point of collection, a plain-language notice saying who collects, what data, why, how long it's kept, and the visitor's rights and how to use them (a short notice + link to the full policy is fine). Consent is an active choice: an **unticked** checkbox, specific to the purpose, recorded with the submission, and as easy to withdraw as to give.
- Thank-you page with clear next step; fire the conversion event there.
- Spam: honeypot field over CAPTCHA.

## 7. Tracking and measurement
- Pixel: `PageView` on load; `Contact` on Messenger/WhatsApp click; `Lead` on form submit/thank-you; `ViewContent` on product pages.
- Conversions API for reliability: for static sites use the one-click **"Conversions API with Meta"** in Events Manager (launched Apr 2026, no hosting, mirrors browser events); the CAPI Gateway needs Del's own AWS/GCP server, so skip it. Events Manager calls the pixel a "dataset" (same ID). Dedupe browser + server events with `event_id`.
- Health and wellness pages (supplements, clinics, some beauty; verified 2026-11-13): Meta classifies each data source. Level 1 strips URL and custom parameters, Level 2 blocks mid/lower-funnel standard events (Lead, AddToCart, Purchase), Level 3 blocks all events; custom events/conversions are blocked until reviewed. Check Events Manager › Settings › Manage data source categories before promising conversion tracking, don't build the funnel on UTM/`ref` data for these clients, and use Messenger conversations as the KPI.
- Free behavior analytics: Microsoft Clarity (heatmaps, recordings) for audits, with a privacy-policy mention.
- UTM naming: `utm_source=facebook&utm_medium=paid&utm_campaign=<offer>&utm_content=<ad-id>`.

## 8. Accessibility and SEO basics
- One H1; logical H2/H3; alt text that describes; contrast ≥4.5:1 for text; focus styles visible; buttons are `<a>`/`<button>`, not divs.
- Unique title (≤60 chars) and meta description (≤155); OG tags; canonical URL once hosted; `LocalBusiness` JSON-LD for local clients with real NAP (name, address, phone).
- `lang` attribute (`fil` for Taglish pages, `en` for English).

## 9. Trust and legal (PH)
- Real business name, contact and location (or service area) in the footer.
- Privacy policy page when collecting any personal data; terms page for paid offers; refund policy if selling online.
- DTI/SEC/FDA/LTS numbers only when the client provides them.
- "Not affiliated with Meta/Facebook" line on pages that talk about Facebook ads.

## 10. Testing roadmap (after launch)
1. Headline (biggest lever) → 2. Hero visual/video → 3. Offer framing → 4. CTA copy/placement → 5. Proof placement → 6. Form length. One change at a time; judge on conversions, not clicks; ~100 conversions per variant for confidence, otherwise call it directionally.
