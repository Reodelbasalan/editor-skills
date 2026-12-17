# Materials: raw, motion or online (decide per VO line)

Del, 2026-12-07: "you can use motion if needed and focus ka sa raw ni client if marami sya align na raw materials and kaya mo den humanap ng reliable source of materials online if needed."

## Decision per VO line (in the Edit Map)
1. **Client raw that matches the line** → always first. If the client sent a lot of aligned raw, build the whole ad from it; motion and stock only as accents.
2. **Motion graphics** (code-drawn, no footage needed) when the line is abstract or there is no literal shot: numbers, steps, process, comparisons, UI/dashboard, chat/notification, checklist, map, offer card. In the portfolio engine: supers, cards (`steps`, `grid`, `map`, `chat`, `offer`), stickers (`ui`, `counter`, `notif`, `bubble`). Motion graphics can't stand in for a real product, shop or result.
3. **Reliable free online sources** when the client has no shot and motion won't do (viewer-side people, places, generic actions):
   | Need | Tool | License note |
   |---|---|---|
   | stock video | `tools\pexels_fetch.py` (Pexels), `tools\mixkit_fetch.py` (Mixkit) | free commercial use; never as the client's staff, product, testimonial or "I" |
   | stock photos | `tools\pexels_photos.py` | same |
   | real named places / landmarks / public offices | `tools\commons_photos.py` (Wikimedia Commons, CC0/PD/CC BY/BY-SA) | credit in caption + "Photos: Wikimedia Commons" on screen |
   | music / SFX | `assets\music\mixkit`, kit + viral10k packs | never famous songs or game/cartoon rips |
   Never news photos, broadcast frames, other brands' ads, or anything from a site with no clear license.
4. **Free AI generation** (`tools\free_gen.py`, product edit with the client's own product photo) for people-free filler or the client's product in a new scene. Not for consistent people, results or proof.

## Rules
- Mix sources so the ad doesn't read as stock: client raw for every claim, online clips only for the viewer's side.
- Log what came from where in `projects\<job>\work\sources.md` (file, source, license/credit) so captions can carry credits.
- No clip reused across ads in one batch.
