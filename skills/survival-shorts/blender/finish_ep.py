"""Joins the rendered frames of an episode, adds captions, voice and sound.  WORK=... finish_ep.py <elevator|sinking-car> <font folder> <frame folder>"""
import json,subprocess as sp,sys,re,os
import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R+'/engine')
from captions import lines
B=os.environ['WORK'].rstrip('/')+'/'; S,FONT,FD=sys.argv[1:4]; EP=f'{R}/episodes/{S}'; SR=48000
SHOTS={'elevator':dict(A=40,B=56,C=72,D=48,E=50,F=50,G=66,H=75,I=84,J=87,K=69,L=84,M=62,N=63,O=72,P=55,Q=69,R=54,S=52,T=84,U=59,V=63,W=61,X=105,Y=83,Z=52),
 'sinking-car':dict(A=57,B=41,C=43,D=51,E=50,F=56,G=45,H=33,I=55,J=45,K=93,L=58,M=60,N=43,O=36,P=32,Q=27,R=73,S=50,T=61,U=75,V=75,W=99,X=38,Y=108,Z=45,a=112,b=40)}[S]
at={}; c_=0
for k,n in SHOTS.items(): at[k]=c_/30; c_+=n
D=c_/30; N=int(D*SR); at['end']=D; r=np.random.default_rng(5); t=np.arange(N)/SR; flt=lambda x,f,k:sosfilt(butter(2,f,k,fs=SR,output='sos'),x); ns=lambda:r.standard_normal(N)
cut=lambda ks,g=.5:[[round(max(0,at[k]-.08),2),'whoosh',g] for k in ks]; A=lambda k,d,s_,g:[at[k]+d,s_,g]
extra=[]   # (from, to, signal, gain)
if S=='elevator':
    hits=[A('A',q,'crack',1.6) for q in(.22,.30,.38,.46,.54,.62)]+[A('A',.30,'boom',.8),A('A',.62,'boom',.9),A('B',.14,'thud',.9),A('C',.2,'pop',.5),A('C',.95,'pop',.5),A('G',1.2,'riser',.8),A('I',.35,'whoosh',.7),A('I',.45,'pop',.7),A('I',1.6,'boom',.6),A('J',.1,'riser',1.0),A('J',1.72,'boom',1.4),A('J',1.72,'thud',1.4),A('J',1.76,'crack',1.2),A('L',.95,'thud',1.3),A('L',.95,'boom',.8),A('O',.2,'pop',.7),A('P',0,'boom',.5),A('Q',.9,'riser',.9),A('R',.38,'crack',1.1),A('R',.38,'boom',.7),A('T',1.35,'thud',1.1),A('T',1.35,'boom',.8),A('U',.1,'whoosh',.8),A('V',0,'boom',.3),A('X',2.05,'pop',.9),A('X',1.97,'thud',.8),A('Y',.55,'thud',1.1)]+[A('X',q,'crack',1.2) for q in(1.1,1.24,1.38,1.52,1.66,1.8,1.94)]+cut('CDEFHKMNSWZ',.45)
    wind=[[at['A']+.6,at['G'],.75],[at['G'],at['J'],.45],[at['J'],at['J']+1.72,1.1],[at['K'],at['L'],.4],[at['L'],at['L']+.95,.7],[at['M'],at['P'],.3],[at['P'],at['R'],.55],[at['R']+.4,at['T'],.9],[at['T'],at['T']+1.3,.8],[at['U'],at['V'],.8],[at['Y'],at['Y']+1.6,.9]]
    hum=np.sin(2*np.pi*60*t)*.5+np.sin(2*np.pi*120.4*t)*.3; shake=flt(ns(),[60,260],'band')*(.6+.4*np.sign(np.sin(2*np.pi*11*t+2*np.sin(t*5)))); grind=flt(ns(),[1400,6500],'band')*(.7+.3*np.sin(2*np.pi*47*t)); eng=sum(np.sign(np.sin(2*np.pi*f*t))*.25+np.sin(4*np.pi*f*t)*.4 for f in(61,63.1,118))
    extra=[(at['B'],at['J']+1.7,shake,.10),(at['K'],at['L']+.9,shake,.07),(at['R']+.4,at['T']+1.3,shake,.10),(at['W'],at['X']+1,hum,.012),(at['Z'],D,hum,.012),(at['Y']+.55,at['Y']+1.7,grind,.09),(at['P']+.2,at['R'],flt(eng,600,'low')*np.clip((t-at['P'])/3,0,1),.06)]
    SUB=[('forty-four miles an hour','44 mph'),('seven miles an hour','7 mph'),('forty-four','44'),('thirty-seven','37 mph'),('seventy-five','75')]
