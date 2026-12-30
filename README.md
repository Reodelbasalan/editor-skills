# Editor skills (Claude Code)

Ito ang mga "skill" (expert brain) ng studio. Kopyahin ang `.claude\skills\` ng repo na ito papunta sa `claude projects editing raw\.claude\skills\` (o sa `%USERPROFILE%\.claude\skills\` para gumana sa lahat ng folder). Pag binuksan mo ang folder sa Claude Code, kusa silang gagana. Pwede mo ring tawagin by name, halimbawa `/viral-editor`.

| Skill | Gamit |
|---|---|
| `viral-editor` | DEFAULT sa bawat edit: pag-edit sa AdStudio (`references\adstudio.md`), Edit Map (salita → visual → text → sticker → SFX), hook, b-roll, effects menu (V5: 23 effects), QC scorecard, thumbnails |
| `script-writer` | Scripts na VO-ready: ads, reels, tutorials, VSL, explainers |
| `ad-captions` | Meta ad text, post captions, titles, hashtags, comment-keyword CTA |
| `web-builder` | Landing pages at websites (static HTML) |
| `john-bojo` | Creative strategy: angles, hooks, offers, audits |
| `karatula-komiks` | 2D Pinoy animation style ni Del (Karatula Komiks) |

**Hook, Body, CTA standard:** `script-writer` at `ad-captions` ay parehong gumagamit ng `john-bojo\references\hook-body-cta.md` (kakaibang hooks, USP + benefits + offer, comment CTA na may kasunod na DM). Kopyahin silang tatlo nang magkakasama.

**Mga paalala:**
- Kapag sinabi ng skill na "memory file" o "brand notes", ang ibig sabihin ay `docs\brands\` sa kit. Kung wala doon ang brand, tanungin si Del.
- Ang "Strategy Card" ni John Bojo (`John Bojo\brands\`) ay wala sa kit. Hingin kay Del kung kailangan.
- Voice: free voices lang (tingnan ang `CLAUDE.md`). Ang Del voice ay kay Del lang.
- Ang V5 effects engine (`reels\src\portfolio\MotionFX2.tsx`, `MatteFX.tsx`) ay nasa main studio ni Del. Gamitin ang effects menu bilang listahan ng options, at piliin per niche kung babagay.
