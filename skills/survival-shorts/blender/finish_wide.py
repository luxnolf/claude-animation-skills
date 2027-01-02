"""Assembles any widescreen long video made from Shorts scenes. Every cut brings along the sounds its Short had at that moment (read from finish_ep.py), so only new scenes need sounds of their own.
WORK=... finish_wide.py <episode> <font folder> <frames folder> [--draft]     plan.json is read from this folder; --draft fills gaps with the nearest frame, half size.
episodes/<episode>/long.json: titles [chapter names], sounds {N.scene: [[second, sound, gain]]}, subs [[spoken, written]], counters [{line, at, dur, from, to, text}], calls [{line, at, dur, text}]"""
import json,subprocess as sp,sys,re,os,glob,textwrap
import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R+'/engine')
from captions import lines
B=os.environ['WORK'].rstrip('/')+'/'; S_,FONT,FD=sys.argv[1:4]; DRAFT='--draft' in sys.argv; EP=f'{R}/episodes/{S_}'; SR=48000; J=json.load(open(R+'/blender/plan.json')); W=json.load(open(EP+'/audio/vo.words.json')); L=json.load(open(EP+'/audio/lines.json')); Q=json.load(open(EP+'/long.json')); FN=json.load(open(EP+'/cams.json'))['scripts']
LT=[l for l in L if l['text'].strip()]
cuts=sorted((u['at'],u['n'],c,u) for c,j in J.items() for u in j['uses']); NF=cuts[-1][0]+cuts[-1][1]; D_=NF/24; N_=int(D_*SR); assert cuts[0][0]==0 and all(a[0]+a[1]==b[0] for a,b in zip(cuts,cuts[1:]))
# ---------- each Short's own sound list
SRC=open(R+'/blender/finish_ep.py').read()
def kit(fn):
    S=fn[:-3].replace('_','-'); d={}; q=open(f'{R}/blender/{fn}').read(); i=q.index('ST=dict('); exec(q[i:q.index('SHOT=sys',i)],d); at={}; c_=0
    for k,n in d['FRAMES'].items(): at[k]=c_/30; c_+=n
    D=c_/30; N=int(D*SR); at['end']=D; g=dict(np=np,at=dict(at),D=D,N=N,r=np.random.default_rng(5),t=np.arange(N)/SR,SR=SR,butter=butter,sosfilt=sosfilt,extra=[],A=lambda k,d_,s_,g_:[at[k]+d_,s_,g_],cut=lambda ks,g_=.5:[]); g['flt']=lambda x,f,k:sosfilt(butter(2,f,k,fs=SR,output='sos'),x); g['ns']=lambda:g['r'].standard_normal(N); g['rng']=g['r']
    i=SRC.index(f"if S=='{S}':"); i=SRC.index('\n',i)+1; e=re.search(r'^(elif |else:)',SRC[i:],re.M).start(); exec(textwrap.dedent(SRC[i:i+e]),g); k=list(at); g['win']={a:(at[a],at[b]) for a,b in zip(k,k[1:])}; return g
K={c:kit(fn) for c,fn in FN.items()}; hits=[]; wind=[]; bed=np.zeros(N_); prev=None
for at,n,c,u in cuts:
    b=c.rstrip('*'); T0,T1=at/24,(at+n)/24; sp_=J[c]['speed']; conv=lambda q:T0+(q/sp_-u['f0']/24)/u['rate']
    if b[0]=='N': hits+=[[conv(q),k,g] for q,k,g in Q['sounds'].get(b,[]) if T0<=conv(q)<T1-.05]
    else:
        g=K[b[0]]; a,z=g['win'][b[2:]]
        hits+=[[max(0,conv(h[0]-a)),h[1],h[2]*.8] for h in g['hits'] if a-.01<=h[0]<z-.02 and T0-.03<=conv(h[0]-a)<T1-.05]
        for w in g['wind']:
            if w[0]<(a+z)/2<w[1]: wind.append([max(0,T0-.12),T1+.12,float(w[2])])
        for x0,x1,sig,gain in g['extra']:
            lo,hi=max(x0,a),min(x1,z)
            if hi-lo<.12: continue
            whole=x0<=a+.15 and x1>=z-.15; s0=T0 if whole else conv(lo-a); s1=T1 if whole else min(T1,conv(hi-a)); s0=max(s0,T0)
            if s1-s0<.1: continue
            i0=int(s0*SR); m=min(int((s1-s0)*SR)+2400,N_-i0); src=int((lo+u['f0']/24*sp_)*SR)%len(sig); y=np.take(sig,np.arange(src,src+m),mode='wrap'); q=np.arange(m)/SR; bed[i0:i0+m]+=y*gain*np.clip(np.minimum((q+.02)/.10,(m/SR-q)/.10),0,1)
    hits.append([max(0,T0-.08),'whoosh',.3 if prev and prev!=b[0] else .16]); prev=b[0]
