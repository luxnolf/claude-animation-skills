#!/bin/bash
# Makes a smaller upload copy of a long video and cuts it into parts for places with a file size limit.
# deliver_long.sh <master.mp4> <mix.wav> <output folder> <name> [video kbit/s, default 3000]
# The mix is used as it is: give it the finished lmix2.wav from finish_wide.py.
# Writes <name>.mp4, <name>.mp4.partNN (6,500,000 bytes each) and <name>.parts.json (size, sha256 and part list), then joins the parts again to prove they match.
set -e; M=$1; W=$2; O=$3; N=$4; K=${5:-3000}; mkdir -p "$O"; cd "$O"
V="-c:v libx264 -preset slow -b:v ${K}k -maxrate $((K*4))k -bufsize $((K*8))k -pix_fmt yuv420p"
ffmpeg -y -v error -i "$M" $V -pass 1 -passlogfile x264 -an -f null /dev/null
ffmpeg -y -v error -i "$M" -i "$W" -map 0:v -map 1:a $V -pass 2 -passlogfile x264 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart "$N.mp4"
split -b 6500000 -d -a 2 --numeric-suffixes=1 "$N.mp4" "$N.mp4.part"
python3 - "$N" <<'P'
import sys,glob,hashlib,json,os
n=sys.argv[1]+'.mp4'; h=lambda b:hashlib.sha256(b).hexdigest(); d=open(n,'rb').read(); ps=sorted(glob.glob(n+'.part*')); q=[open(p,'rb').read() for p in ps]
assert b''.join(q)==d
json.dump({'file':n,'size':len(d),'sha256':h(d),'parts':[{'name':p,'size':len(b),'sha256':h(b)} for p,b in zip(ps,q)]},open(sys.argv[1]+'.parts.json','w'),indent=1); print(n,len(d),'bytes',len(ps),'parts')
P
