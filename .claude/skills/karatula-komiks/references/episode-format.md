# Episode sheet format

Folder: `projects\karatula-komiks\ep<NN>-<slug>\` with `script.txt`, `episode.json`, `vo\`, `work\`, `qc.md`, `out\`. Final: `FINAL OUTPUTS\02 Reels & Shorts (9x16)\Karatula Komiks - EP<NN> <Title> v<N>.mp4` + `.jpg` thumbnail.

## script.txt (what Del reads)
```
EP 01 · BIYAHENG IPON · "Utang sa tindahan"   (target 45–60 s)
[S1 STORE] JUAN (wave, grin): Aling Nena! Pautang muna, ha?          CAPTION: UTANG
[S1 STORE] NENA (side-eye, fan): Ilista ko na naman?                    KARATULA: BAWAL ANG UTANG!
[S2 KALYE] DEL VO: Sound familiar? Kinsenas pa lang, ubos na agad.    CAPTION: UBOS
...
[S5 DEL CORNER] DEL (finger up): ... Save mo 'to, share mo sa kaibigan mong laging may lista.  CAPTION: SAVE
```
One line = one beat: `[scene] SPEAKER (pose, expression): line` + caption word + any sign/prop.

## episode.json (what the engine reads)
```json
{
  "ep": 1, "title": "Utang sa tindahan", "route": "BIYAHENG IPON", "routeLine": "SWELDO · SARI-SARI · UBOS",
  "fps": 30, "size": [1080, 1920],
  "voices": {"DEL": "del_v6", "JUAN": "bubble", "NENA": "bubble"},
  "beats": [
    {"id": "b01", "scene": "store", "speaker": "JUAN", "text": "Aling Nena! Pautang muna, ha?",
     "vo": null, "bubble": true, "start": 0.0, "end": 2.6,
     "poses": {"JUAN": "wave", "NENA": "fan_sideeye"}, "caption": "UTANG",
     "props_in": [], "camera": {"move": "push", "from": 1.0, "to": 1.06},
     "sfx": [{"t": 0.0, "name": "pop"}, {"t": 1.2, "name": "click_soft"}]}
  ]
}
```
Times are seconds on the final timeline; when a beat has VO, `start`/`end` come from the VO word timings (Whisper) and never by guess.

## Default structure (45–75 s)
| Beat | Time | Job |
|---|---|---|
| Hook scene | 0–3 s | a line of dialogue + karatula joke that stops the scroll |
| Problema | 3–15 s | the money mistake shown in the story (2–3 beats) |
| Lumala | 15–25 s | consequence (lista grows, sweldo gone) |
| Twist + Del | 25–45 s | Del enters (whoosh_big), aral in 3 simple steps with props |
| Balik sa kwento | 45–55 s | Juan applies it, Nena reacts (payoff joke) |
| CTA | last 3–5 s | "Save mo 'to, share mo sa ___" + follow, route sign end card |
