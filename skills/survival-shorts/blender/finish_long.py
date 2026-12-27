"""Assembles the widescreen long video from plan.json: picture, captions, chapter titles, voice, music, effects.
WORK=... finish_long.py <font folder> <frames folder> <plan.json> [--draft]    frames: <folder>/<code>/<shot>_<frame>.jpg, 24 a second; --draft fills gaps with the nearest frame"""
import json,subprocess as sp,sys,re,os,glob
import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def lines(ws,mx=36):   # each sentence cut into even lines, at commas where possible, never a lone word
    out=[]; S=[]
    for w in ws:
        S.append(w)
        if not re.search(r'[.?!]$',w['w']): continue
        n=len(S); best=[(0,None)]+[(1e9,None)]*n
        for j in range(1,n+1):
            for i in range(j):
                q=len(' '.join(x['w'] for x in S[i:j]))
                if q>mx and j-i>1: continue
                c=best[i][0]+(26-min(q,26))**2/20+(0 if j==n or S[j-1]['w'].endswith(',') else 9)+(25 if j-i==1 and n>1 else 0)+3
                if c<best[j][0]: best[j]=(c,i)
        k=n; r=[]
        while k: i=best[k][1]; r.append(S[i:k]); k=i
        out+=r[::-1]; S=[]
    return out+([S] if S else [])
