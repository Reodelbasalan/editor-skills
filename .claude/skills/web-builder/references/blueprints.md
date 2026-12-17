# Page blueprints

Section order per page type. Each line: section → job → what goes in it. Skip a section only when there is nothing real to put in it (no proof yet = no proof section, never a fake one).

## 1. Offer / sales landing (cold or warm ad traffic)
**Short version (default for low-ticket or message-goal offers, ≈5-7 mobile screens):** hero with the proof asset → more proof/samples → what's included → price → FAQ → CTA. Skip sections that repeat the ad the visitor just watched. Use the full list below only for high-ticket or checkout offers.

1. Header: logo left, one CTA button right. No nav menu (it leaks clicks).
2. Hero: headline (ad hook promise, ≤12 words) → subhead (mechanism / how, 1-2 lines) → primary CTA → micro-trust line (e.g. "Reply within 1 hour · COD available") → hero video (16:9) or product/result visual.
3. Problem: 3 pains in the customer's own words (from the card's VOC). Short, recognizable, no shaming.
4. Why the usual way fails: what they already tried and why it didn't work (sets up the mechanism).
5. Mechanism: the named method in 3 steps (icon + 1 line each). Show, don't claim.
6. What you get (offer stack): each item with its outcome, bonuses named after the bottleneck they remove, total value vs price only if the values are honest.
7. Proof: real results, screenshots, client logos, video testimonials (with permission). Mock = `SAMPLE` label.
8. Who it's for / not for: 3 + 3 bullets. Raises trust and filters bad leads.
9. Price + real urgency/scarcity (only if true) + guarantee (only if Del offers one) + CTA.
10. FAQ: 5-8 real objections (price, time, "di ako techy", payment methods, delivery, results timeline).
11. Final CTA block: restate the outcome + button.
12. Footer: business name, contact, privacy policy, terms, "Not affiliated with Meta" line for ad-related offers.
Sticky mobile CTA bar throughout.

## 2. Lead-gen / booking (clinics, real estate, services)
Hero (outcome + who + location) → CTA (book/message) → 3 benefits → how it works (3 steps: message → consult → service) → services/menu with real prices if allowed by the client's rules → proof → doctor/agent/team credentials (verified only) → FAQ (safety, downtime, payment, location, schedule) → location map + hours → CTA → footer with privacy notice.
Clinic/beauty: Meta-safe wording throughout (no guaranteed results, no before/after unless the client's policy allows and has consent). Real estate: no ROI promises, show license/accreditation only if real.

## 3. VSL page
Headline (promise) → video directly under it, click-to-play with sound, poster shows a hook frame → CTA under the video (can appear after a delay with JS, `data-reveal-after` seconds) → short bullet recap of the video → proof → FAQ → CTA. Keep everything else minimal: the video does the selling.

## 4. Agency / service site (multi-page: Home, Services, Work, About, Contact)
Home: hero (who we help + result) → services grid (3-6 cards, each links to its section/page) → featured work (real samples, labeled by type) → process (4 steps) → pricing or "starts at" (only Del-approved prices) → testimonials (real) → CTA band → footer.
Services: one block per service: who it's for, what's included, turnaround, price/starts-at, sample, CTA.
Work: grid of samples (video posters, click to play), filter chips by type.
About: founder story (short), team/approach, why us (differentiators from the card).
Contact: Messenger, WhatsApp, email, form, business hours.
Intl-client version: English, USD/AUD prices if Del sets them, timezone note, case-study style work cards.

## 5. Product page (ecommerce / COD)
Product hero (photo carousel, name, price, COD/shipping line, CTA) → 3 key benefits (Meta-safe) → how to use → ingredients/specs + registration numbers (real) → bundles (real prices) → reviews (real only) → FAQ (shipping, COD, returns) → CTA.

## 6. Webinar / event sign-up
Headline (what they'll learn) → date/time/timezone + countdown to the REAL date → 3-5 "you'll learn" bullets → host credibility → form (name, email/Messenger, 2 fields max) → what happens after sign-up → FAQ → CTA.

## 7. Link-in-bio
Logo/photo + one-line who-I-help → 3-6 big buttons ordered by priority (main offer first) → latest video embed → socials row. One screen on mobile if possible.

## 8. Thank-you page
Confirmation ("Got it! ...") → exactly what happens next and when → one next step (join group, watch video, message us) → fire the Pixel `Lead`/`CompleteRegistration` event here instead of on click when a form is used.

## Copy checklist (every page)
- Headline passes the 5-second test (what / who / next).
- Every section answers "so what?" for the reader.
- Specific beats vague: numbers, timeframes, named steps (all real).
- Reading level: short sentences, one idea per line, bullets over paragraphs.
- Message match: ad hook = headline = CTA = what the chat/agent says next.
