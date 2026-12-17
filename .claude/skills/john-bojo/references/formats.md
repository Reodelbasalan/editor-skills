# Ad formats (HOW the ad looks)

Format = the production style. Ad type (`ad-types.md`) = the message flow. Pick the ad type from the awareness level first, then the format that can carry it with the footage we really have.

## Video formats
| # | Format | What it is | Level |
|---|---|---|---|
| **A. UGC / creator-style (usual Meta winners)** ||||
| 1 | UGC talking head | Real person telling it to camera | Unaware, product |
| 2 | Selfie testimonial | Phone-shot, natural | Product |
| 3 | Storytime / confession | Personal, emotional story | Unaware |
| 4 | Get ready with me (GRWM) | Talks about the concern while getting ready | Unaware |
| 5 | First visit vlog / unboxing | First-time experience | Solution, product |
| 6 | Day-in-the-life | A day of the persona | Unaware |
| 7 | Reaction / duet / stitch | Reacts to content or a question | Unaware, problem |
| 8 | Comment reply / AMA | Answers a real comment | Problem, product |
| **B. Expert-led** ||||
| 9 | Expert explainer | Expert explains | Problem, solution |
| 10 | Ask the expert / Q&A | Answers real questions | Problem, product |
| 11 | Myth vs fact | Wrong belief vs truth | Unaware, problem |
| 12 | Expert reacts | Reacts to a viral claim or product | Problem |
| 13 | Whiteboard / drawing | Draws the cause or process | Problem |
| 14 | Mistakes to avoid | Expert warning | Problem, solution |
| **C. Story + emotion** ||||
| 15 | POV skit | Relatable scene | Unaware |
| 16 | Mini-drama with twist | Short story with a turning point | Unaware |
| 17 | Relatable humor skit | Comedy on a shared experience | Unaware |
| 18 | Street interview / social experiment | Asks people outside | Unaware |
| 19 | Before-life montage | The problem's daily effect | Unaware |
| **D. Proof + trust** ||||
| 20 | Testimonial / client interview | Longer client story | Product |
| 21 | Journey week by week | The process over time | Product |
| 22 | UGC compilation | Many voices, quick cuts | Product |
| 23 | Review / DM screenshots | Real comments | Product |
| 24 | Case study | Expert + client, explains the process | Product |
| 25 | Behind-the-scenes | Team, equipment, sterilization | Product |
| 26 | Credentials / awards / media | Authority proof | Product |
| 27 | Milestone / customer count | "1,000+ clients" (if true) | Product |
| **E. Mechanism + process** ||||
| 28 | Voiceover + b-roll | Footage with explanation | Solution |
| 29 | Process walkthrough / tour | Consult to aftercare | Solution, product |
| 30 | Motion graphic / animated explainer | Animated cause or process | Problem |
| 31 | Technology showcase | The machine/tool and why | Solution |
| 32 | Comparison / us vs generic | Usual way vs ours | Solution |
| 33 | Listicle video | "3 tanong bago ka pumili..." | Solution |
| 34 | Red flags video | Warning, no competitor names | Solution |
| **F. Offer + conversion** ||||
| 35 | Offer video / countdown | Direct offer, real deadline | Most |
| 36 | Objection-handling video | "Masakit ba? Mahal ba?" | Product, most |
| 37 | Price transparency / FAQ | "Magkano...?" | Most |
| 38 | Bundle / package reveal | Whole program + bonuses | Most |
| 39 | Founder / owner message | Personal message from the owner | Product, most |
| 40 | Reminder / last call | For people who messaged then vanished | Most |
| **G. Reach + trend** ||||
| 41 | Trend / audio-based | Trending sound + relatable text | Unaware (reach) |
| 42 | Pattern-interrupt visual | Odd visual tied to the topic | Unaware |
| 43 | Satisfying / process video | Pleasing process to watch | Unaware, solution |

## Static / image formats
| # | Format | Fits |
|---|---|---|
| 44 | Single image + headline | Any level |
| 45 | Carousel (listicle or steps) | Solution |
| 46 | Testimonial quote card | Product |
| 47 | Review / chat screenshot | Product |
| 48 | Comparison image | Solution |
| 49 | Infographic | Problem |
| 50 | Expert portrait + credentials | Solution, product |
| 51 | Offer card (bonus stack) | Most |
| 52 | FAQ / objection card | Product, most |
| 53 | Relatable text / meme style | Unaware |
| 54 | UGC-style photo | Unaware, product |
| 55 | Notes-app / native-looking post | Unaware (looks organic) |

## Interactive + lead capture
| # | Format | Level |
|---|---|---|
| 56 | Quiz / assessment | Problem, solution |
| 57 | Lead magnet / free guide | Problem |
| 58 | Live Q&A / webinar promo | Problem, solution |
| 59 | Click-to-Messenger / lead form creative | Any, depends on CTA |

## Top picks (clinic lesson; works for most service brands)
1. 🥇 UGC talking head / selfie testimonial: doesn't look like an ad, cheap, hooks easy to iterate.
2. 🥈 Expert explainer / Q&A: authority + education, fits problem and solution-aware.
3. 🥉 POV skit: strongest for unaware.
4. Journey / testimonial: proof for product-aware.
5. Offer card / objection video: retargeting.

## How we produce each format (Del's engines; see CLAUDE.md)
| Format family | Our way to make it |
|---|---|
| UGC talking head, founder message | Real footage of Del/client, or the client's own AI clone (Viral UGC); never a stock person as the "I" |
| Expert explainer, Q&A | Real expert footage; Del voice VO + b-roll (portfolio engine) when no expert is on camera |
| POV, skit, day-in-the-life | Flow/Veo AI scenes (FlowAd) or real footage; follow `ai-scene-prompt-rules` memory |
| VO + b-roll, process, comparison | Portfolio engine (`acu-portfolio\build`) or Viral UGC engine |
| Motion graphic explainer, 16:9 | EXP engine (`vugc-explainer-offer\build`) |
| Static / carousel | HCSI 1:1 pipeline or Canva |