B=os.environ['WORK'].rstrip('/')+'/'; FONT,FD,PL=sys.argv[1:4]; DRAFT='--draft' in sys.argv; EP=R+'/episodes/four-instincts'; SR=48000; J=json.load(open(PL)); W=json.load(open(EP+'/audio/vo.words.json')); L=json.load(open(EP+'/audio/lines.json'))
cuts=sorted((u['at'],u['n'],c,u) for c,j in J.items() for u in j['uses']); NF=cuts[-1][0]+cuts[-1][1]; D=NF/24; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(5); flt=lambda x,f,k:sosfilt(butter(2,f,k,fs=SR,output='sos'),x); ns=lambda:rng.standard_normal(N)
assert cuts[0][0]==0 and all(a[0]+a[1]==b[0] for a,b in zip(cuts,cuts[1:]))
cr=lambda *q:[(x,'crack',1.1) for x in q]
H={'E.A':cr(.22,.30,.38,.46,.54,.62)+[(.30,'boom',.8),(.62,'boom',.9)],'E.B':[(.14,'thud',.9)],'E.C':[(.2,'pop',.5),(.95,'pop',.5)],'E.G':[(1.2,'riser',.6)],'E.I':[(.35,'whoosh',.7),(.45,'pop',.7),(1.6,'boom',.6)],'E.J':[(.1,'riser',1),(1.72,'boom',1.4),(1.72,'thud',1.4),(1.76,'crack',1.2)],'E.L':[(.95,'thud',1.3),(.95,'boom',.8)],'E.O':[(.2,'pop',.7)],'E.P':[(0,'boom',.5)],'E.Q':[(.9,'riser',.9)],'E.R':[(.38,'crack',1.1),(.38,'boom',.7)],'E.T':[(1.35,'thud',1.1),(1.35,'boom',.8)],'E.U':[(.1,'whoosh',.8)],'E.X':cr(1.1,1.24,1.38,1.52,1.66,1.8,1.94)+[(2.05,'pop',.9),(1.97,'thud',.8)],'E.Y':[(.55,'thud',1.1)],
 'C.A':[(.05,'thud',1),(.2,'crack',.8)],'C.B':[(.2,'splash',1.5),(.2,'boom',1.2)],'C.D':[(.36,'pop',.6),(.92,'pop',.6)],'C.E':[(.5,'thud',.7),(1,'thud',.6)],'C.H':[(.2,'thud',.7)],'C.F':[(.2,'pop',.5),(.4,'pop',.5),(.6,'pop',.5)],'C.G':[(0,'boom',.6)],'C.J':[(.75,'boom',.5)],'C.K':[(1.15,'pop',.8),(.3,'boom',.6)],'C.M':[(.75,'pop',.7),(.4,'thud',.7)],'C.O':[(.62,'tick',1.6)],'C.P':[(.18,'tick',1.2)],'C.S':[(.1,'tick',1),(.5,'tick',1),(.9,'tick',1)],'C.T':[(0,'boom',.5)],'C.V':[(.55,'splash',1.1),(.55,'boom',.8)],'C.W':[(.05,'pop',.5)],'C.Y':[(.8,'crack',2),(.82,'crack',1.4),(.84,'pop',.9),(.86,'splash',.5)]+[(.95+.09*i,'tick',.7*.82**i) for i in range(10)],'C.a':[(.62,'pop',.9)],
 'P.A':[(0,'boom',.5)],'P.G':[(0,'boom',.4)],'P.H':[(q,'pop',.7) for q in(.25,.35,.45,1.38,1.48,1.58)],'P.I':[(.3,'whoosh',.8)],'P.J':[(.2,'whoosh',1)],'P.K':[(.7,'riser',.8)],'P.L':[(.4,'riser',.6),(2.02,'splash',1.2),(2.02,'boom',1)],'P.M':[(.45,'boom',1.2),(.45,'splash',.9)],'P.N':[(0,'boom',.5)],'P.P':[(q,'crack',1.1) for q in(.42,1.18,2.04,2.75)]+[(q+.02,'thud',.8) for q in(.42,1.18,2.04,2.75)],'P.Q':[(0,'boom',.9)],'P.S':[(q,'crack',1.1) for q in(.18,.72,1.25)]+[(q+.02,'thud',.8) for q in(.18,.72,1.25)],'P.T':[(.24,'thud',1.3),(.24,'boom',.7)],'P.V':[(0,'boom',.4)],
 'O.A':[(q,'squelch',1) for q in(.05,.42,1.08,1.7)],'O.D':[(q,'squelch',1) for q in(.3,.96,1.6)],'Q.E':[(0,'squelch',.7)],'Q.G':[(.7,'squelch',.6),(1,'squelch',.6)],'Q.I':[(.5,'squelch',.9),(1.2,'squelch',.7),(.4,'thud',.7)],'Q.J':[(.3,'squelch',.9),(1.4,'squelch',1),(2.2,'squelch',.9)],'Q.K':[(.72,'thud',.9)],'Q.L':[(.3,'squelch',.8),(1.25,'squelch',.8)],'Q.M':[(0,'boom',.4),(.3,'squelch',.8)],'Q.N':[(.75,'boom',.7)],'Q.O':[(1.1,'splash',.8)],'Q.P':[(.75,'thud',.5),(.6,'squelch',.9)],'Q.Q':[(.5,'squelch',.6),(1.1,'squelch',.6),(1.8,'squelch',.6)],'Q.R':[(.4,'squelch',.7),(1.1,'squelch',.7),(2,'squelch',.8),(2.9,'squelch',.6)],'Q.S':[(.15,'squelch',1.2),(.82,'squelch',1.2),(2.4,'thud',.6)],'Q.V':[(.6,'squelch',.6),(1.3,'squelch',.6)],
 'N.phone':[(1.35,'crack',1.6),(1.36,'boom',1)],'N.railpull':[(.5,'thud',.6)],'N.otiscut':[(2.25,'crack',1.5),(2.3,'whoosh',.6),(2.55,'thud',1.3)],'N.firststep':[(.75,'squelch',1.2)],'N.firststep2':[(.3,'squelch',1.1)],'N.sandgrains':[(2.0,'riser',.5),(2.4,'boom',.4)],'N.bag':[(.9,'squelch',.8),(1.0,'thud',.6)],'N.road2':[(.55,'whoosh',.8)],'N.dark':[(0,'boom',.8)],'N.phoneout':[(.3,'pop',.5)],'N.certificate':[(1.75,'thud',1.3)],'N.storm':[(.35,'boom',.6),(1.35,'crack',1.6),(1.35,'boom',1.5),(2.75,'boom',.6)],'N.seat':[(0,'whoosh',.8)],'N.stream':[(q,'splash',.12) for q in(.4,1.1,1.8,2.5,3.2)]}