else:
    hits=[A('A',.05,'thud',1.0),A('A',.2,'crack',.8),A('B',.20,'splash',1.5),A('B',.20,'boom',1.2),A('D',.36,'pop',.8),A('D',.92,'pop',.9),A('E',.5,'thud',.7),A('E',1.0,'thud',.6),A('H',.2,'thud',.7),A('F',.2,'pop',.5),A('F',.4,'pop',.5),A('F',.6,'pop',.5),A('G',0,'boom',.6),A('I',.4,'riser',.6),A('J',.75,'boom',.5),A('K',1.15,'pop',.8),A('K',.3,'boom',.6),A('M',.75,'pop',.7),A('M',.4,'thud',.7),A('N',.10,'splash',1.2),A('N',.10,'boom',.9),A('O',.62,'tick',1.6),A('O',.66,'pop',.7),A('P',.18,'tick',1.2),A('S',.1,'tick',1),A('S',.5,'tick',1),A('S',.9,'tick',1),A('T',0,'boom',.5),A('V',.55,'splash',1.1),A('V',.55,'boom',.8),A('W',.05,'pop',.6),A('Y',.80,'crack',2.0),A('Y',.82,'crack',1.4),A('Y',.84,'pop',.9),A('Y',.86,'splash',.5),A('a',.62,'pop',.9)]+[A('Y',.95+.09*i,'tick',.7*.82**i) for i in range(10)]+cut('CEIKLPQRUXZab',.4)
    wind=[[0,at['B']+.2,.8]]
    lap=flt(ns(),[250,1500],'band')*(.55+.45*np.sin(2*np.pi*.55*t+np.sin(t*1.7))); under=flt(ns(),240,'low')*(.7+.3*np.sin(t*1.3)); pour=flt(ns(),[700,5200],'band')*(.8+.2*np.sin(t*9)); motor=np.sin(2*np.pi*(190+6*np.sin(t*20))*t)*.5+flt(ns(),[300,900],'band')*.3
    extra=[(a_,b_,s_,g) for ks,s_,g in((['C','D','E','H','N','O','P','Q','R','T','U','V','X','Y'],lap,.045),(['F','G','K','M','W'],under,.20),(['C','I','J','L','S'],pour,.030)) for k in ks for a_,b_ in[(at[k],list(at.values())[list(at).index(k)+1])]]+[(at['P']+.22,at['P']+.98,motor,.05)]
    SUB=[('five hundred','500'),('a hundred and fifty','150')]
os.makedirs(B+'ep/audio',exist_ok=True); json.dump({'wind':wind,'hits':hits},open(B+'ep/cues.json','w')); json.dump({'wind':wind,'hits':hits},open(EP+'/cues.json','w'))
sp.run(f"cp {EP}/audio/vo.wav {EP}/audio/vo.words.json {EP}/audio/lines.json {B}ep/audio/",shell=True,check=1); sp.run([sys.executable,R+'/engine/sound.py',B+'ep',str(D),B+'mix.wav'],check=1)
x,_=sf.read(B+'mix.wav'); x=x[:N]
for a,b,sig,g in extra: x+=sig*g*np.clip(np.minimum((t-a)/.12,(b-t)/.12),0,1)
sf.write(B+'mix2.wav',x/max(1,np.abs(x).max()/.95),SR)
W=json.load(open(EP+'/audio/vo.words.json')); O=[]; i=0; cl=lambda w:re.sub(r'[^a-z0-9-]','',w.lower())   # spoken numbers become figures
while i<len(W):
    for a,b in SUB:
        q=a.split()
        if [cl(w['w']) for w in W[i:i+len(q)]]==q: O.append({'w':b+(re.findall(r'[.,?!]$',W[i+len(q)-1]['w'])+[''])[0],'s':W[i]['s'],'e':W[i+len(q)-1]['e']}); i+=len(q); break
    else: O.append(W[i]); i+=1
g=[c for c in lines(O,20) if c[0]['s']<D-.1]; print(' | '.join(' '.join(w['w'] for w in c) for c in g)); tm=lambda s:f"0:{int(s)//60:02d}:{s%60:05.2f}"
ass="[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: C,Montserrat Thin ExtraBold,84,&H00FFFFFF,&H60000000,&H60000000,-1,1,2.5,4,5,60,60,0\n[Events]\nFormat: Layer,Start,End,Style,Text\n"
for i,c in enumerate(g):
    e=min(g[i+1][0]['s'] if i+1<len(g) else D,c[-1]['e']+.5); txt=re.sub(r'[.,;:]+$','',' '.join(w['w'] for w in c)); ass+=f"Dialogue: 0,{tm(c[0]['s'])},{tm(min(e,D))},C,{{\\pos(540,1290)\\blur1.2\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}}{txt}\n"
open(B+'cap.ass','w').write(ass); fr=[f'{B}{FD}/{k}_{f:04d}.jpg' for k,n in SHOTS.items() for f in range(n)]; miss=[f for f in fr if not os.path.exists(f)]; print('missing',len(miss),'length',D)
if miss: sys.exit()
open(B+'list.txt','w').write(''.join(f"file '{f}'\nduration {1/30}\n" for f in fr))
sp.run(f"ffmpeg -y -v error -r 30 -f concat -safe 0 -i {B}list.txt -i {B}mix2.wav -vf \"scale=1080:1920:flags=lanczos,unsharp=5:5:.5,ass={B}cap.ass:fontsdir={FONT}\" -r 30 -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart {B}{S}.mp4",shell=True,check=1)