hits.sort(); E_=B+'epl'; os.makedirs(E_+'/audio',exist_ok=True); json.dump({'wind':wind,'hits':[[float(h[0]),h[1],float(h[2])] for h in hits]},open(E_+'/cues.json','w')); sp.run(f"cp {EP}/audio/vo.wav {EP}/audio/lines.json {E_}/audio/",shell=True,check=1)
o_=sp.run([sys.executable,R+'/engine/sound.py',E_,str(D_),B+'lmix.wav'],check=1,capture_output=True,text=True).stdout; print(len(hits),'sounds; quiet lines:',[l for l in o_.split('\n') if l.startswith('LOW')])
x,_=sf.read(B+'lmix.wav'); x=x[:N_]; vo,vr=sf.read(EP+'/audio/vo.wav'); vo=np.interp(np.arange(int(len(vo)*SR/vr))*vr/SR,np.arange(len(vo)),vo); k_=int(.12*SR); ev=np.sqrt(np.convolve(np.pad(vo,(0,max(0,N_-len(vo))))[:N_]**2,np.ones(k_)/k_,'same')); duck=1-.45*np.clip(ev/.03,0,1); x=x+(bed*duck if x.ndim==1 else (bed*duck)[:,None]); sf.write(B+'lbed.wav',bed*duck,SR); x/=max(1,np.abs(x).max()/.95)
# where the voice is less than 10 dB over the rest, the rest goes down; then one steady gain and a limiter (loudnorm in one pass pumps the quiet parts up)
m_=x if x.ndim==1 else x.mean(1); v_=np.pad(vo,(0,max(0,N_-len(vo))))[:N_]; g_=(m_@v_)/(v_@v_); r_=m_-g_*v_; on=ev>.012; h_=SR//2; cut=[]
for i in range(0,N_,h_):
    q=slice(max(0,i-h_),i+2*h_); k=on[q]; cut.append(0 if k.mean()<.3 else min(0,10*np.log10(((g_*v_[q][k])**2).mean()/((r_[q][k]**2).mean()+1e-12))-10))
gn=10**(np.interp(np.arange(N_),np.arange(len(cut))*h_+h_/2,cut)/20); print('background lowered in',sum(c<-.1 for c in cut),'half seconds, most',round(min(cut),1),'dB'); V_=g_*v_ if x.ndim==1 else (g_*v_)[:,None]; x=V_+(x-V_)*(gn if x.ndim==1 else gn[:,None]); sf.write(B+'lpre.wav',x,SR,subtype='FLOAT')
lu=lambda f:float(re.findall(r'I:\s+(-?[\d.]+) LUFS',sp.run(f"ffmpeg -hide_banner -nostats -i {f} -af ebur128 -f null -",shell=True,capture_output=True,text=True).stderr)[-1]); up=-14.3-lu(B+'lpre.wav')
for _ in range(3): sp.run(f"ffmpeg -y -v error -i {B}lpre.wav -af volume={up:.2f}dB,aresample=192000,alimiter=limit=.72:attack=3:release=80:level=0,aresample=48000 {B}lmix2.wav",shell=True,check=1); z=lu(B+'lmix2.wav'); up+=-14.3-z
print('loudness',z)
# ---------- words on screen
cl=lambda w:re.sub(r"[^a-zåä0-9'-]",'',w.lower()); O=[]; i=0; seen=set()
while i<len(W):
    for a,b in Q['subs']:
        q=a.split()
        if [cl(w['w']) for w in W[i:i+len(q)]]==q: seen.add(a); O.append({'w':b+(re.findall(r'[.,?!]$',W[i+len(q)-1]['w'])+[''])[0],'s':W[i]['s'],'e':W[i+len(q)-1]['e']}); i+=len(q); break
    else: O.append(W[i]); i+=1