WI=dict.fromkeys(['P.'+k for k in 'ABCDEFGHIJKLNOPRV'],.85)|dict.fromkeys(['E.B','E.C','E.D','E.E','E.F','E.G','E.H','E.S','E.T','E.U','E.V'],.6)|{'N.seat':1,'N.seat2':1,'N.storm':.8,'P.Q':.7,'P.S':.5,'N.beach':.3,'O.A':.25,'O.B':.25,'O.D':.25,'N.wreck':.3}|dict.fromkeys(['Q.'+k for k in 'EFGHIJKLMQRSUV'],.16)|{'Q.N':.8,'Q.O':.8,'N.nightcar':.1}
LAP=['C.'+k for k in 'CDEHNOPQRTUVXY']+['N.floating','N.floating2','N.phoneout','Q.N','Q.O']; UND=['C.F','C.G','C.K','C.M','C.W','N.dark']; POUR=['C.I','C.J','C.L','C.S']; RAIN=['N.road','N.road2','C.A','N.storm','N.nightcar']; FOREST=['N.jungle','N.stream']
hits=[]; wind=[]; amb={k:np.zeros(N) for k in('lap','und','pour','rain','forest')}; sq=[]
def lay(k,a,b): amb[k]=np.maximum(amb[k],np.clip(np.minimum((t-a+.1)/.15,(b+.1-t)/.15),0,1))
prev=None
for at,n,c,u in cuts:
    b=c.rstrip('*'); T0=at/24; T1=(at+n)/24
    for q,k,g in H.get(b,[]):
        x=T0+(q/J[c]['speed']-u['f0']/24)/u['rate']
        if T0-.05<=x<T1-.05: (sq if k=='squelch' else hits).append((max(0,x),k,g))
    if b in WI: wind.append([T0-.12,T1+.12,WI[b]])
    [lay(k,T0,T1) for k,s in(('lap',LAP),('und',UND),('pour',POUR),('rain',RAIN),('forest',FOREST)) if b in s]
    if prev and prev[0]!=b[0]: hits.append((max(0,T0-.08),'whoosh',.4))
    prev=b
E_=B+'epl'; os.makedirs(E_+'/audio',exist_ok=True); json.dump({'wind':[list(map(float,w)) for w in wind],'hits':[list(h) for h in hits]},open(E_+'/cues.json','w')); sp.run(f"cp {EP}/audio/vo.wav {EP}/audio/lines.json {E_}/audio/",shell=True,check=1); o_=sp.run([sys.executable,R+'/engine/sound.py',E_,str(D),B+'lmix.wav'],check=1,capture_output=True,text=True).stdout; print('quiet lines:',[l for l in o_.split('\n') if l.startswith('LOW')])
x,_=sf.read(B+'lmix.wav'); x=x[:N]
def squelch(d=.55):
    n=int(d*SR); q=np.arange(n)/SR; y=np.zeros(n); no=rng.standard_normal(n)
    for k in range(9): a=int(rng.uniform(0,d*.75)*SR); l=min(int(rng.uniform(.03,.09)*SR),n-a); v=np.arange(l)/SR; f0=rng.uniform(170,520); y[a:a+l]+=np.sin(2*np.pi*(f0*v+f0*rng.uniform(3,9)*v*v))*np.sin(np.pi*v/(l/SR))**2*rng.uniform(.3,.8)
    return y+flt(no,[180,900],'band')*np.exp(-q*7)*1.6*(.6+.4*np.sin(q*95))+np.sin(2*np.pi*(52*q+4*(1-np.exp(-q*25))))*np.exp(-q*13)*.9
for a,_,g in sq: y=squelch(); i=int(a*SR); m=min(len(y),N-i); x[i:i+m]+=y[:m]*g*.09
x+=amb['lap']*flt(ns(),[250,1500],'band')*(.55+.45*np.sin(2*np.pi*.55*t+np.sin(t*1.7)))*.04+amb['und']*flt(ns(),240,'low')*.18+amb['pour']*flt(ns(),[700,5200],'band')*.028+amb['rain']*flt(ns(),[1500,9000],'band')*.022
tt=np.arange(int(.09*SR))/SR
for a,b in [(at/24,(at+n)/24) for at,n,c,_ in cuts if c.rstrip('*') in FOREST]:   # a few birds
    q=a
    while q<b-.4:
        f=rng.uniform(2300,3900)
        for k in range(rng.integers(2,5)): i=int((q+k*.13)*SR); m=min(len(tt),N-i); x[i:i+m]+=(np.sin(2*np.pi*(f*tt+4200*tt*tt))*np.sin(np.pi*tt/.09)**2)[:m]*.012
        q+=rng.uniform(.5,1.1)
