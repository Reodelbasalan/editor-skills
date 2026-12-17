# render_chunks.sh <id> "<out.mp4>" [project]: render a PORT-<id> from reels/out/fast_bundle in chunks; on a "No frame found" failure it
# renders up to the bad frame and restarts a fresh chunk AT it (frames that fail mid-sequence render fine fresh; RAM pressure).
# 4K: SCALE=2 bash render_chunks.sh ... renders 2160x3840 (Remotion --scale; sources must be >=1080p, upscale with tools/enhance.py first).
# Make the bundle first (slim public dir incl. portfolio/brand), then master with encode.sh. Proven on sell1x 2026-12-07.
cd "$(dirname "$0")/../../../.." || exit 1  # studio root (skill lives in <studio>/.claude/skills/viral-editor/scripts)
export PYTHONIOENCODING=utf-8 PORT_PROJ="$(pwd)/${3:-projects/viral-mkt-package}"
id=$1; OUTF="$2"; SC=""; [ -n "$SCALE" ] && SC="--scale=$SCALE"; mkdir -p "$(dirname "$OUTF")"
F=$(python -c "import json;print(json.load(open('reels/src/portfolio/plans.json',encoding='utf-8'))['$id']['frames'])")
rm -f reels/out/${id}_c*.mp4 reels/out/${id}_list.txt
a=0; fails=0
while [ $a -lt $F ]; do
  b=$((a+299)); [ $b -ge $F ] && b=$((F-1)); c=reels/out/${id}_c$(printf %04d $a).mp4
  if (cd reels && npx remotion render out/fast_bundle PORT-$id "out/$(basename $c)" --muted --frames=$a-$b $SC --concurrency=2 --timeout=240000 > out/${id}_render.log 2>&1); then
    echo "file '$(basename $c)'" >> reels/out/${id}_list.txt; a=$((b+1)); continue
  fi
  rm -f $c; fails=$((fails+1)); [ $fails -gt 40 ] && { echo "render failed"; exit 1; }
  n=$(grep -a -oE "rendering frame [0-9]+" reels/out/${id}_render.log | head -1 | grep -oE "[0-9]+")
  echo "chunk $a failed at frame ${n:-?}"
  if [ -n "$n" ] && [ "$n" -gt "$a" ]; then  # render up to the bad frame, then restart a fresh chunk AT it
    (cd reels && npx remotion render out/fast_bundle PORT-$id "out/$(basename $c)" --muted --frames=$a-$((n-1)) $SC --concurrency=2 --timeout=240000 > out/${id}_render.log 2>&1) \
      && { echo "file '$(basename $c)'" >> reels/out/${id}_list.txt; a=$n; } || rm -f $c
  fi
done
(cd reels/out && ffmpeg -v error -y -f concat -safe 0 -i ${id}_list.txt -c copy PORT-$id.mp4) || exit 1
SKIP_RENDER=1 bash projects/acu-portfolio/build/encode.sh $id "$OUTF" 2>&1 | tail -1
echo ALL_DONE
