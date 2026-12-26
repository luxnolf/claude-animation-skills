#!/usr/bin/env bash
# voice.sh <episode>   script.json -> audio/vo.wav, audio/lines.json, audio/vo.words.json, and prints when each line starts
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; KIT="$(cd "$H/../../kit" && pwd)"; PY="$KIT/.venv/bin/python"; cd "$H/episodes/$1"
mkdir -p audio
"$PY" "$H/../stick-figure/engine/tools/tts_kokoro.py" "${VOICE:-bm_george}" "${SPEED:-1.14}" >/dev/null
cp audio/vo_kokoro.wav audio/vo.wav
"$PY" "$KIT/words.py" audio/vo.wav script.json >/dev/null
python3 -c "import json;[print(f\"{l['start']:6.2f}  {l['text']}\") for l in json.load(open('audio/lines.json'))]"
