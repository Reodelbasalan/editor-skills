---
name: ad-captions
description: >-
  Del's ad copy and caption writer for every brand and client. Writes Meta ad text
  (primary text, headline, description, CTA button, up to 5 variations each for
  testing), organic FB/IG post captions, TikTok captions, YouTube and Shorts
  titles/descriptions, hashtags, pinned comments, comment-keyword CTAs and the first
  Messenger reply, all Meta-safe and matched to the video's hook. Use it whenever
  Del asks for a caption, ad copy, primary text, headline, "copy para sa ad", post
  caption, title, hashtags, "ilagay mo sa caption", or when a video is delivered
  (every delivery needs 2-3 caption/title ideas).
---

# Ad captions

Caption job: stop the scroll in line 1, sell with the USP, benefits and offer, push one action. Reply to Del in short Taglish; deliver copy as a file plus a short change list.

## Non-negotiables (read before every job)

`.claude\skills\john-bojo\references\funnel-standards.md` holds the 9 funnel standards a blind expert panel found missing in the first tests: customer words first (VOC source or HYPOTHESIS + proven control), proof first, outcome before process, one asset one idea, qualify at every step, same promise through the funnel, one fact sheet per job (`work\facts.md`), honest scarcity + AI labels, and a test plan instead of confidence. Its score caps apply before any rubric average, and anything going live with ad spend gets a blind reviewer subagent; report its score, not only yours.

## Step 0: Load only what the copy needs

1. The video/ad itself: its hook, offer and CTA (from the script, the build config or the transcript). Every variation carries the same promise as the video's hook (message match), but each says it with a different framework, angle or length; only one variation needs to echo the hook's wording.
2. Brand **Strategy Card** `John Bojo\brands\<slug>.md` (angle, awareness level, VOC phrases, saturated claims, bans) and the brand memory file (prices, client copy rules such as "no page name in copy" or "no brand/location in copy").
3. Del's own monetized pages → `projects\del-content-page\RULES.md`.

Precedence when sources disagree: brand Strategy Card (latest) > client memory rules > studio CLAUDE.md > this skill's defaults and examples.

Missing facts (price, proof, slots, deadline): ask once in one batch of ≤5 questions; if Del says "ikaw na bahala", write the copy with `[KAILANGAN PA: …]` in place of the fact (never an invented value) and list them under OPEN ITEMS.

## Step 1: Pick the job

| Job | Output |
|---|---|
| A. Meta ad copy (paid) | 3-5 primary texts, 3-5 headlines, 2 descriptions, CTA button |
| B. Organic FB/IG caption | 2-3 options + hashtags + optional pinned comment |
| C. TikTok caption | 2-3 options with search keywords + hashtags |
| D. YouTube long-form | 3 titles, description (first 2 lines matter), chapters, tags |
| E. YouTube Shorts / Reels title | 3 titles ≤40 chars |
| F. Delivery set (with every video) | 2-3 caption/title ideas, one line each + full text of the pick |
| G. Messenger first reply / keyword auto-reply | the opener that continues the ad's promise |

Plain "caption" with no mention of an ad = job B (organic), with a comment CTA. "Ad", "boost" or "primary text" = job A. Don't deliver both sets unless asked; the one-ad-plus-caption request gets the script and job B.

## Step 2: Write

