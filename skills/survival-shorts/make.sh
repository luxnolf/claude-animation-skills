#!/usr/bin/env bash
# make.sh <episode> [stills t1,t2,... | video]    builds an episode in $OUT/<episode>
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; KIT="$(cd "$H/../../kit" && pwd)"; EP="$1"; MODE="${2:-video}"
OUT="${OUT:-$HOME/reels/survival}/$EP"; E="$H/episodes/$EP"; PY="$KIT/.venv/bin/python"
mkdir -p "$OUT"; cp -R "$H/engine/." "$OUT/"; cp "$E/shots.js" "$OUT/src/"; ln -sfn "$KIT/node_modules" "$OUT/node_modules"
python3 "$H/engine/captions.py" "$E/audio/vo.words.json" > "$OUT/src/captions.js"
cd "$OUT"
if [ "$MODE" = stills ]; then rm -rf stills; node render.mjs stills "$3" stills; exit; fi
D=$(grep -oE 'DURATION = [0-9.]+' src/captions.js | grep -oE '[0-9.]+$'); W=${WORKERS:-4}
[ -n "${ONLY:-}" ] || rm -f part_*.mp4   # ONLY="0 3" redraws just those parts of an earlier render
rm -f parts.txt; pids=()
for i in $(seq 0 $((W-1))); do
  read -r a b < <(python3 -c "import sys;n=int(float('$D')*30);w=$W;i=$i;print(n*i//w/30, n*(i+1)//w/30)")
  echo "file part_$i.mp4" >> parts.txt
  if [ -n "${ONLY:-}" ] && [[ " $ONLY " != *" $i "* ]]; then continue; fi
  node render.mjs video "part_$i.mp4" 30 "$a" "$b" > "part_$i.log" 2>&1 & pids+=($!)
done
for p in "${pids[@]}"; do wait "$p"; done
ffmpeg -y -v error -f concat -safe 0 -i parts.txt -c copy silent.mp4
"$PY" "$H/engine/sound.py" "$E" "$D" "$OUT/mix.wav"
ffmpeg -y -v error -i silent.mp4 -i mix.wav -vf scale=1080:1920:flags=lanczos -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart "$EP.mp4"
# the queue copy: Drive uploads must stay under 7 MB
BR=$(python3 -c "print(int(6.3*8*1024/float('$D'))-112)")
ffmpeg -y -v error -i "$EP.mp4" -vf scale=720:1280 -c:v libx264 -preset slow -b:v ${BR}k -pass 1 -an -f null /dev/null
ffmpeg -y -v error -i "$EP.mp4" -vf scale=720:1280 -c:v libx264 -preset slow -b:v ${BR}k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart "${PREFIX:-small-}$EP.mp4"
ls -la "$OUT"/*.mp4
