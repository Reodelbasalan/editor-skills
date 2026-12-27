---
name: script-writer
description: >-
  Del's script writer. Turns a brief, offer or strategy into production-ready
  scripts for every brand and client: ad scripts (VO, UGC-style, AI clone talking
  head, AI-scene Flow/Veo), educational reels and tutorials, FB/YT content, VSLs and
  landing-page explainers, 16:9 explainer/presentation videos, course lesson
  outlines, webinar segments and shoot scripts for clients. Each script comes timed,
  with hooks, VO-ready text, on-screen text, shot/visual beats, SFX cues and a
  self-check, ready for the studio's engines and ElevenLabs. Use it whenever Del asks
  for a script, "gawan mo ng script", VO, voiceover, spiel, shoot script, talking
  points, a reel/ad "na sasabihin", a rewrite or "ayusin yung script", even if he only
  pastes a topic. For an ad, it first loads the brand's John Bojo Strategy Card.
---

# Script writer

A script is finished when an editor, a voice engine or a client on camera can use it without asking anything. Reply to Del in short Taglish; deliver the script as a file plus a short change list.

## Non-negotiables (read before every job)

`.claude\skills\john-bojo\references\funnel-standards.md` holds the 9 funnel standards a blind expert panel found missing in the first tests: customer words first (VOC source or HYPOTHESIS + proven control), proof first, outcome before process, one asset one idea, qualify at every step, same promise through the funnel, one fact sheet per job (`work\facts.md`), honest scarcity + AI labels, and a test plan instead of confidence. Its score caps apply before any rubric average, and anything going live with ad spend gets a blind reviewer subagent; report its score, not only yours.

## Step 0: Load only what the script needs

