# Website quality bar (ship at 9+/10 only)

## Expert panel review (every build)
1. **CRO specialist**: 5-second test, message match, one goal, anxiety and distraction (LIFT table in `cro.md`).
2. **Direct-response copywriter**: headline specificity, bullets as outcomes, CTA wording, objection handling.
3. **UI/UX designer**: hierarchy (squint test), type scale, spacing, color discipline, mobile thumb reach, consistency.
4. **Performance engineer**: page weight, LCP/CLS/INP risks, lazy loading, embeds as facades.
5. **Compliance and trust reviewer**: claims, fake proof, privacy notice, Meta/health rules, real contact info.
6. **Target customer on a mid-range Android in the FB app**: Do I get it, trust it, and know what to tap?

## Scorecard (0-10 each)
| # | Criterion | 10 looks like |
|---|---|---|
| 1 | Clarity (5-second test) | What / who / next obvious above the fold on 375 px |
| 2 | Message match | Headline, visual and CTA continue the ad's promise |
| 3 | Offer & copy | Specific outcome headline, benefit bullets, objection FAQ |
| 4 | Proof & trust | Real proof near the CTA; real contact; no fake signals |
| 5 | CTA & friction | One action, visible at every scroll depth, minimal fields |
| 6 | Visual design | Clear hierarchy, consistent system, brand-correct, premium feel |
| 7 | Mobile UX | Thumb-friendly, no horizontal scroll, sticky bar never covers content |
| 8 | Speed | Under budget; LCP image optimized; no layout shift |
| 9 | Tracking & tech | Pixel/events, UTM passthrough, OG preview, no console errors |
| 10 | Compliance & accessibility | Claims gate passed, privacy notice, contrast, alt text (anything failing the claims gate = 0, can't ship) |

## Score caps first
Apply the caps in `john-bojo\references\funnel-standards.md` (no VOC source → Hook/Relevance ≤7, no proof asset → Proof ≤6 + PREVIEW, unconfirmed claim → Compliance 0, broken funnel promise → Match ≤6, soft fake scarcity → Compliance ≤5) before averaging. Self-scores ran ~3 points high versus a blind panel in the 2026-11-13 test: when unsure between two scores, take the lower.

## Ship rule
Average ≥9.0, nothing below 8, compliance 10. Loop: build → panel → fix the 3 weakest items → re-check in the Browser pane → re-score, up to 3 passes. Missing proof or a weak offer is an upstream problem: tell Del rather than dressing it up.
Three possible outcomes, stated in the delivery with the one-line scorecard:
- **SHIP**: passes the bar.
- **PREVIEW: blocked on <items>**: craft is at bar but real inputs are missing (proof, approvals, assets, links). List exactly what unblocks it.
- **REWORK**: craft below bar after 3 passes; say which criterion and why.

## Calibration (score against these anchors, not against feel)
- 5/10 hero: "Welcome to Viral UGC Promoter! We offer the best video services." + 3 nav links + stock photo + "Contact Us".
- 7/10 hero: clear outcome headline and one CTA, but generic ("Professional video ads for your business"), no mechanism, stock-looking visual, CTA "Message us".
- 8/10 hero: specific outcome + mechanism subhead + first-person CTA, but the visual doesn't show the product working and there's no anxiety-reducing micro-line.
- 10/10 hero: "Video ads na may sarili mong AI clone, ready in [n] days" · subhead "Hindi mo na kailangan mag-shoot: isang face scan lang, kami na sa script, edit at ads." · button "Gusto ko ng sample" · micro-line "Sasagot kami sa Messenger within the hour" · hero = real sample ad playing muted. (Fill [n] and every claim from the brand card; this is a format example.)
