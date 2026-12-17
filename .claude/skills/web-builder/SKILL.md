---
name: web-builder
description: >-
  Del's website and landing-page builder. Plans, writes and codes high-converting,
  mobile-first pages for every brand and client (ACU, Viral UGC Promoter, HCSI,
  AdGenius, Yumchi, product, supplement and safety brands, clinics, real estate, intl
  clients): offer/sales landing pages, lead-gen and booking pages, VSL pages,
  agency/service sites, product pages, webinar sign-ups, link-in-bio and thank-you
  pages, plus redesigns and page audits. Ships a single fast static site (HTML/CSS/
  vanilla JS) with Messenger/WhatsApp/form CTAs, Meta Pixel slots, UTM passthrough,
  share previews and a private preview link. Use it whenever Del says website,
  landing page, sales page, funnel page, "gawan mo ng site/page", "i-redesign",
  "ayusin yung landing page", or needs a page an ad will send traffic to.
---

# Web builder

Every page exists to move one visitor to one action (message, book, buy, sign up). Build for the Facebook in-app browser on a mid-range Android phone first, desktop second. Reply to Del in short Taglish; page copy follows the brand's language rules.

## Non-negotiables (read before every job)

`.claude\skills\john-bojo\references\funnel-standards.md` holds the 9 funnel standards a blind expert panel found missing in the first tests: customer words first (VOC source or HYPOTHESIS + proven control), proof first, outcome before process, one asset one idea, qualify at every step, same promise through the funnel, one fact sheet per job (`work\facts.md`), honest scarcity + AI labels, and a test plan instead of confidence. Its score caps apply before any rubric average, and anything going live with ad spend gets a blind reviewer subagent; report its score, not only yours.

## Step 0: Load only what the page needs

1. Brand **Strategy Card**: `John Bojo\brands\<slug>.md` (offer, angle, awareness level, saturated claims, compliance). No card and the page sells something → run the `john-bojo` skill for the offer/angle first, or label guesses `ASSUMPTION`.
2. Brand memory file in `docs\brands\` (studio kit) (colors, prices, bans). Brand colors/fonts also sit in the studio `CLAUDE.md` "Brand rules".
3. The ad or video that will drive traffic, if any: the page headline must match its hook (message match).

## Step 1: Intake (ask once, max 5 numbered questions)

Must-haves, never guessed: conversion action + destination link (m.me page, wa.me number, form, checkout, booking), offer and price, who it's for, real proof on hand (with permission), assets (logo, hero video, photos), where it will be hosted (domain or "preview lang"). Del says "ikaw na bahala" → continue, use `KAILANGAN PA` placeholders that are visibly marked on the page (`.todo` class; unset CTA links get a red dashed outline automatically), never invented values. Keep one list of them in `projects\site-<slug>\work\open-items.md` and repeat it in the chat reply; no checklist box on the page itself.

## Step 2: Pick the page type and blueprint

Open `references/blueprints.md` and take the matching section order:
offer/sales landing, lead-gen/booking, VSL page, agency/service site (multi-page), product page, webinar sign-up, link-in-bio, thank-you page, audit/redesign.

Read `references/cro.md` before the first build of a session: LIFT audit table, page-copy craft, design system (type scale, 8-pt spacing, 60-30-10 color, hierarchy), Core Web Vitals budget, FB in-app browser quirks, form rules, tracking (incl. health/wellness limits), PH trust/legal items and the post-launch testing order.

Write the copy section by section into the blueprint before touching layout. Copy rules:
- Above the fold answers 3 things in under 5 seconds: what it is, who it's for, what to do next. Headline = the ad's promise in the customer's words; subhead = the mechanism or the "how"; one primary CTA; hero visual/video.
- One primary action per page. Secondary links (FAQ, details) never compete in color with the CTA.
- CTA text says the outcome: "I-message kami para sa slot" beats "Submit". Repeat the CTA after every major section and in a sticky mobile bar.
- Objections become FAQ items, taken from the card's VOC or real chat questions.
- Taglish level per brand (brand notes in docs\brands); Viral UGC calls the reader "ka-negosyo"; intl clients and the English-only clinics get English.

## Step 3: Build

Start from `templates/landing.html` (single file, brand tokens on `:root`, sticky CTA, FAQ, video slot, Pixel/UTM/OG snippets). Copy it to `projects\site-<slug>\site\index.html`, assets to `site\assets\`.

Tech rules:
- Plain HTML/CSS/vanilla JS. No frameworks, no build step, no Tailwind CDN in production. Multi-page sites = separate HTML files sharing `assets/style.css`.
- Speed: total page ≤1.5 MB before the video; images WebP, sized to display width (hero ≤1600 px), `loading="lazy"` below the fold, explicit width/height. Fonts: Poppins from Google Fonts with `display=swap` (Strretch Sans only if its license covers web embedding; ask).
- Video: website videos are 16:9 (brand notes in docs\brands). VSL with sound → click-to-play with a poster frame (YouTube unlisted embed via `youtube-nocookie.com`, or self-hosted MP4 ≤10 MB, H.264, `preload="none"`). Silent b-roll background → muted, `playsinline`, autoplay loop, ≤4 MB.
- Mobile: design at 375 px first; tap targets ≥44 px; body text ≥16 px; no horizontal scroll; sticky CTA bar under 64 px that never covers content.
- Tracking: Meta Pixel `PageView` + `Contact` on CTA click (template fires it, then navigates after 250 ms so the event isn't lost) or `Lead` on the thank-you page. UTM values (not `fbclid`) go into the m.me `ref` param; skip that for health/wellness data sources. Never put personal data in URLs.
- Ad-matched headlines: when several ads point to one page, give each ad a `?v=<key>` link and fill the template's `V` map so the headline repeats that ad's hook. No driving ad given yet → headline from the card's top-performing angle + 2 variants in `V`.
- 9:16 sample ads on a 16:9 page: the template's phone-frame row (swipe on mobile, click-to-play, posters). The hero stays 16:9 (Del's rule); if only 9:16 assets exist, show one phone frame beside the headline on desktop, under it on mobile.
- CTA wording: buttons use short first-person outcome text ("Gusto ko ng sample"); the brand's CTA line (Viral UGC "Message Us Now to Secure Yours", ACU "MESSAGE US") goes on the final CTA block heading.
- No logo file → the template's text wordmark in the heading font, never a made-up logo.
- Privacy page: `templates/privacy.html` (PH NPC plain-language notice); add terms only for paid/checkout offers.
- Share preview: `og:title`, `og:description`, `og:image` (1200×630 JPG), favicon, `<title>` and meta description. Local businesses get `LocalBusiness` JSON-LD with the real address/phone only.
- Forms: Google Forms / Tally / Formspree embed or link, chosen with Del. Collecting personal data needs a privacy notice link; Meta also wants a privacy policy URL for lead ads.
- Accessibility: contrast ≥4.5:1 (gold `#FFC20E` text only on black/dark), alt text, labels on inputs, `lang` set.