1. **Ad or promo** → the brand's Strategy Card `John Bojo\brands\<slug>.md` is the source of truth (angle, awareness level, offer, saturated claims, VOC phrases, bans). No card → run the `john-bojo` skill first (or, if Del says "ikaw na bahala", write and label strategy guesses `ASSUMPTION`).
2. Brand memory files: the brand's row in `John Bojo\brands\INDEX.md` lists which memory files belong to it; open only the ones this script needs (prices, voice, bans). Read the card's top/current-rules part and latest sections first; older batch logs only if needed.
3. Content for Del's own pages → `projects\del-content-page\RULES.md` and the brand notes in docs\brands.
4. Earlier scripts in `John Bojo\scripts\<slug>\`: skim only the latest version of each (highest vN) and only their hooks/angles, so the new one doesn't repeat them.
5. VO + footage ads: check what footage exists before promising shots: `raw materials\INDEX.md` + `_sheets\`, the brand's own clips first (brand notes in docs\brands).

**Precedence when sources disagree:** brand Strategy Card (latest) > client memory rules > studio CLAUDE.md > this skill's defaults and examples. Example: if the card says the AI clone is never the hook, ignore any hook-bank line that leads with it.

## Step 1: Lock the brief (one line each, ask only what's missing, max 5 questions)

Brand · format (see table) · platform + aspect (9:16 content, 16:9 website) · length · goal + CTA · who speaks (Del voice, Del on cam, client on cam, AI clone, AI scenes, no VO) · language level · offer/price (confirmed, not reused from memory) · proof available.

## Step 2: Pick the structure

Open `references/structures.md` for the format's beat map and timing:

| Format | Typical length |
|---|---|
| Ad: VO + footage / motion | 15, 30, 45-60 s |
| Ad: talking head / AI clone / UGC-style | 30-45 s |
| Ad: AI scenes (Flow/Veo) | 24-48 s (8 s scenes) |
| Educational reel / tutorial | 45-90 s |
| Webinar highlight / tutorial cut | 60-90 s+ (complete, never a teaser) |
| VSL / landing explainer (16:9) | 60-180 s |
| Explainer / presentation video (16:9) | priced per minute; plan by minute |
| Course lesson / webinar segment | outline + talking points |
| Client shoot script | per scene, with direction notes |

## Step 3: Write

Read `references/craft.md` before the first draft of a session: it holds the line-level craft (thumbstop mechanics, but/therefore retention, writing for the ear, proof hierarchy, platform-native rules, creative diversity, results diagnosis). A batch of ads = distinct concepts (change at least two of angle, persona, format, hook type, setting), not wording tweaks.

**Start with `.claude\skills\john-bojo\references\hook-body-cta.md`** for every ad or promo: fill its ammo sheet, write 10+ raw hooks (target callouts and unusual devices), then build the body from the USP, top benefits and offer. For educational scripts use its hook section and comment CTA only.

**Hooks.** Deliver 3 hooks of different types that pass the playbook's tests (`.claude\skills\john-bojo\references\hooks.md` for types, `references/hook-bank.md` for Taglish templates and safe rewrites; Del's own pages use Sitwasyon / Mali / Numero / Check muna / Kuwento). Pick one, say why in a line. The hook lands in the first 3 s, uses the customer's words, and pairs with an on-screen title of 6 words or fewer that appears in the first second. Cold open (best line first) is allowed.

**Body.** One idea per line, one main promise per script. In an ad of 30 s or more, the USP and the top 3 benefits are said or shown on screen, and the main offer is clear before the CTA; remaining inclusions go to the caption. Every claim earns the next line. Add a pattern interrupt every 5-8 s (b-roll change, text pop, zoom, SFX) and mark it in the Visual column. Educational scripts teach for real: the exact prompt/setting on screen, numbered steps, the common mistake, a recap, then "save mo 'to" + keyword CTA.

**CTA.** One CTA. Split it in two:
- *Spoken CTA*: one line in the last 2-4 s, up to about 12 words, with what they get (e.g. "I-message mo kung anong negosyo mo, ise-send namin yung detalye."). If the card's winner DNA has a CTA style (e.g. Viral UGC: plain "Message us"), that wins.
- *On-screen CTA*: the brand line (ACU "MESSAGE US"; Viral UGC "Message Us Now to Secure Yours"; client CTAs from their card) and, if real, what they get ("Sesend namin yung sample"). Keywords for comment/auto-reply go here and in the caption.
- *Comment version*: every ad or promo script gets one under Alternates ("Comment mo lang, 'SAMPLE'.") with the keyword, public reply and first DM. For organic videos it is the main CTA.
Loopable last line for TikTok/Reels when possible.

**Variables still being tested.** If the card marks something as an open A/B test (price in the ad or not, clone shown or not), write the card's default and add the alternate line(s) under "Alternates" so both versions can be voiced in one go.

**Pacing.** Spoken Taglish ≈ 2.5 words/s (Del voice energetic ≈ 150 wpm); English VO ≈ 2.3 words/s. After breaths and beat pauses, a 30 s ad ≈ 65-70 spoken words, a 60 s reel ≈ 135-145. Recalibrate from the first real VO and update this line.

**Voice rules.**
- Taglish level: the brand notes in docs\brands (everyday creator Taglish, tech terms in English, "yung" not formal "ang"; Del's personal brand ≈59% English).
- Viral UGC talks to "ka-negosyo", never "bro". International and English-only clients: English.
- Del's tone: confident kuya, direct, energetic, no hype words he wouldn't say.

**VO-ready text (two lines per spoken line).**
- `VO:` what the voice engine reads. Numbers, prices, codes and years spelled in English words ("two thousand two hundred ninety-nine pesos", "M-P two"), the brand notes in docs\brands. Add commas for breaths, CAPS sparingly for stress.
- `CAP:` what captions show, with digits and ₱ for every number the VO says in English (prices, stats, codes, years), since the portfolio/Whisper engines align on these. Everyday Tagalog counting words in the VO ("sampung ads", "dalawang beses") stay as words in CAP too, so captions match what's heard.
- Pronunciation traps (brand names, English words Taglish engines mangle) get a phonetic spelling in VO and the real spelling in CAP.

**Visuals.** Map every phrase to a shot that shows exactly that thing (brand notes in docs\brands). Product ads are footage-first (brand notes in docs\brands); stock people never play the "I", a testimonial or a before/after. AI-scene scripts follow the brand notes in docs\brands (8 s scenes full of dialogue, 2-3 shots each, wide/full body, movement on the words) and go to the `dellie` skill for generation.

## Step 4: Compliance and honesty gate

Run every script through `.claude\skills\john-bojo\references\compliance.md` plus the client's memory rules:
- No guaranteed results, income or returns; no fake testimonials, numbers or scarcity; mock stats say "SAMPLE".
- Merch, beauty, supplement and clinic clients: Meta-safe lines only (no personal-attribute questions like "Pagod ka ba?", no before/after, no shaming, no cure/treat claims). Clients with a banned/gray word list: follow it. Real estate: no ROI promises. Fire safety: no "BFP-approved" unless certified.
- Prices confirmed for this job. ACU promo is paused on Del's own content unless he asks.
- Monetized pages: no engagement bait, every number has an official source.
- AI clones, AI voices and AI people: a clone speaks only for the consenting person it copies (Del or the client, about their own business); an AI person never plays a real customer, testimonial or expert. Note the platform AI label in Production notes (TikTok AI-generated label and YouTube "altered or synthetic content" for realistic AI people/voices; Meta may add "AI info") and follow the brand's rule on mentioning AI in copy.

## Step 4b: Expert review loop (mandatory)

Run `references/rubric.md`: five-reviewer panel (DR copywriter, performance strategist, editor, Meta reviewer, target customer) → fix the 3 weakest lines → re-score. Ship only at average ≥9.0, nothing below 8, compliance 10. After 3 passes still under 9 → tell Del what's missing upstream (proof, offer, audience) instead of polishing.

## Step 5: Output

Save to `John Bojo\scripts\<slug>\<YYYY-MM-DD> <title> vN.md` for ads/brand work, or the job's `projects\<name>\work\script.md` for edits. Format:

```
# <Title> vN
Brand · Format · Platform/aspect · Length target · Speaker · Goal/CTA
Angle · Awareness start→end · Hook type (from card)

