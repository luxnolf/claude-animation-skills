"""Shot list of a long widescreen video: shots.txt + the voice's line times -> shots.json.  python shotlist.py <episode>
shots.txt has one line per script line (skip the empty ones): scene codes in order, '=2' makes a cut twice as long. Code: <letter of the Short>.<shot>, N.<name> for a new scene, * for a second camera."""
import json,sys,os
E=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/episodes/'+sys.argv[1]+'/'
L=[l for l in json.load(open(E+'audio/lines.json')) if l['text'].strip()]; X=[x.split('#')[0].split() for x in open(E+'shots.txt') if x.split('#')[0].strip()]
assert len(L)==len(X),(len(L),'lines',len(X),'rows'); END=L[-1]['start']+L[-1]['dur']+1.2; out=[]; used={}
for i,(l,x) in enumerate(zip(L,X)):
    a=0 if i==0 else l['start']-.08; b=L[i+1]['start']-.08 if i+1<len(L) else END; w=[float(q.split('=')[1]) if '=' in q else 1 for q in x]; t=a
    for q,k in zip(x,w): d=(b-a)*k/sum(w); c=q.split('=')[0]; out.append(dict(shot=c,start=round(t,3),dur=round(d,3),line=i)); used.setdefault(c,[]).append(round(d,2)); t+=d
json.dump(out,open(E+'shots.json','w'),indent=0); d=[o['dur'] for o in out]
print(len(out),'cuts',round(END,1),'s, longest',max(d),'shortest',min(d)); print('new:',sorted(c for c in used if c[0]=='N')); print('over 4.2 s:',[(o['shot'],o['dur'],o['line']) for o in out if o['dur']>4.2]); print('three times or more:',{c:v for c,v in used.items() if len(v)>2})
