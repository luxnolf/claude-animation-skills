"""Joins the rendered frames of an episode, adds captions, voice and sound.  WORK=... finish_ep.py <elevator|sinking-car|no-spacesuit|thin-ice> <font folder> <frame folder>"""
import json,subprocess as sp,sys,re,os
import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R+'/engine')
from captions import lines
B=os.environ['WORK'].rstrip('/')+'/'; S,FONT,FD=sys.argv[1:4]; EP=f'{R}/episodes/{S}'; SR=48000
SHOTS={'elevator':dict(A=40,B=56,C=72,D=48,E=50,F=50,G=66,H=75,I=84,J=87,K=69,L=84,M=62,N=63,O=72,P=55,Q=69,R=54,S=52,T=84,U=59,V=63,W=61,X=105,Y=83,Z=52),
 'sinking-car':dict(A=57,B=41,C=43,D=51,E=50,F=56,G=45,H=33,I=55,J=45,K=93,L=58,M=60,N=43,O=36,P=32,Q=27,R=73,S=50,T=61,U=75,V=75,W=99,X=38,Y=108,Z=45,a=112,b=40)}.get(S)
if not SHOTS: d_={}; src=open(f"{R}/blender/{S.replace('-','_')}.py").read(); i=src.index('ST=dict('); exec(src[i:src.index('SHOT=sys',i)],d_); SHOTS=d_['FRAMES']   # newer episodes keep their timing in the scene script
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
elif S=='no-spacesuit':   # sound dies with the air: only thumps, breath and low tones out there
    hits=[A('A',.02,'boom',1.1),A('A',.05,'thud',1.0),A('A',.1,'whoosh',.8),A('C',0,'boom',.5),A('D',.30,'pop',.6),A('E',.9,'riser',.9),A('E',.45,'pop',.6),A('E',.53,'pop',.5),A('E',.61,'pop',.5),A('F',.9,'riser',.8),A('F',1.72,'pop',1.8),A('F',1.72,'boom',1.0),A('G',.05,'whoosh',.8),A('H',0,'boom',.5),A('J',.35,'pop',.6),A('J',.44,'pop',.5),A('J',.53,'pop',.5),A('K',.1,'riser',.4),A('L',0,'boom',.4),A('M',0,'boom',.5),A('O',.2,'riser',.8),A('O',1.5,'pop',.7),A('P',.2,'riser',.5),A('S',.62,'pop',1.6),A('S',.62,'whoosh',1.0),A('S',.70,'boom',.7),A('T',0,'boom',.5),A('V',1.05,'thud',1.4),A('V',1.05,'boom',.9),A('W',.05,'whoosh',1.2),A('X',.38,'pop',.7),A('Y',.8,'thud',.6),A('Z',.62,'thud',1.4),A('Z',.62,'boom',.8),A('Z',.7,'whoosh',.9),A('a',.9,'pop',.7),A('b',.3,'riser',1.0),A('b',1.85,'boom',1.0)]+cut('BDFGIJKLNOPQRTUXYa',.35)
    wind=[[0,at['B']+.3,.6]]; hum=np.sin(2*np.pi*50*t)*.4+np.sin(2*np.pi*75.3*t)*.4+np.sin(2*np.pi*100*t)*.15; hiss=flt(ns(),[1800,8000],'band'); bubble=flt(ns(),[500,2600],'band')*np.clip(np.sin(2*np.pi*13*t+3*np.sin(t*21)),0,1)**2; heart=sum(np.exp(-((t-q)%1.0)*22)*np.sin(2*np.pi*52*((t-q)%1.0)) for q in(0,.22)); alarm=np.sign(np.sin(2*np.pi*620*t))*(np.sin(2*np.pi*1.75*t)>0)
    extra=[(at['B'],at['M'],heart,.12),(at['B'],at['R'],hum,.030),(at['P'],at['R'],bubble,.06),(at['R'],at['S']+.6,hum,.05),(at['S']+.62,at['V'],hiss,.022),(at['T'],at['W'],heart,.18),(at['W'],at['Y'],flt(hiss,4200,'low'),.05),(at['Z']+.6,at['a'],hiss,.022),(at['Y'],at['Z']+.4,heart,.14),(at['a'],at['b'],heart,.08),(at['b'],D,flt(alarm,1800,'low'),.010),(at['b']+.4,D,hiss,.018)]
    SUB=[('nineteen sixty','1960'),('nineteen sixty-six','1966'),('ten','10')]
