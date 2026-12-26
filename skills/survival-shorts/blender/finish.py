"""Joins the rendered frames, adds captions, voice and wet-mud sound for the quicksand short."""
import json,subprocess as sp,sys,re,os
ROOT=os.path.abspath(os.path.dirname(__file__)+'/../../..')
import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt
sys.path.insert(0,ROOT+'/skills/survival-shorts/engine')
from captions import chunks
B=os.environ['WORK'].rstrip('/')+'/'; EP=ROOT+'/skills/survival-shorts/episodes/quicksand'
ORD=[('A',60),('B',42),('D',66),('C',81),('E',44),('F',108),('G',72),('H',38),('I',99),('J',79),('K',83),('L',66),('M',65),('N',60),('O',40),('P',65),('Q',81),('R',110),('S',101),('U',48),('V',91)]; D=sum(n for _,n in ORD)/30; SR=48000; N=int(D*SR); r=np.random.default_rng(5)
flt=lambda x,f,k:sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
def squelch(d=.5):   # suction: noise through a falling resonance, plus bubbles
    n=int(d*SR); q=np.arange(n)/SR; x=np.zeros(n); no=r.standard_normal(n)
    for k in range(9):
        a=int(r.uniform(0,d*.75)*SR); L=int(r.uniform(.03,.09)*SR); L=min(L,n-a); u=np.arange(L)/SR; f0=r.uniform(170,520); x[a:a+L]+=np.sin(2*np.pi*(f0*u+f0*r.uniform(3,9)*u*u))*np.sin(np.pi*u/(L/SR))**2*r.uniform(.3,.8)
    x+=flt(no,[180,900],'band')*np.exp(-q*7)*1.6*(.6+.4*np.sin(q*95)); x+=np.sin(2*np.pi*(52*q+4*(1-np.exp(-q*25))))*np.exp(-q*13)*.9; return x
at={}; c_=0
for k,n in ORD: at[k]=c_/30; c_+=n
cuts=[(round(t-.08,2),'whoosh',.45) for k,t in at.items() if k in 'BDCFGJKLNPSV']
json.dump({'wind':[[0,30.1,.18],[at['N'],at['P'],.85],[at['P'],at['Q'],.4],[at['S'],D,.25]],'hits':cuts+[[0,'boom',.6],[6.6,'thud',.6],[7.1,'thud',.6],[7.68,'thud',.8],[7.68,'boom',.25],[at['E'],'thud',.7],[at['I']+.4,'thud',.8],[at['I']+.6,'thud',.7],[at['I']+.8,'thud',.8],[at['J']+.8,'thud',.4],[at['K']-.9,'riser',.4],[at['K']+.72,'thud',.9],[at['K']+.75,'boom',.4],[at['M'],'boom',.4],[at['N']+.75,'boom',.7],[at['O']-.6,'riser',.8],[at['O']+1.25,'splash',.8],[at['P']+.75,'thud',.5],[at['S']+2.4,'thud',.6],[at['S']+3.1,'thud',.6]]},open(B+'cues.json','w'))
os.makedirs(B+'ep/audio',exist_ok=True); sp.run(['cp',B+'cues.json',B+'ep/'],check=1); sp.run(f"cp {EP}/audio/vo.wav {EP}/audio/vo.words.json {B}ep/audio/",shell=True,check=1)
json.dump([l for l in json.load(open(EP+'/audio/lines.json')) if l['start']<D-.5],open(B+'ep/audio/lines.json','w'))
sp.run([ROOT+'/kit/.venv/bin/python',ROOT+'/skills/survival-shorts/engine/sound.py',B+'ep',str(D),B+'mix.wav'],check=1)
x,_=sf.read(B+'mix.wav')
for t,g in((.05,.5),(.42,.8),(1.08,.8),(1.7,.6),(3.45,.5),(3.82,.8),(4.48,.8),(5.1,.6),(6.6,1),(7.1,1),(7.68,1.2),(at['E'],.7),(at['G']+.7,.6),(at['G']+1.0,.6),(at['I']+.5,.9),(at['I']+1.2,.7),(at['J']+.3,.9),(at['J']+1.4,1),(at['J']+2.2,.9),(at['K']+.75,1.2),(at['L']+.3,.8),(at['L']+1.25,.8),(at['M']+.3,.8),(at['M']+1.2,.8),(at['P']+.6,.9),(at['Q']+.5,.6),(at['Q']+1.1,.6),(at['Q']+1.8,.6),(at['R']+.4,.7),(at['R']+1.1,.7),(at['R']+2.0,.8),(at['R']+2.9,.6),(at['S']+.15,1.2),(at['S']+.82,1.2),(at['V']+.6,.6),(at['V']+1.3,.6),(at['V']+2.0,.6)): s=squelch(.55); i=int(t*SR); m=min(len(s),N-i); x[i:i+m]+=s[:m]*g*.10
sf.write(B+'mix2.wav',x/max(1,np.abs(x).max()/.95),SR)
W=json.load(open(EP+'/audio/vo.words.json')); g=[c for c in chunks(W) if c[0]['s']<D-.1]
tm=lambda s:f"0:{int(s)//60:02d}:{s%60:05.2f}"
ass="[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: C,Montserrat Thin ExtraBold,84,&H00FFFFFF,&H60000000,&H60000000,-1,1,2.5,4,5,60,60,0\n[Events]\nFormat: Layer,Start,End,Style,Text\n"
for i,c in enumerate(g):
    e=min(g[i+1][0]['s'] if i+1<len(g) else D,c[-1]['e']+.5); txt=re.sub(r'[.,;:]+$','',' '.join(w['w'] for w in c)); ass+=f"Dialogue: 0,{tm(c[0]['s'])},{tm(min(e,D))},C,{{\\pos(540,1290)\\blur1.2\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}}{txt}\n"
open(B+'cap.ass','w').write(ass)
FD=sys.argv[2] if len(sys.argv)>2 else 'fr2'; fr=[f'{B}{FD}/{k}_{f:04d}.jpg' for k,n in ORD for f in range(n)]
miss=[f for f in fr if not os.path.exists(f)]; print('missing',len(miss)); fr=[f for f in fr if f not in miss]
open(B+'list.txt','w').write(''.join(f"file '{f}'\nduration {1/30}\n" for f in fr))
sp.run(f"ffmpeg -y -v error -r 30 -f concat -safe 0 -i {B}list.txt -i {B}mix2.wav -vf \"scale=1080:1920:flags=lanczos,unsharp=5:5:.5,ass={B}cap.ass:fontsdir={sys.argv[1]}\" -r 30 -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart {B}quicksand.mp4",shell=True,check=1)
