# Market sophistication (Schwartz)

Sophistication = how many similar claims this market has already heard. Diagnose it per product + market + city (e.g. "melasma treatment, Metro Manila"; "AI editing course, PH freelancers"), not per brand. A market's stage decides what kind of message can still get attention.

| Stage | Market state | What works | Clinic example | Signs in the ads |
|---|---|---|---|---|
| 1 | New; nobody is claiming yet | Simple direct claim | "Nawawala ang dark spots" | Few competitors, plain claims |
| 2 | Others copied the claim | Bigger, faster, stronger claim or a better offer | "Mas mabilis", "mas mura" | Promo wars, discounts, superlatives |
| 3 | Claims exhausted, people skeptical | A new mechanism: HOW it works differently | "Assessment-first plan" | Mostly bigger-claim and discount ads, few explain how |
| 4 | Mechanisms copied | A better, more specific mechanism + proof | "Bakit 3 layers ang tinitingnan namin" + case | Many named-method ads |
| 5 | Market tired, believes nothing | Identification: identity, for-whom, story, experience | "Para sa mga nanay na laging nasa initan" | Everyone has mechanism + proof; responses keep dropping |

How the stage changes the message: stage 3 introduces the mechanism, stage 4 elaborates it (steps, why each step, proof per step), stage 5 wraps it in identity ("para sa [persona] na [sitwasyon]").

## Diagnosis procedure (Mode C)

1. **Collect 15-30 competitor ads** from Meta Ad Library (country PH, keyword + competitor pages, Active only). Ads that have run 30+ days are probably profitable: weight them more. Del can paste them, or open `facebook.com/ads/library` in the browser pane and read it with `get_page_text` (no screenshots).
2. **Collect customer voice**: answers to "Ano ang nasubukan mo na bago ka nag-message?" Many failed solutions = higher stage.
3. **Classify each ad**: Stage 1 simple claim, 2 bigger claim/offer, 3 mechanism, 4 mechanism + proof/specifics, 5 identity/for-whom.
4. **Distribution**: count per stage + the most repeated claims, hooks, offers and phrases.
5. **Diagnose** the market's stage with evidence from the ads and the VOC.
6. **Saturated vs missing**: what the market has heard too much, and what nobody uses (angles, mechanisms, identities, proof types, offers).
7. **Our message vs the market**: are we blending in?
8. **5 angles** that fit the stage and aren't saturated: name, why not saturated, mechanism or identity idea from real differentiators only, 3 hooks (first 3 s), best awareness level.
9. **Offer structure** (value, risk reversal, urgency) that stands out against the competitor offers.
10. **End** with the top 3 angles to test first and a simple test plan.

## Output tables

Ad classification:
| # | Advertiser | Hook | Main claim | Offer | Stage | Running since |
|---|---|---|---|---|---|---|

Distribution:
| Stage | Count | % | Most repeated phrases |
|---|---|---|---|

Saturated / missing:
| Saturated (narinig na nila) | Missing (walang gumagamit) |
|---|---|

Save the stage, the saturated list and the missing list to the brand's Strategy Card.

## Rules
- Don't invent facts, numbers or credentials; mark anything uncertain.
- Meta policy: no guaranteed results, no before/after that implies personal attributes, no "you have X condition" phrasing.
- Never name or attack a competitor in our ads; red-flag ads describe practices, not brands.