elif S=='thin-ice':
    hits=[A('A',.02,'crack',1.6),A('A',.10,'crack',.9),A('A',.24,'splash',.9),A('A',.24,'boom',.8),A('C',.05,'splash',.8),A('D',0,'boom',.6),A('G',.35,'pop',.8),A('H',.45,'crack',1.7),A('H',.63,'splash',1.0),A('H',.60,'boom',.7),A('I',.1,'splash',.5),A('J',.25,'pop',.6),A('J',.43,'pop',.6),A('J',.61,'pop',.6),A('J',.79,'pop',.6),A('K',.50,'whoosh',.6),A('K',1.55,'whoosh',.6),A('L',.45,'pop',.6),A('L',0,'boom',.5),A('M',1.0,'pop',.8),A('M',.1,'whoosh',.6),A('N',.1,'riser',.8),A('N',.2,'splash',.6),A('N',.8,'splash',.5),A('P',.35,'pop',.6),A('P',.42,'crack',1.8),A('P',.42,'boom',.8),A('Q',.2,'pop',.6),A('Q',.36,'pop',.5),A('S',0,'boom',.4),A('U',0,'whoosh',.6),A('V',1.8,'riser',.8),A('W',0,'boom',.8),A('X',.9,'boom',.7),A('Y',.2,'boom',.5),A('Y',1.3,'boom',.5),A('Z',.1,'pop',.3),A('a',.30,'pop',.6),A('b',.55,'crack',1.6),A('b',.55,'boom',.7),A('c',.05,'crack',1.3),A('c',.5,'crack',.8)]+cut('BCEFHKLMOQRSTVXZab',.35)
    wind=[[0,at['B'],.5],[at['E'],at['L'],.22],[at['N'],at['U'],.25],[at['U'],at['W'],.6],[at['b'],D,.3]]
    lap=flt(ns(),[250,1500],'band')*(.55+.45*np.sin(2*np.pi*.7*t+np.sin(t*1.7))); under=flt(ns(),240,'low')*(.7+.3*np.sin(t*1.3)); churn=flt(ns(),[400,3000],'band')*np.clip(np.sin(2*np.pi*1.45*t*2),.1,1); gasp=flt(ns(),[900,4200],'band')*np.clip(np.sin(2*np.pi*1.2*t),0,1)**2; br=flt(ns(),[700,2600],'band')*np.clip(np.sin(2*np.pi*.42*t),0,1)**2; heart=sum(np.exp(-((t-q)%1.25)*20)*np.sin(2*np.pi*50*((t-q)%1.25)) for q in(0,.25)); beep=np.sin(2*np.pi*880*t)*(((t-at['Z'])%.85)<.09); ski=flt(ns(),[900,7000],'band')*(.6+.4*np.sin(2*np.pi*.55*t))
    nx=lambda k:list(at.values())[list(at).index(k)+1]
    extra=[(at[k],nx(k),s_,g) for ks,s_,g in(('CEFGHIJKST',lap,.045),('BDLMWX',under,.20),('MN',churn,.045),('C',gasp,.050),('F',br,.035),('UV',ski,.030),('DTX',heart,.16),('Za',beep,.012)) for k in ks]
    SUB=[('eighty','80'),('fifty-seven','57'),('nineteen ninety-nine','1999'),('ten','10'),('nine','9')]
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
HOOK={'no-spacesuit':('HOLD YOUR BREATH','OR EXHALE?'),'thin-ice':('WHICH WAY OUT?','FORWARD OR BACK?')}.get(S)   # the choice, on screen from frame 1 to about 2.6 s
if HOOK: ass+=f"Dialogue: 1,{tm(0)},{tm(2.6)},C,{{\\pos(540,300)\\fs112\\bord5\\blur1\\fad(0,160)}}{HOOK[0]}\\N{{\\c&H2FD8FF&}}{HOOK[1]}\n"
open(B+'cap.ass','w').write(ass); fr=[f'{B}{FD}/{k}_{f:04d}.jpg' for k,n in SHOTS.items() for f in range(n)]; miss=[f for f in fr if not os.path.exists(f)]; print('missing',len(miss),'length',D)
if miss: sys.exit()
open(B+'list.txt','w').write(''.join(f"file '{f}'\nduration {1/30}\n" for f in fr))
sp.run(f"ffmpeg -y -v error -r 30 -f concat -safe 0 -i {B}list.txt -i {B}mix2.wav -vf \"scale=1080:1920:flags=lanczos,unsharp=5:5:.5,ass={B}cap.ass:fontsdir={FONT}\" -r 30 -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart {B}{S}.mp4",shell=True,check=1)