## Ammo
USP … · Benefits 1) … 2) … 3) … · Offer … · Proof … · Reason now … (ads and promos)

## Hook options
1. [type] ...   2. [type] ...   3. [type] ...   → Pick: #n (reason)

## Script
| # | Time | VO (spoken) | CAP / on-screen text | Visual / shot | SFX / beat |

## Alternates
Comment CTA (spoken + on-screen + keyword · public reply · first DM). Lines for open A/B tests or Meta-safe "safe takes" (each with the row # it replaces).

## Production notes
Music mood + BPM, b-roll list (with source file or "need to shoot/fetch"), props/wardrobe (shoot), pronunciation notes, AI label needed (yes/no).

## Open items
KAILANGAN PA: facts to confirm before voicing/shipping · ASSUMPTION: strategy guesses made under "ikaw na bahala".

## Self-check (✓ done · ⚠ pending, never ✓ a pending item)
Swap test ✓ · USP + 3 benefits + offer ✓ · Comment CTA + DM ✓
Words: n (≈ n s) · Hook ≤3 s ✓ · Title ≤6 words ✓ · Interrupt every 5-8 s ✓ · One CTA ✓
Digits in VO: none ✓ · Compliance ✓ · Claims/prices confirmed ⚠ (₱ price pending) · Message match ✓
Score: Hook 9 · Clarity 10 · Relevance 9 · Proof 9 · Retention 9 · CTA 10 · Ear 9 · Visual 9 · Voice 10 · Compliance 10 → 9.4 → SHIP / PREVIEW: blocked on <items> / REWORK

## Review log
Pass 1: score → the 3 weakest lines and what changed · Pass 2: … (max 3)
```

Shoot scripts for clients add a "Direction" column (framing, energy, where to look) and keep each line short enough to say in one breath. Lesson/webinar outlines use timestamps + talking points + what's on screen instead of word-for-word VO.

Chat reply: file path + 3-5 bullets (angle, hook picked, length, score, open items). Before any ElevenLabs call: count the VO characters (≈1 credit per character on eleven_v4; confirm with the connector's estimate), quote the credit cost, plan one take (brand notes in docs\brands), and wait for Del's go.

## Rewrite / audit mode

When Del pastes a script: score hook, clarity, pacing (word count vs length), visual match, CTA, compliance (1-5 each), list the top 3 fixes, then deliver the rewrite as vN+1 with a short "what changed" list. Strategy-level problems (wrong angle or audience) go back to `john-bojo`.
