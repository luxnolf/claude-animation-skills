"""Joins the rendered frames, adds captions, voice and wind for the plane-fall short.  finish_plane.py <font folder> [frame folder]"""
import json,subprocess as sp,sys,re,os
import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R+'/engine')
from captions import chunks
B=os.environ['WORK'].rstrip('/')+'/'; EP=R+'/episodes/plane-fall'
ORD=[('A',46),('B',41),('C',54),('D',89),('E',64),('F',62),('G',94),('H',97),('I',44),('J',75),('K',71),('L',82),('M',84),('N',65),('O',65),('P',99),('Q',92),('R',119),('S',56),('T',36),('U',71),('V',50)]; D=sum(n for _,n in ORD)/30; SR=48000; N=int(D*SR); r=np.random.default_rng(5)
flt=lambda x,f,k:sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
at={}; c_=0
for k,n in ORD: at[k]=c_/30; c_+=n
cuts=[(round(max(0,t-.08),2),'whoosh',.55) for k,t in at.items() if k in 'BCDFIJKNORSV']
h=[[0,'boom',.8],[at['G'],'boom',.4],[at['H']+.25,'pop',.7],[at['H']+.35,'pop',.7],[at['H']+.45,'pop',.7],[at['H']+1.38,'pop',.7],[at['H']+1.48,'pop',.7],[at['H']+1.58,'pop',.7],[at['I']+.3,'whoosh',.8],[at['J']+.2,'whoosh',1],[at['K']+.7,'riser',1],[at['L']+.4,'riser',.6],[at['L']+2.02,'splash',1.2],[at['L']+2.02,'boom',1],[at['M']+.45,'boom',1.2],[at['M']+.45,'splash',.9],[at['N'],'boom',.5]]
for a,ts in((at['P'],(.42,1.18,2.04,2.75)),(at['S'],(.18,.72,1.25))): h+=[x for t in ts for x in([a+t,'crack',1.1],[a+t+.02,'thud',.8],[a+t+.09,'crack',.6])]
h+=[[at['Q'],'boom',.9],[at['T']+.24,'thud',1.3],[at['T']+.24,'boom',.7],[at['V'],'boom',.4]]
os.makedirs(B+'ep/audio',exist_ok=True); json.dump({'wind':[[0,at['B'],.8],[at['B'],at['G'],1.0],[at['G'],at['I'],.5],[at['I'],at['L'],1.05],[at['L'],at['L']+2,.5],[at['N'],at['P'],1.0],[at['P'],at['Q'],.6],[at['Q'],at['S'],.75],[at['S'],at['T'],.6],[at['T']+.3,at['V'],.12],[at['V'],D,.9]],'hits':cuts+h},open(B+'ep/cues.json','w'))
sp.run(f"cp {EP}/audio/vo.wav {EP}/audio/vo.words.json {EP}/audio/lines.json {B}ep/audio/",shell=True,check=1)
sp.run([sys.executable,R+'/engine/sound.py',B+'ep',str(D),B+'mix.wav'],check=1)
x,_=sf.read(B+'mix.wav'); t=np.arange(N)/SR
def add(a,b,sig,g,f=.12): e=np.clip(np.minimum((t-a)/f,(b-t)/f),0,1); x[:N]+=sig*e*g
drone=sum(np.sign(np.sin(2*np.pi*f*t))*.25+np.sin(2*np.pi*f*2*t)*.4 for f in(52,54.3,103)); add(0,1.5,flt(drone,500,'low')*np.exp(-t*1.1),.05); add(at['Q'],at['S'],flt(drone,420,'low')*np.where(t<at['R'],1,np.exp(-np.maximum(0,t-at['R'])*.7)),.05)   # engines, fading as he falls away
fire=flt(r.standard_normal(N),[200,2400],'band')*(.5+.5*np.clip(flt(r.standard_normal(N),9,'low')*60,0,1)); add(at['Q'],at['R']+1.2,fire,.05)
cloth=flt(r.standard_normal(N),[90,700],'band')*(.5+.5*np.sign(np.sin(2*np.pi*15*t+2*np.sin(t*7)))); add(at['E'],at['G'],cloth,.05); add(at['J'],at['K'],cloth,.05)
sf.write(B+'mix2.wav',x/max(1,np.abs(x).max()/.95),SR)
W=json.load(open(EP+'/audio/vo.words.json')); O=[]; i=0   # spoken numbers become figures
SUB=[('a hundred and twenty miles an hour','120 mph'),('seventy miles an hour','70 mph'),('a hundred and twenty','120'),('eighteen thousand feet up','18,000 ft up'),('sixty','60')]; cl=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
while i<len(W):
    for a,b in SUB:
        q=a.split(); 
        if [cl(w['w']) for w in W[i:i+len(q)]]==q: O.append({'w':b+(re.findall(r'[.,?!]$',W[i+len(q)-1]['w'])+[''])[0],'s':W[i]['s'],'e':W[i+len(q)-1]['e']}); i+=len(q); break
    else: O.append(W[i]); i+=1
g=[c for c in chunks(O) if c[0]['s']<D-.1]; print(' | '.join(' '.join(w['w'] for w in c) for c in g))
tm=lambda s:f"0:{int(s)//60:02d}:{s%60:05.2f}"
ass="[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: C,Montserrat Thin ExtraBold,84,&H00FFFFFF,&H60000000,&H60000000,-1,1,2.5,4,5,60,60,0\n[Events]\nFormat: Layer,Start,End,Style,Text\n"
for i,c in enumerate(g):
    e=min(g[i+1][0]['s'] if i+1<len(g) else D,c[-1]['e']+.5); txt=re.sub(r'[.,;:]+$','',' '.join(w['w'] for w in c)); ass+=f"Dialogue: 0,{tm(c[0]['s'])},{tm(min(e,D))},C,{{\\pos(540,1290)\\blur1.2\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}}{txt}\n"
open(B+'cap.ass','w').write(ass)
FD=sys.argv[2] if len(sys.argv)>2 else 'fr3'; fr=[f'{B}{FD}/{k}_{f:04d}.jpg' for k,n in ORD for f in range(n)]
miss=[f for f in fr if not os.path.exists(f)]; print('missing',len(miss),'length',D)
if miss: sys.exit()
open(B+'list.txt','w').write(''.join(f"file '{f}'\nduration {1/30}\n" for f in fr))
sp.run(f"ffmpeg -y -v error -r 30 -f concat -safe 0 -i {B}list.txt -i {B}mix2.wav -vf \"scale=1080:1920:flags=lanczos,unsharp=5:5:.5,ass={B}cap.ass:fontsdir={sys.argv[1]}\" -r 30 -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart {B}plane-fall.mp4",shell=True,check=1)