print('number swaps never used:',[a for a,_ in Q['subs'] if a not in seen])
CH=[l for l in L if l['text'].startswith('Number ')]; TS=[(l['start'],l['start']+min(2.6,l['dur']+.4)) for l in CH]; assert len(CH)==len(Q['titles']); tm=lambda s:f"{int(s)//3600}:{int(s)//60%60:02d}:{s%60:05.2f}"
g=[c for c in lines(O) if c[0]['s']<D_-.1 and not any(a-.05<=c[0]['s']<b-.6 for a,b in TS)]
st=lambda n,sz,al,mv,col='&H00FFFFFF',o=3:f"Style: {n},Montserrat Thin ExtraBold,{sz},{col},&H40000000,&H60000000,-1,1,{o},4,{al},80,80,{mv}\n"
ass="[Script Info]\nPlayResX: 1920\nPlayResY: 1080\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\n"+st('C',58,2,64,o=2.5)+st('T',150,5,0,o=4)+st('K',128,9,70)+st('V',92,8,90)+"[Events]\nFormat: Layer,Start,End,Style,Text\n"
for i,c in enumerate(g): e=min(g[i+1][0]['s'] if i+1<len(g) else D_,c[-1]['e']+.5); ass+=f"Dialogue: 0,{tm(c[0]['s'])},{tm(min(e,D_))},C,{{\\blur1.1}}{re.sub(r'[.,;:]+$','',' '.join(w['w'] for w in c))}\n"
for k,((a,b),n) in enumerate(zip(TS,Q['titles'])): ass+=f"Dialogue: 1,{tm(a)},{tm(b)},T,{{\\pos(960,540)\\blur1.4\\fad(80,180)\\fscx84\\fscy84\\t(0,160,\\fscx100\\fscy100)}}{{\\fs84\\c&H2BD4FF&}}{k+1}\\N{{\\r\\blur1.4}}{n}\n"
def when(o): assert o['starts'] in LT[o['line']]['text'],o; return LT[o['line']]['start']+o['at']
for o in Q['counters']:   # a number that runs, top right
    a=when(o); run=o['run']; n=max(2,int(run*12)); E=min(D_,a+o['dur'])
    for i in range(n+1):
        p=i/n; v=o['from']+(o['to']-o['from'])*(1-(1-p)**2); s0=a+run*p; s1=a+run*(i+1)/n if i<n else E; ass+=f"Dialogue: 2,{tm(s0)},{tm(s1)},K,{{\\blur1.2}}{o['text'].replace('#',f'{v:,.0f}')}\n"
for o in Q['calls']: a=when(o); ass+=f"Dialogue: 2,{tm(a)},{tm(min(D_,a+o['dur']))},V,{{\\blur1.3\\fad(70,120)\\fscx80\\fscy80\\t(0,140,\\fscx100\\fscy100)}}{o['text']}\n"
open(B+'lcap.ass','w').write(ass); fr=[]; miss=0; have={}
for at,n,c,u in cuts:
    d=f"{FD}/{c.replace('*','x')}"; h=have.setdefault(c,sorted(int(f[-8:-4]) for f in glob.glob(d+'/*.jpg')))
    for k in range(n):
        f=u['f0']+k*u['rate']
        if f not in h: miss+=1; f=min(h,key=lambda q:abs(q-f)) if h else None
        fr.append(None if f is None else f"{d}/{J[c]['shot']}_{f:04d}.jpg")
print('missing',miss,'of',len(fr),'length',round(D_,2),'captions',len(g)); open(B+'lcaps.txt','w').write(' | '.join(' '.join(w['w'] for w in c) for c in g))
if miss and not DRAFT or None in fr: sys.exit('not all frames are there yet')
open(B+'llist.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\nduration {1/24}\n" for f in fr)); sz='960:540' if DRAFT else '1920:1080'
sp.run(f"ffmpeg -y -v error -r 24 -f concat -safe 0 -i {B}llist.txt -i {B}lmix2.wav -vf \"scale={sz}:flags=lanczos,unsharp=5:5:.5,ass={B}lcap.ass:fontsdir={FONT}\" -r 24 -c:v libx264 -preset medium -crf {26 if DRAFT else 17} -pix_fmt yuv420p -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart {B}{S_}{'-draft' if DRAFT else ''}.mp4",shell=True,check=1)