## Step 4: Compliance and honesty gate

- No fake proof: no invented testimonials, review stars, "37 people viewing", fake countdowns or "slots left" that aren't real. Mock numbers carry a visible `SAMPLE` label.
- Claims follow the brand card + `.claude\skills\john-bojo\references\compliance.md`: no guaranteed income or results, no before/after or personal-attribute lines for merch/beauty/supplement clients, no "BFP-approved"/"FDA-approved" unless documented (show the FDA FR number instead), real estate: no ROI promises.
- Prices: confirm before reusing an old one (ACU's may rise).
- Privacy: no client names, private chats or Del's personal phone/email unless he gives them for this page.

## Step 5: QA (cheap)

1. Serve locally: add an entry to the studio `.claude\launch.json` (create the file if missing): `{"name": "site-<slug>", "runtimeExecutable": "python", "runtimeArgs": ["-m", "http.server", "<port>", "--directory", "projects/site-<slug>/site"], "port": <port>}`, then `preview_start` with that name; `preview_stop` when done.
2. In the Browser pane: `resize_window` mobile (375×812) and desktop; one scaled screenshot each (`scale` 0.5). Check above-the-fold, sticky bar, video, FAQ toggle, every CTA link, console errors (`read_console_messages onlyErrors`). Reset the viewport to desktop after.
3. Page weight: `du -sh site` and the largest files. Fix anything over budget.
4. Re-read the copy once against the gate in Step 4.
5. **Expert review loop (mandatory):** run `references/rubric.md` (CRO specialist, DR copywriter, UI/UX designer, performance engineer, compliance reviewer, target customer on a mid-range Android). Fix the 3 weakest items, re-check in the pane, re-score. Ship only at average ≥9.0, nothing below 8, compliance 10. If the only thing below the bar is missing input (proof, approvals, assets), deliver it as **PREVIEW: blocked on <items>**, never as final.

## Step 6: Deliver

- Preview link: publish `index.html` as a private Claude Artifact (load `artifact-design` first; external scripts like the Pixel won't run there, which is fine for preview) so Del can view or share it.
- Files: copy the site folder to `FINAL OUTPUTS\07 Websites\<Name> vN\` (+ a `.zip` of it). Never overwrite a version Del has seen; make vN+1.
- Going live (Netlify Drop, Vercel, GitHub Pages, Hostinger, his domain) is public publishing: ask Del first and let him own the account/domain steps.
- Chat reply: the link + short "what's on the page / what changed" bullets + the one-line scorecard + any `KAILANGAN PA` items (brand notes in docs\brands). No full copy dumps in chat.

## Audit mode (existing page)

Score 1-5 each: message match with the ad, above-the-fold clarity, offer strength, proof, objection handling, CTA friction, mobile UX, speed, tracking, compliance. Give the top 3 leaks with fixes, then rebuild only if Del says go. Strategy-level leaks (weak offer, wrong awareness level) go to `john-bojo` audit mode.
