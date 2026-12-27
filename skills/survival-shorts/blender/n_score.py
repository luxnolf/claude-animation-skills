"""The score board between chapters: a painted sports board with plates that flip."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'n_pre.py')).read()); BLEND='office.blend'
exec(rd('air.py')); exec(cutout(rd('shaft.py'),'def world_col','WD,DP,HT=')); hide(HERO)
world_col((.35,.45,.6),.10); wd=rough('wood',(.05,.022,.010),(.12,.055,.024),1.6,.5,.25); gn=rough('board',(.010,.050,.036),(.018,.075,.054),1.2,.62,.12); wh=flat('chalk',(.86,.85,.78),.8); br=brushed('trim',(.62,.52,.32),.3); pl=flat('plate',(.80,.77,.68),.45,coat=.4); bk=flat('ink',(.015,.015,.017),.5); rd_=flat('ink1',(.03,.30,.10),.45); dk=flat('slot',(.004,.006,.006),.7)
wl=tiles('wall',(.070,.050,.042),(.115,.080,.065),.42,.13,(.05,.045,.04),.9,.5,.012,'w'); box((0,.55,1.5),(16,.2,8),wl)
W_,H_=3.5,1.86; Z0=1.5; box((0,.10,Z0),(W_,.10,H_),gn,bev=.01)
for x in(-1,1): box((x*(W_/2+.05),.06,Z0),(.12,.20,H_+.22),wd,bev=.015)
for z in(-1,1): box((0,.06,Z0+z*(H_/2+.05)),(W_+.22,.20,.12),wd,bev=.015)
for x in(-1,1):
    for z in(-1,1): cyl((x*(W_/2+.05),-.05,Z0+z*(H_/2+.05)),(x*(W_/2+.05),-.035,Z0+z*(H_/2+.05)),.022,br)
lamp((-1.6,-2.2,3.3),150,.8,(48,0,-34),(1,.86,.66)); lamp((2.2,-2.6,1.6),45,1.2,(78,0,42),(.62,.80,1)); lamp((0,-.7,3.0),40,1.6,(30,0,0),(1,.92,.8),sy=.3)
def plate(x,z,a,b,sz=.40):   # flips on its middle, a on the front and b on the back
    e=empty('pl'); e.location=(x,-.035,z); box((0,0,0),(sz*.84,.022,sz),pl,e,.012); box((x,.045,z),(sz*.94,.02,sz*1.10),dk)
    for t_,sg in((a,1),(b,-1)): text(t_,(0,-.0125*sg,0),sz*.78,rd_ if t_=='1' else bk,(90,0,0) if sg>0 else (-90,0,0),.002,par=e)
    return e
def flip_(e,f,t,ts):   # one half turn at each time, with a small bounce
    a=sum(180*(1-exp(-max(0,t-q)*11)*cos(max(0,t-q)*13)) for q in ts); e.rotation_euler=(rad(a),0,0); key(e,f,'rotation_euler')
ROWS=dict(score1=[('JUMP','0',1.55),('LIE DOWN','1',4.50)],score2=[('FIGHT','0',.45),('FREEZE','0',2.10),('WIGGLE','1',4.36)],score3=[('DOOR','0',.42),('WINDOW','1',2.00)],score4=[('LAKE','0',.34),('FOREST','1',2.00)]).get(SHOT)
if ROWS:
    text({'score1':'1  THE ELEVATOR','score2':'2  THE SAND','score3':'3  THE CAR','score4':'4  THE FALL'}[SHOT],(-W_/2+.20,.045,Z0+H_/2-.24),.20,flat('gold',(.80,.52,.10),.6),align='LEFT',ext=.002); box((0,.048,Z0+H_/2-.42),(W_-.36,.006,.012),wh); n=len(ROWS); dz=.56 if n==2 else .43; zz=[Z0-.18+dz*((n-1)/2-i) for i in range(n)]; P_=[]
    for (nm,v,q),z in zip(ROWS,zz): text(nm,(-W_/2+.24,.045,z),.34 if n==2 else .30,wh,align='LEFT',ext=.002); P_.append((plate(W_/2-.46,z,' ',v,.46 if n==2 else .37),q))
    def frame(t,f):
        k=t/T; [flip_(e,f,t,[q]) for e,q in P_]; j=sum(exp(-max(0,t-q)*9)*(t>=q) for _,q in P_); camera(f,(-.55+.75*k,-3.9+.55*k,Z0-.10+.12*k),(.02,0,Z0-.12),37,-2+3*k,.6+1.1*j,8)
else:
    text('YOUR SCORE',(0,.045,Z0+H_/2-.27),.26,wh,ext=.002); box((0,.048,Z0+H_/2-.47),(W_-.36,.006,.012),wh); P_=[]
    for i,nm in enumerate(('ELEVATOR','SAND','CAR','FALL')): x=(-1.5+i)*.84; P_.append(plate(x,Z0-.08,'?','0' if SHOT=='score' else '01'[i%2],.62)); text(nm,(x,.045,Z0-.62),.135,flat('gold%d'%i,(.80,.52,.10),.6),ext=.002)
    TS=[[4.55+.09*i] for i in range(4)] if SHOT=='score' else [[.25+.13*i] for i in range(4)]
    def frame(t,f):
        k=t/T; [flip_(e,f,t,q) for e,q in zip(P_,TS)]; camera(f,(.75-1.0*k,-4.5+.95*k,Z0-.25+.25*k),(0,0,Z0-.12),37,3-4*k,.7,8)
for f in range(-1,F+2): frame(f/FPS,f)
render(F,per)