**Start with `.claude\skills\john-bojo\references\hook-body-cta.md`** (Del's hook, body and CTA standard). Fill its ammo sheet, write 10+ raw hooks (target callouts and unusual devices), keep the best 3, then build the body so the USP, the benefits and the offer are all there. Every set includes a comment CTA version with its public reply and first DM.

Open `references/formulas.md` for frameworks (PAS, AIDA, story, objection, offer-first, proof-led, callout), headline formulas with the 4U check, trust lines, CTA bank, variation design, organic/TikTok/YouTube templates and the Messenger opener. Hook lines: `.claude\skills\script-writer\references\hook-bank.md` (includes unsafe → safe rewrites).

**Meta ad text specs**
- Primary text (Meta Ads Guide, checked 2026-11-13): FB feed 50-150 characters recommended, IG feed 125, **IG Reels only 44**. So line 1 must land the hook in ≤44 characters and work alone: the customer's words, the same promise as the video's first 3 s. Longer text is fine below it for feed placements.
- Write variations in different lengths and angles for Meta's multiple-text options (commonly up to 5 each; confirm in Ads Manager): Short (1-2 lines, hook + CTA), Medium (hook, 3 bullets, offer, CTA), Long story (situation → problem → mechanism → proof → offer → CTA) for warm/retargeting.
- Headline: aim ≤27 characters (Meta's recommendation), hard cap 40; benefit or offer, not the brand name alone. Description: Meta no longer lists a spec and many placements hide it; keep ≤27 characters as a trust line ("COD available", "Reply within 1 hour").
- CTA button follows the goal: Send Message (Messenger), Learn More (landing page), Book Now, Shop Now, Sign Up, Get Quote, WhatsApp.

**Current platform specs (verified 2026-11-13; re-check if older than ~6 months)**
- Instagram: max **5 hashtags** per post/Reel (since Dec 2025).
- TikTok: caption up to 2,200 characters (API); captions, sounds and hashtags feed recommendations; no official hashtag count (use 3-5).
- YouTube: title max 100 characters; front-load the keyword in the first ~40-60 because mobile truncates.
- Reels ads safe zone: keep text/logos out of the top 14%, bottom 35% and 6% each side.
- Special Ad Categories: Housing, Employment, Financial Products & Services (replaced "Credit" Jan 2025), Social Issues/Elections/Politics.

**Organic captions**
- Line 1 = hook (no "Hi guys", no hashtags first). Lines 2-5 = value or story, short lines, white space. Last line = one CTA.
- FB/IG: 3-5 hashtags (IG hard limit 5), niche + location (#NegosyoTips #CaloocanBusiness), never trending tags that don't fit. IG first 125 characters are the preview.
- TikTok: caption includes the words people search ("AI video ad tutorial", "paano gumawa ng ...") because TikTok search reads captions; 3-5 hashtags.
- YouTube: title ≤60 characters with the main keyword early; description's first 2 lines restate the promise + CTA link; chapters for anything over 3 minutes.
- Comment-keyword CTA ("Comment SHOES") is the default for organic. It promises something that is really sent, so confirm the auto-reply or who replies; unconfirmed = ⚠ in OPEN ITEMS. Monetized pages: no engagement bait ("like if", "share if", "tag 3 friends").

**Voice**
- Taglish level per the brand notes in docs\brands; Del's personal brand ≈59% English. Viral UGC copy calls the reader "ka-negosyo". English for intl and English-only clinic clients.
- Emojis: optional, at most one per line, used as bullets or markers (✅ 📩 📍), never in the hook's key words.
- Specific beats vague: real numbers, timeframes, named steps. Digits and ₱ are fine in captions (only VO needs spelled-out numbers).

## Step 3: Compliance and honesty gate

Check every line against `.claude\skills\john-bojo\references\compliance.md` and the client's memory rules:
- Meta personal-attributes rule ("Ads must not contain content that asserts or implies personal attributes"): never assert or imply the reader's traits, health, finances or problems ("Pagod ka ba?", "Mataba ka ba?", "Baon ka sa utang?"). Meta's own examples: ✗ "Do you have diabetes?" → ✓ "New diabetes treatment available"; ✗ "Ready to upgrade your skin to look younger?" → ✓ "Our new lotion and creams fight wrinkles like never before!"; ✗ "Are you bankrupt?". Talk about the product, the situation or the offer, not "you are X".
- No guaranteed results, income or returns; no before/after claims for merch, beauty and supplements; no cure/treat claims; no shaming (e.g. whitening).
- No fake proof or scarcity: real slots, deadlines and numbers only; mock stats say "SAMPLE".
- Regulated words: "FDA-approved", "BFP-approved", "doctor-recommended" only with proof; show the FDA registration number where the client allows. Clients with a banned/gray word list: follow it.
- Special ad categories: real estate = Housing, loans/insurance/investing = Financial Products & Services, hiring = Employment. Flag it to Del so targeting is set right; no ROI promises in property copy.
- Prices confirmed for this job (ACU's may rise). ACU promo is paused on Del's own content unless he asks.

## Step 3b: Expert review loop (mandatory)

Run `references/rubric.md`: five-reviewer panel (DR copywriter, media buyer, Meta reviewer, native Taglish creator, target customer) → rewrite the 3 weakest lines → re-score. Ship only at average ≥9.0, nothing below 8, compliance 10. Still under 9 after 3 passes → tell Del what's missing (proof, offer, clear audience) instead of polishing.

## Step 4: Output

Save next to the deliverable: `FINAL OUTPUTS\<folder>\<Title> vN captions.txt` (while drafting: `projects\<name>\work\<Title> vN captions.txt`). Plain text, ready to paste, no markdown inside the copy itself. Message-CTA ads always include the Messenger opener. Format:

```
<Title> vN — <Brand> · <Goal> · <Platform>
Video hook: "<first line of the video>"

AMMO: USP … · Benefits 1) … 2) … 3) … · Offer … · Proof … · Reason now …
HOOKS: 1) [callout] …  2) [unusual: device] …  3) [proof/offer/belief] …  → Pick #n (reason)

PRIMARY TEXT 1 (Short)
...
PRIMARY TEXT 2 (Medium)
...
PRIMARY TEXT 3 (Long)
...
HEADLINES: 1) ... (n chars)  2) ...  3) ...
DESCRIPTIONS: 1) ...  2) ...
CTA BUTTON: Send Message

ORGANIC CAPTION (FB/IG)
...
#tag #tag #tag

PINNED COMMENT (organic, optional): ...
COMMENT CTA: line + keyword · PUBLIC REPLY: ... · FIRST DM: ...
MESSENGER OPENER (Message-CTA ads): ...
TIKTOK / SHORTS TITLE: ...

OPEN ITEMS: KAILANGAN PA … · ASSUMPTION …
CHECK (✓ done · ⚠ pending, never ✓ a pending item): swap test ✓ · USP + 3 benefits + offer ✓ · comment CTA + DM ✓ · line-1 ≤44 ✓ · headline ≤27/40 ✓ · compliance ✓ · prices confirmed ⚠ · one CTA ✓
SCORE: Line1 9 · Match 10 · Clarity 9 · Proof 9 · CTA 10 · Distinct 9 · Platform 10 · Voice 9 · Scan 10 · Compliance 10 → 9.5 → SHIP / PREVIEW: blocked on <items> / REWORK
REVIEW LOG: Pass 1 score → weakest 3 lines and what changed · Pass 2 …
```

Count characters with Python, not by eye, for line 1, headlines and descriptions: `PYTHONIOENCODING=utf-8 python -c "import sys;[print(len(l),l) for l in open(sys.argv[1],encoding='utf-8')]" <file>` (the env var stops ₱ and emojis from crashing the print).

Chat reply: the file path + the pick for each slot in one line each + open items (`KAILANGAN PA`). Posting or publishing anything is Del's call; never post on his behalf without his go.

## Audit mode

When Del pastes existing copy or results: score hook, message match, clarity, offer, CTA, compliance (1-5 each), say which variation to keep, kill or test next, then deliver rewrites as vN+1. Strategy problems go to `john-bojo`.
