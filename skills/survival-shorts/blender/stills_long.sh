#!/bin/bash
# stills_long.sh <out folder> [seconds] [width 480]: one test picture of every scene and camera in plan.json, taken where it is used. Run it again to go on.
cd "$(dirname "$0")"; O=$1; LIM=${2:-6900}; W=${3:-480}; T0=$SECONDS; mkdir -p $O
python3 - <<'P' > $O/list.txt
import json
for c,j in sorted(json.load(open('plan.json')).items(),key=lambda q:q[1]['uses'][0]['at']): u=j['uses'][0]; print(c.replace('*','x'),j['script'],j['shot'],u['f0']+int(u['n']*.55)*u['rate'],round(24/j['speed'],4),j['F'],j['cam'] or '-')
P
while read -r c fn sh f fps lf cam; do
  [ $((SECONDS-T0)) -gt $LIM ] && { echo time is up; exit 0; }; [ -s $O/$c.jpg ] && continue; [ "$cam" = - ] && cam=; mkdir -p $O/tmp
  WIDE=1 FPS=$fps LF=$lf CAM2=$cam nice -n 15 timeout 300 ${PY:-python} $fn $sh $f, $O/tmp $W 5 4 >$O/$c.log 2>&1 </dev/null && mv $O/tmp/${sh}_*.jpg $O/$c.jpg || echo FAIL $c
done < $O/list.txt; echo all done