sf.write(B+'lmix2.wav',x/max(1,np.abs(x).max()/.95),SR)
SUB=[('a hundred and twenty miles an hour','120 miles an hour'),('twenty two miles an hour','22 miles an hour'),('twenty-two miles an hour','22 miles an hour'),('seventy miles an hour','70 miles an hour'),('seven miles an hour','7 miles an hour'),('forty-four','44'),('thirty-seven','37'),('eightieth','80th'),('seventy-five','75'),('five hundred pounds','500 pounds'),('a hundred and fifty times','150 times'),('ten thousand feet','10,000 feet'),('eighteen thousand feet','18,000 feet'),('a hundred and twenty','120'),('sixty seconds','60 seconds'),('eleven days','11 days')]; cl=lambda w:re.sub(r'[^a-z0-9-]','',w.lower()); O=[]; i=0
while i<len(W):
    for a,b in SUB:
        q=a.split()
        if [cl(w['w']) for w in W[i:i+len(q)]]==q: e=(re.findall(r'[.,?!]$',W[i+len(q)-1]['w'])+[''])[0]; O.append({'w':b+e,'s':W[i]['s'],'e':W[i+len(q)-1]['e']}); i+=len(q); break
    else: O.append(W[i]); i+=1
CH=[(i,l) for i,l in enumerate(L) if l['text'].startswith('Number ')]; TI=[('THE ELEVATOR'),('THE SAND'),('THE CAR'),('THE FALL')]; TS=[(l['start'],l['start']+min(2.6,l['dur']+.5)) for _,l in CH]; tm=lambda s:f"{int(s)//3600}:{int(s)//60%60:02d}:{s%60:05.2f}"
g=[c for c in lines(O) if c[0]['s']<D-.1 and not any(a-.05<=c[0]['s']<b-.6 for a,b in TS)]
ass="[Script Info]\nPlayResX: 1920\nPlayResY: 1080\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: C,Montserrat Thin ExtraBold,58,&H00FFFFFF,&H40000000,&H60000000,-1,1,2.5,3,2,80,80,64\nStyle: T,Montserrat Thin ExtraBold,150,&H00FFFFFF,&H40000000,&H60000000,-1,1,4,6,5,60,60,0\n[Events]\nFormat: Layer,Start,End,Style,Text\n"
for i,c in enumerate(g): e=min(g[i+1][0]['s'] if i+1<len(g) else D,c[-1]['e']+.5); ass+=f"Dialogue: 0,{tm(c[0]['s'])},{tm(min(e,D))},C,{{\\blur1.1}}{re.sub(r'[.,;:]+$','',' '.join(w['w'] for w in c))}\n"
for k,((a,b),n) in enumerate(zip(TS,TI)): ass+=f"Dialogue: 1,{tm(a)},{tm(b)},T,{{\\pos(960,540)\\blur1.4\\fad(80,180)\\fscx84\\fscy84\\t(0,160,\\fscx100\\fscy100)}}{{\\fs84\\c&H2BD4FF&}}{k+1}\\N{{\\r\\blur1.4}}{n}\n"
open(B+'lcap.ass','w').write(ass); fr=[]; miss=0; have={}
for at,n,c,u in cuts:
    d=f"{FD}/{c.replace('*','x')}"; h=have.setdefault(c,sorted(int(f[-8:-4]) for f in glob.glob(d+'/*.jpg')))
    for k in range(n):
        f=u['f0']+k*u['rate']
        if f not in h:
            miss+=1; f=min(h,key=lambda q:abs(q-f)) if h else None
        fr.append(f and f"{d}/{J[c]['shot']}_{f:04d}.jpg" if f!=0 else f"{d}/{J[c]['shot']}_0000.jpg")
print('missing',miss,'of',len(fr),'length',round(D,2),'captions',len(g)); print(' | '.join(' '.join(w['w'] for w in c) for c in g)[:1500])
if miss and not DRAFT or None in fr: sys.exit()
open(B+'llist.txt','w').write(''.join(f"file '{f}'\nduration {1/24}\n" for f in fr)); sz='960:540' if DRAFT else '1920:1080'
sp.run(f"ffmpeg -y -v error -r 24 -f concat -safe 0 -i {B}llist.txt -i {B}lmix2.wav -vf \"scale={sz}:flags=lanczos,unsharp=5:5:.5,ass={B}lcap.ass:fontsdir={FONT}\" -r 24 -c:v libx264 -preset medium -crf {26 if DRAFT else 17} -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart {B}four-instincts{'-draft' if DRAFT else ''}.mp4",shell=True,check=1)
