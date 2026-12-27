#!/bin/bash
# render_long.sh <out folder> [seconds to run] [width] [samples]: fills in the frames plan.json asks for, scene by scene. Run it again to go on.
cd "$(dirname "$0")"; O=$1; LIM=${2:-6900}; W=${3:-1280}; SM=${4:-12}; T0=$SECONDS; mkdir -p $O; exec 9>$O/.lock; flock -n 9 || { echo running already; exit 1; }
find $O -name '*.jpg' -size -8k -delete
while [ $((SECONDS-T0)) -lt $LIM ]; do
  L=$(python3 - $O <<'P'
import json,os,sys
J=json.load(open('plan.json')); O=sys.argv[1]
for c,j in sorted(J.items(),key=lambda q:q[1]['uses'][0]['at']):
    d=f"{O}/{c.replace('*','x')}"; m=[f for f in j['need'] if not os.path.exists(f"{d}/{j['shot']}_{f:04d}.jpg")]
    if m: print(d,j['script'],j['shot'],','.join(map(str,m[:120]))+',',round(24/j['speed'],4),j['F'],j['cam'] or '-'); break
P
); [ -z "$L" ] && { echo all frames done; exit 0; }
  set -- $L; mkdir -p $1; [ $7 = - ] && C= || C=$7
  WIDE=1 FPS=$5 LF=$6 CAM2=$C timeout $((LIM-SECONDS+T0+60)) ${PY:-python} $2 $3 $4 $1 $W $SM 4 > $1.log 2>&1; [ $? -eq 0 ] && X=0 || X=$((X+1)); [ $X -ge 3 ] && { echo stuck on $1; tail -3 $1.log; exit 1; }
done; echo time is up
