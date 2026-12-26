#!/usr/bin/env bash
# check.sh <file.mp4>   format, loudness, black and frozen stretches, and a contact sheet every 1.2 s
set -euo pipefail
f="$1"
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact=p=0 "$f"
ffmpeg -hide_banner -nostats -i "$f" -vf "blackdetect=d=0.2:pix_th=0.05,freezedetect=n=-60dB:d=0.5" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_|^ +(I|Peak):" || true
ffmpeg -v error -y -i "$f" -vf "fps=1/1.2,scale=180:-1,tile=11x4:padding=3" -frames:v 1 "${f%.mp4}-sheet.jpg"
