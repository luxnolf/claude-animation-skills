"""shots.json -> what to render (plan.json): one entry per scene and camera, every use of it, speed, frames wanted. 24 frames a second.  python plan.py [episode, default four-instincts]
An episode can bring its own episodes/<episode>/cams.json: scripts {letter: script}, new {scene: script}, cams {code*: 'turn,lift,zoom'}, off {'cut number,code': seconds}."""
import json,re,os,sys
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/episodes/'+(sys.argv[1] if len(sys.argv)>1 else 'four-instincts')+'/'; H=os.path.dirname(os.path.abspath(__file__)); S=json.load(open(P+'shots.json')); FN=dict(E='elevator.py',Q='quicksand.py',C='sinking_car.py',P='plane_fall.py',O='quicksand_opening.py'); OR={}
for c,fn in FN.items():
    m=re.search(r'FRAMES=dict\((.*?)\)',open(H+'/'+fn).read())
    if m: OR.update({c+'.'+k.strip():int(v)/30 for k,v in (x.split('=') for x in m.group(1).split(','))})
OR.update({'O.A':2.0,'O.B':2.1,'O.C':2.0,'O.D':2.2}); NEW=dict(phoneout='n_car.py',score='n_score.py',phone='n_elev.py',railpull='n_elev.py',bettyrides='n_elev.py',otis='n_elev.py',beach='n_sand.py',firststep='n_sand.py',sandgrains='n_sand.py',bag='n_sand.py',wreck='n_fall.py',certificate='n_fall.py',storm='n_fall.py',seat='n_fall.py',jungle='n_fall.py',stream='n_fall.py')
CAM={'C.D*':'-75,.05,1.05','C.E*':'10,.02,1.3','C.I*':'8,0,1.5','C.R*':'38,.08,1.25','C.V*':'-30,0,1.5','C.Z*':'14,0,1.5','C.a*':'14,.04,1.3','E.A*':'115,0,1.1','E.F*':'20,-.1,1.3','E.I*':'-13,0,1.55','E.J*':'0,-.03,1.5','E.K*':'95,0,1.1','E.L*':'-20,.06,1.5','E.M*':'24,.06,1.5','E.O*':'13,.02,1.5','E.P*':'40,0,1.25','E.Q*':'62,.05,1.0','E.R*':'28,0,1.35','E.W*':'-94,0,1.1','E.X*':'0,.03,1.6','E.Y*':'10,.25,1.5','O.A*':'62,.10,1.0','O.D*':'-48,.12,.78','P.C*':'100,0,1.0','P.D*':'80,-.25,1.1','P.G*':'60,.1,1.35','P.H*':'32,-.05,1.35','P.I*':'70,-.15,1.1','P.L*':'42,-.02,1.35','P.N*':'36,-.05,1.0','P.O*':'150,-.1,1.05','P.Q*':'64,-.15,1.1','Q.E*':'60,.12,1.15','Q.F*':'-16,.03,1.12','Q.G*':'-62,.1,1.0','Q.S*':'48,.05,1.1'}
OFF={(6,'E.G'):.30,(19,'E.G'):.2,(7,'Q.F'):.9,(68,'Q.F'):1.5,(69,'Q.F*'):1.4,(9,'P.K'):.6,(13,'E.X*'):.9,(27,'E.J*'):.85,(67,'Q.G'):.4,(84,'Q.V'):.4,(178,'Q.V'):.5,(83,'Q.R'):.8,(86,'Q.S*'):.9,(181,'Q.U'):.5,(114,'C.R'):.3,(123,'C.Y'):.3,(125,'C.a'):.2,(175,'C.a*'):.5,(134,'P.D'):.3,(143,'P.D'):.3,(144,'P.D*'):.4,(137,'P.G'):.3,(176,'P.G*'):.5,(139,'P.H*'):.6,(158,'P.U'):.34,(170,'E.I'):.3,(173,'P.K'):.6,(177,'E.N'):.3,(182,'C.W'):1.5}
if os.path.exists(P+'cams.json'):
    Q=json.load(open(P+'cams.json')); FN=Q['scripts']; NEW=Q['new']; CAM={}; OFF={(int(k.split(',')[0]),k.split(',')[1]):v for k,v in Q.get('off',{}).items()}; OR={}
    for c,fn in FN.items():
        d={}; exec(re.search(r'^ST=dict\(.*?\)$',open(H+'/'+fn).read(),re.M).group(0),d); k=list(d['ST']); OR.update({c+'.'+a:d['ST'][k[i+1]]-d['ST'][a] for i,a in enumerate(k[:-1])})
    TURN=['26,.04,1.2','-24,.03,1.2','0,-.02,1.5','14,.06,1.4']; n=0; cnt={}
    for i,x in enumerate(S):
        c=x['shot']; b=c.rstrip('*')
        if c[-1]=='*' and c not in CAM: CAM[c]=Q['cams'].get(c,TURN[n%4]); n+=1
        if b[0]!='N':   # a scene used again starts later in its action, when it is long enough
            cnt[c]=cnt.get(c,0)+1; spare=OR[b]-x['dur']
            if cnt[c]%2==0 and spare>.25: OFF.setdefault((i,c),round(spare,2))
MINS={} if os.path.exists(P+'cams.json') else {'C.A':.42,'E.U':.58,'C.T':.7}; J={}; U=[]
for i,x in enumerate(S):
    c=x['shot']; b=c.rstrip('*'); 
    if c=='Q.A' and 'O' in FN: c=b='O.A'
    star=c.endswith('*')
    if b[0]=='N': nm=b[2:]; code='N.'+nm+('2' if star else ''); fn=NEW.get(nm) or next((v for k,v in NEW.items() if nm.startswith(k)),'n_car.py'); o=None; shot=nm+('2' if star else '')
    else: code=c; fn=FN[b[0]]; o=OR[b]; shot=b[2:]
    j=J.setdefault(code,dict(script=fn,shot=shot,cam=CAM.get(c,'') if star and b[0]!='N' else '',orig=o,uses=[])); 
    if star and b[0]!='N': assert c in CAM,c
    j['uses'].append((i,x['start'],x['dur'],OFF.get((i,c),0)))
tot=0
for c,j in J.items():
    L=max(u[2] for u in j['uses']); o=j['orig']; sp=1.0
    if o: sp=min(1.0,max(MINS.get(c,.7),o/L)) if o<L else 1.0
    j['speed']=round(sp,3); need=set(); us=[]
    for i,st,d,off in j['uses']:
        n=(int(round(S[i+1]['start']*24)) if i+1<len(S) else int(round((st+d)*24)))-int(round(st*24)); r=1; f0=int(round(off/sp*24))
        if c=='C.A' and d<2 and 'O' in FN: r=2
        us.append(dict(i=i,at=int(round(st*24)),n=n,f0=f0,rate=r)); need|={f0+k*r for k in range(n)}
    j['F']=(max(need)+2) if not o else max(max(need)+1,int(o/sp*24)); j['need']=sorted(need); j['uses']=us; tot+=len(need)
json.dump(J,open(H+'/plan.json','w')); print(len(J),'scenes,',tot,'frames of',sum(u['n'] for j in J.values() for u in j['uses']),'shown')
