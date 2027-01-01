"""Brakes gone on a mountain road: yank the handbrake or shift down, 35 shots.  python brakes.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
ST=dict(A=0,B=1.22,C=2.36,D=3.66,E=4.76,F=7.2,G=9.1,H=11.14,I=12.56,J=13.86,K=15.46,L=17.24,M=19.16,N=20.84,O=22.76,P=23.88,Q=25.18,R=27.48,S=28.66,T=30.04,U=32.22,V=33.64,W=34.94,X=36.52,Y=38.36,Z=39.88,a=41.72,b=43.46,c=44.92,d=46.2,e=47.72,f=49.72,g=51.08,h=53.24,i=54.76,j=56.18,end=58.0)
_k=list(ST); FRAMES={k:round(ST[_k[i+1]]*30)-round(ST[k]*30) for i,k in enumerate(_k[:-1])}
SHOT=sys.argv[1]; BLEND='omar.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'air.py')).read())
for _f in('carstage.py','stormstage.py','trainstage.py','mountstage.py'): exec(open(os.path.join(HERE,_f)).read())
F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; after=lambda:None; CAR=(.78,.40,.010); dress((.42,.045,.035),(.07,.11,.20)); hero.parent=None; V0=24
RED=lambda:glow('redf',(.95,.02,.01),1.6); GRN=lambda:glow('grnf',(.04,.62,.16),1.5); YEL=lambda:glow('yelf',(1,.62,.03),1.6)
def setup(bends=((120,215,-78),(300,370,60)),inside=True,e=1.0,**k): golden(); R_=pass_(Path(bends),**k); C=car(CAR); return R_,C
def fright(t,f,k=.9,op=.4,ex=(0,0)): scared(f,k,op,blink(t,.9)); eyes(f,*ex)
def ccam(f,W,p,q,lens,roll=0,sh=1,fs=5): camera(f,tuple(W@V(p)),tuple(W@V(q)),lens,roll,sh,fs)   # camera fixed to the car
GRIP=dict(ra=(.045,-.20,.735),el=[(.55,.1,.3+RHZ-.2),(-.75,.25,.45+RHZ-.2)])
def hide_console(): [bpy.data.objects.remove(o) for o in list(C.e.children) if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('plast') and abs(o.location.x)<.01 and o.location.y>-.7]
def hot(C,k,F):   # glowing discs behind the wheels
    m=glow('hotd',(1,.16,.015),k); [cyl((sg*-.02,0,0),(sg*.055,0,0),.150,m,w,40) for w,sg in zip(C.wheels,(-1,1,-1,1))]; return m
if SHOT=='A':      # no brakes, smoke off the wheels, the drop beside it
    R_,C=setup(); inrig(C); cabin_(1.2); hot(C,2.6,F); wsmoke(C,F,[(x,y,.25) for x in(-.86,.86) for y in(-1.38,1.42)],12,6,(.35,1.8)); flutter(F,.008)
    def frame(t,f): k=t/T; a=92+V0*t; W=drive(C,R_,f,a,-1.6+.6*sin(t*2.2),yaw=3*sin(t*2.6)); go(drv(t,look=(-4,0,-10),tor=(-4,0,0)),f); fright(t,f,.9,1.0); ccam(f,W,(-1.25+.35*k,-4.6+1.0*k,1.38),(.16,0,.96),28,4-6*k,2.0,8)
elif SHOT=='B':    # what the driver sees
    R_,C=setup(); inrig(C); cabin_(1.5); lamp((.36,-.20,1.34),9,.3,(38,0,0),(1,.92,.80),C.e); flutter(F,.006); wh=C.sw
    def frame(t,f): k=t/T; a=68+V0*t; W=drive(C,R_,f,a,-1.8); go(drv(t),f); expr(f); wh.rotation_euler=(rad(-64),0,rad(6*sin(t*9))); key(wh,f,'rotation_euler'); ccam(f,W,(.34,-.12,1.30),(.30,-4,-.35),17,3*sin(t*3),2.2,9)
elif SHOT in 'CIXYZ': # the handbrake
    R_,C=setup(); inrig(C); cabin_(1.3); K=Controls(C); flutter(F,.006); lamp((-.38,-.35,1.15),7,.3,(20,-30,0),(1,.88,.72),C.e); ar=farrow(RED() if SHOT=='I' else GRN(),.17); ar.parent=C.e
    def frame(t,f):
        k=t/T
        if SHOT=='C': A_=4; gr=ss((t-.15)/.35)
        elif SHOT=='I': A_=4+46*ss((t-.34)/.13); gr=1
        elif SHOT=='X': A_=4+20*ss((t-.5)/1.3); gr=1
        elif SHOT=='Y': A_=24+.6*sin(t*9); gr=1
        else: A_=26-21*ss((t-1.06)/.25); gr=1
        W=drive(C,R_,f,(60 if SHOT!='Z' else 20)+V0*t,-2); q=K.hand(f,A_); h=q(.235,.055); ra=tuple(h*gr+np.array((.16,-.30,.86))*(1-gr)+np.array((.004,.055,.066))); go(drv(t,ra=ra,look=(14,0,-22 if SHOT!='I' else -10),tor=(6,0,-8),el=GRIP['el'],curl=.9),f); (pain(f,.8*ss((t-.3)/.2),.3) if SHOT=='I' else fright(t,f,.7,.15)); eyes(f,-.3,-.3)
        up=q(.30,.10); 
        if SHOT=='I': aim_arrow(ar,f,tuple(up+np.array((-.09,-.02,.02))),(0,-.15,1),1.0*ss((t-.25)/.2))
        elif SHOT=='X': aim_arrow(ar,f,tuple(up+np.array((-.09,0,-.02))),(0,-.15,1),.85*ss((t-.35)/.2))
        elif SHOT=='Z': aim_arrow(ar,f,tuple(up+np.array((-.09,-.02,.12))),(0,.10,-1),.9*ss((t-.9)/.2))
        else: aim_arrow(ar,f,(0,0,-5),(0,0,1),1e-3)
        if SHOT=='C': ccam(f,W,(-.52+.05*k,-.62+.04*k,1.10),(.06,-.14,.72),24,-4+6*k,1.3,3.5)
        elif SHOT=='I': ccam(f,W,(-.50+.03*k,-.60,1.02),(.08,-.16,.80),23,5-8*k,1.4+3*exp(-abs(t-.45)*7),3.5)
        elif SHOT=='X': ccam(f,W,(-.56+.06*k,-.52+.03*k,1.00),(.05,-.15,.76),25,-3+5*k,.9,3.5)
        elif SHOT=='Y': ccam(f,W,(-.20+.03*k,-.60+.05*k,.92),(.01,-.20,.76),34,3-5*k,.6,2.4)
        else: ccam(f,W,(-.52+.05*k,-.60,1.04),(.06,-.15,.76),25,4-6*k,1.1,3.5)
elif SHOT in 'DR': # the gear stick
    R_,C=setup(); inrig(C); cabin_(1.3); K=Controls(C); flutter(F,.006); lamp((-.38,-.55,1.20),7,.3,(20,-30,0),(1,.88,.72),C.e); ar=farrow(GRN(),.20); ar.parent=C.e
    def frame(t,f):
        k=t/T; W=drive(C,R_,f,50+V0*t,-2); gr=ss((t-.10)/.25) if SHOT=='D' else 1; y_=-14+28*ss((t-.45)/.16) if SHOT=='D' else -14+28*ss((t-.34)/.16); K.gear(f,0,y_); kn=np.array((0,-.40+.19*sin(rad(y_)),.55+.19*cos(rad(y_)))); ra=tuple(kn*gr+np.array((.16,-.28,.90))*(1-gr)+np.array((.006,.075,.050))); K.pedal(f,'clutch',16); go(drv(t,ra=ra,look=(12,0,-18),tor=(5,0,-6),el=GRIP['el'],curl=.9),f); fright(t,f,.6,.12,(-.3,-.3)); aim_arrow(ar,f,(-.07,-.50,.86),(0,1,-.1),.9*ss((t-.25)/.2)); ccam(f,W,(-.60+.05*k,-.50+.03*k,1.12),(.07,-.34,.76),21,4-7*k,1.2,3.5)
elif SHOT in 'EVi': # the pedal sinks
    R_,C=setup(trees=False); inrig(C); cabin_(.6); K=Controls(C); hide_console(); [setattr(o,'hide_render',True) for o in K.P['gas'].children]; lamp((-.10,-.50,.95),22,.25,(30,-35,0),(1,.90,.76),C.e); lamp((.30,-.25,.78),7,.15,(40,0,0),(.75,.88,1),C.e); ar=farrow(RED() if SHOT!='V' else GRN(),.16); ar.parent=C.e; box((.36,-.965,.60),(.80,.02,.52),rough('fw',(.035,.035,.04),(.06,.06,.065),30,1,.3),C.e)
    def frame(t,f):
        k=t/T; q=(ss((t-.35)/.20)*.38+.62*ss((t-1.25)/.45)) if SHOT=='E' else (.5-.5*cos(t*2*pi/.48)) if SHOT=='V' else ss((t-.05)/.2)*(.90+.10*sin(t*11)); K.pedal(f,'brake',24*q); K.pedal(f,'gas',0); K.pedal(f,'clutch',0); A_=rad(24*q); py,pz=-.80+.066*cos(A_)-.29*sin(A_),.80-.29*cos(A_)-.066*sin(A_); W=drive(C,R_,f,40+V0*t,-2); go(drv(t,rf=(.335,py+.185,pz-.055),rt=(0,-.8,.42),look=(20,0,0)),f); expr(f); aim_arrow(ar,f,(.25,py+.16,pz+.15),(0,-1,-.25),1.0*ss((t-.5)/.2) if SHOT=='E' else .8*q if SHOT=='V' else 0); ccam(f,W,(-.33+.05*k,-.46-.02*k,.74),(.335,-.67,.50),23,-4+6*k,1.2,4)
elif SHOT=='F':    # from above: it only goes down
    R_,C=setup(); inrig(C); YL=YEL(); ar=[garrow(YL,6,2.0) for _ in range(5)]; hot(C,2.6,F); wsmoke(C,F,[(x,1.42,.25) for x in(-.86,.86)],13,6,(.4,1.9)); C.ws.hide_render=False
    def frame(t,f):
        k=t/T; a=70+V0*t; W=drive(C,R_,f,a,-2); go(drv(t),f); expr(f)
        for i,o in enumerate(ar): b=92+13*i+5*((t*1.3)%1)*0; p=R_.at(b,-2,.10); lay(o,f,tuple(p),180-R_.head(b),.9*ss((t-.25-.13*i)/.2)); o.rotation_euler=(rad(0),0,rad(R_.head(b)+180)); key(o,f,'rotation_euler')
        c=R_.at(50+24*k,11,17-2*k); camera(f,tuple(c),tuple(R_.at(92+22*k,-2,0)),23,-6+7*k,1.2,11)
elif SHOT=='G':    # the needle climbs
    world_col((.010,.012,.016),.6); hide(HERO); bk=flat('dbk',(.008,.009,.011),.5); wt=glow('dwt',(.95,.95,.92),1.4); rd_=glow('drd',(1,.05,.02),3.0); rr=glow('drr',(.95,.03,.01),1.8); bz=flat('dbz',(.10,.105,.11),.3,.8); bpy.ops.mesh.primitive_cylinder_add(radius=1.06,depth=.08,location=(0,.06,1),rotation=(pi/2,0,0),vertices=96); bpy.context.object.data.materials.append(bk); bpy.ops.mesh.primitive_torus_add(major_radius=1.07,minor_radius=.05,location=(0,0,1),rotation=(pi/2,0,0),major_segments=96); bpy.context.object.data.materials.append(bz); bpy.ops.object.shade_smooth(); an=lambda v:rad(225-270*v/120)
    for v in range(0,125,5): a=an(v); L_=.14 if v%20==0 else .07; m_=rr if v>=80 else wt; o=box((.94*cos(a)-L_/2*cos(a),0,1+(.94-L_/2)*sin(a)),(L_,.012,.022 if v%20==0 else .012),m_); o.rotation_euler=(0,-a,0)
    for v in range(0,125,20): a=an(v); text((.66*cos(a),0,1+.66*sin(a)-.055),str(v),.17,rr if v>=80 else wt)
    text((0,0,.46),'mph',.12,wt); N_=empty('ndl'); N_.location=(0,-.05,1); mesh('nd',[(-.16,0,-.030),(.84,0,-.006),(.84,0,.006),(-.16,0,.030)],[(0,1,2,3)],rd_,N_); cyl((0,-.04,1),(0,.0,1),.10,rd_,None,40)
    lamp((-1.5,-3,3),60,1.5,(50,0,-28),(1,.9,.75)); w1=flat('gls',(.014,.014,.015),.4); bpy.ops.mesh.primitive_torus_add(major_radius=2.2,minor_radius=.15,location=(0,-1.0,.55),rotation=(rad(78),0,0),major_segments=90); bpy.context.object.data.materials.append(w1); bpy.ops.object.shade_smooth(); box((0,.12,1),(6,.02,8),rough('dsh',(.018,.019,.022),(.03,.031,.035),9,.8,.4))
    sp_=Path(); 
    def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,-60)); expr(f); v=48+46*ss((t-.05)/(T-.1)*.96)+1.0*sin(t*23); N_.rotation_euler=(0,-an(v),0); key(N_,f,'rotation_euler'); camera(f,(.30-.5*k,-4.3+.9*k,1.1),(0,0,1.0),42,-5+8*k,1.5+1.2*k,7)
elif SHOT=='H':    # and here comes a curve
    R_,C=setup(); inrig(C); hot(C,2.6,F); wsmoke(C,F,[(x,1.42,.25) for x in(-.86,.86)],13,6,(.4,1.9)); [signpost(R_.at(a,RAIL+.7,0),R_.head(a)+180*0+(160 if i%1 else 180),'chev',1.25) for i,a in enumerate(range(138,200,8))]; signpost(R_.at(104,-5.6,0),180,'curve',1.15)
    def frame(t,f): k=t/T; a=82+V0*t; W=drive(C,R_,f,a,-2+.5*k,yaw=2*sin(t*3)); go(drv(t),f); expr(f); ccam(f,W,(.9-.5*k,6.6-.9*k,2.25),(.25,-9,.55),25,4-7*k,2.0,11)
elif SHOT=='J':    # a back wheel stops dead
    R_,C=setup(); inrig(C); expr(0); TE=.30; wsmoke(C,F,[(.86,1.42,.10)],18,5,(.35,2.0),.8,(.80,.80,.82),.6,lambda t:ss((t-TE)/.15)); mk=flat('skd',(.012,.012,.013),.9); ar=farrow(RED(),.55); ar.parent=C.e
    sk=[mesh('sk',[(0,0,0),(0,0,0),(0,0,0),(0,0,0)],[(0,1,2,3)],mk) for _ in range(1)]; sp0=[0]
    def frame(t,f):
        k=t/T; a=40+20*t; aa=40+20*min(t,TE); W=drive(C,R_,f,a,-2,yaw=-6*ss((t-TE)/1.0),spin=-aa/.33); go(drv(t),f); expr(f); aim_arrow(ar,f,(1.35,1.42,1.18-.06*sin(t*9)),(-.25,0,-1),.85*ss((t-TE-.15)/.2)); ccam(f,W,(3.1-.25*k,2.9-.4*k,.62),(.80,1.15,.48),30,-4+6*k,1.6+2*exp(-abs(t-TE)*6),6)
        if f==0: 0
    after=lambda:None
elif SHOT=='K':    # sideways, toward the rail
    R_,C=setup(); inrig(C); cabin_(1.1); wsmoke(C,F,[(x,y,.15) for x in(-.86,.86) for y in(-1.38,1.42)],12,4,(.5,2.5),.8,(.80,.80,.82),.5); [signpost(R_.at(a,RAIL+.7,0),R_.head(a)+180,'chev',1.25) for a in range(140,206,9)]; ar=farrow(RED(),1.3); mk=flat('skd',(.012,.012,.013),.9)
    U_=lambda t:-1.5+3.9*ss(t/(T+.5)); YW=lambda t:-72*ss((t+.15)/1.25); SA=lambda t:128+21*t-3.2*t*t
    def frame(t,f):
        k=t/T; W=drive(C,R_,f,SA(t),U_(t),yaw=YW(t),spin=-3); go(drv(t,look=(0,0,38*ss(t/.5)),tor=(0,0,8)),f); pain(f,.8,.6); eyes(f,.3,0); p=R_.at(SA(t)+2.0,U_(t)+1.2,2.5+.1*sin(t*8)); d=R_.at(SA(t)+3,U_(t)+4)-R_.at(SA(t)+3,U_(t)); d[2]=-.2; aim_arrow(ar,f,tuple(p),tuple(d),.95*ss((t-.25)/.2)); camera(f,tuple(R_.at(SA(t)+11.5-2.0*k,1.6,1.35)),tuple(R_.at(SA(t),U_(t)*.8,1.0)),24,-6+9*k,2.2,9)
    for u0 in(-.75,.75):
        ts=np.linspace(-.4,T,60); P=[]; 
        for t_ in ts: h=rad(R_.head(SA(t_))+YW(t_)); c=R_.at(SA(t_),U_(t_),.02); q=c+np.array((cos(h)*u0-sin(h)*1.42,sin(h)*u0+cos(h)*1.42,0)); P.append(q)
        P=np.array(P); D_=np.gradient(P,axis=0); N_=np.stack([-D_[:,1],D_[:,0],0*D_[:,0]],1); N_/=np.linalg.norm(N_,axis=1)[:,None]+1e-9; 
        for i in range(59):
            o=mesh('sk',[P[i]-N_[i]*.09,P[i+1]-N_[i+1]*.09,P[i+1]+N_[i+1]*.09,P[i]+N_[i]*.09],[(0,1,2,3)],mk)
            for f in range(-1,F+2): o.hide_render=bool(ts[i+1]>f/FPS); o.keyframe_insert('hide_render',frame=f)
elif SHOT in 'LMh': # the disc behind the wheel glows; or stays cool
    R_,C=setup(trees=SHOT!='L'); inrig(C); expr(0); ws=C.wheels[1]; COOL=SHOT=='h'; C.tl['e']=1
    if SHOT!='M':
        for o in list(ws.children):
            if o.type=='MESH' and o.data.materials and o.data.materials[0].name.split('.')[0] in('blk','chrome') : o.hide_render=False
        m=glow('hotd',(1,.15,.012),0); dm,t_,n_,p_=nodes('rdisc'); p_.inputs['Base Color'].default_value=(.45,.46,.48,1); p_.inputs['Metallic'].default_value=.9; p_.inputs['Roughness'].default_value=.3; p_.inputs['Emission Color'].default_value=(1,.14,.012,1) if not COOL else (.10,.50,1,1); [bpy.data.objects.remove(o) for o in list(ws.children) if o.type=='MESH' and o.data.materials and o.data.materials[0].name.split('.')[0]=='blk']; cyl((-.05,0,0),(.0,0,0),.175,dm,ws,64); [cyl((.0,.13*cos(a),.13*sin(a)),(.002,.13*cos(a),.13*sin(a)),.008,C.blk,ws,10) for a in np.linspace(0,2*pi,19)[:-1]]; cyl((-.12,0,0),(-.06,0,0),.20,C.blk,ws,40); gl_=lamp((1.05,-1.38,.36),0,.12,(0,90,0),(1,.25,.04) if not COOL else (.2,.55,1),C.e,kind='POINT')
    else: hot(C,3.0,F)
    if SHOT=='M': PB(C.tl).inputs['Emission Strength'].default_value=9
    if not COOL: wsmoke(C,F,[(.86,-1.38,.30)] if SHOT=='L' else [(x,y,.25) for x in(-.86,.86) for y in(-1.38,1.42)],9,7 if SHOT=='L' else 8,(.12,.75) if SHOT=='L' else (.3,1.5),.8,(.62,.62,.64),.40)
    def frame(t,f):
        k=t/T; a=(40 if SHOT=='L' else 60)+(V0 if not COOL else 13)*t; W=drive(C,R_,f,a,-2); go(drv(t),f); expr(f)
        if SHOT!='M': h=(.3+2.4*ss((t-.1)/1.0)) if not COOL else .55; q=PB(dm).inputs['Emission Strength']; q.default_value=h; q.keyframe_insert('default_value',frame=f); gl_.data.energy=2.2*h*(1 if not COOL else 1.0); gl_.data.keyframe_insert('energy',frame=f); ccam(f,W,(2.7-.45*k,-3.0+.35*k,.55),(.82,-1.30,.38),36,-4+6*k,1.2,5)
        else: ccam(f,W,(1.9-.4*k,6.6-.7*k,1.35),(-.75,-2,.55),28,4-6*k,1.6,9)
elif SHOT in 'NOPQW': # inside the brake line
    lab(); hide(HERO); H=Hydra(F,90 if SHOT!='W' else 46); ar=farrow(YEL(),.75); ng=[farrow(RED(),.55) for _ in range(2)]; heatl=lamp((.2,-1.2,-1.4),0,.5,(0,0,0),(1,.25,.05),kind='POINT')
    def frame(t,f):
        k=t/T; put(stand(0)[0],f,(0,0,-60)); expr(f); sp=-16*t; push=0;cl=0;he=1;bu=1
        if SHOT=='N': bu=1.0*ss((t-.25)/1.3); he=1.1; camera(f,(4.3-.5*k,-8.8+1.3*k,.5),(-.15,0,-.10),33,-3+5*k,.8,11); push=.20; cl=1
        elif SHOT=='O': camera(f,(.9-.5*k,-3.7+.5*k,1.95),(.20,0,1.5),34,4-6*k,.8,7); push=.15; cl=.0
        elif SHOT=='P': push=.10+.72*ss((t-.25)/.55); camera(f,(.5+.2*k,-5.0+.3*k,1.9),(-.30,0,1.62),31,-3+5*k,.8,8)
        elif SHOT=='Q': push=.08+.74*(ss((t-.12)/.3)-ss((t-.85)/.25)+ss((t-1.15)/.3)); camera(f,(3.3+.3*k,-7.5+.6*k,.40),(-.30,0,.0),31,3-5*k,.8,11)
        else: c=.5-.5*cos(t*2*pi/.48); push=.06+.56*c; cl=ss(t/.7)*c*.98; he=.6; bu=.8; camera(f,(3.3+.3*k,-7.5+.6*k,.40),(-.30,0,.0),31,-3+5*k,.8,11)
        H.set(f,push,cl,sp,he,bu); q=ss((t-.12)/.2) if SHOT in 'PQ' else 0; aim_arrow(ar,f,(-3.0+1.0*push if SHOT!='P' else -1.25+.95*push,-.4,1.55 if SHOT!='P' else 2.25),(1,0,0),.9*q); [aim_arrow(o,f,(sg*1.28 if sg<0 else 1.0,-.9,-1.28),(-sg,0,0),0) for o,sg in zip(ng,(-1,1))]; heatl.data.energy=30*he; heatl.data.keyframe_insert('energy',frame=f)
elif SHOT=='S':    # one gear at a time: the gate
    world_col((.02,.024,.030),.8); hide(HERO); pl=flat('gpl',(.050,.054,.062),.35,.6); ln=glow('gln',(.92,.93,.95),1.0); gn=glow('ggn',(.06,.95,.25),2.2); bk=flat('gbk',(.014,.014,.015),.5); al=flat('gal',(.62,.63,.66),.22,1); soft_((0,0,-.05),(2.4,2.7,.1),pl,None,.12); [box((x,0,.004),(.045,1.3,.012),ln) for x in(-.62,0,.62)]; box((0,0,.004),(1.285,.045,.012),ln); N={1:(-.62,.65),2:(-.62,-.65),3:(0,.65),4:(0,-.65),5:(.62,.65)}; TX={k:(text((x,y+(.24 if y>0 else -.24)-.10,.012),str(k),.30,ln,None,(0,0,0)),text((x,y+(.24 if y>0 else -.24)-.10,.016),str(k),.34,gn,None,(0,0,0))) for k,(x,y) in N.items()}; text((.62,-.65-.24-.10,.012),'R',.30,ln,None,(0,0,0)); K_=empty('kn'); cyl((0,0,0),(0,0,.75),.06,al,K_,24); bpy.ops.mesh.primitive_uv_sphere_add(radius=.24,location=(0,0,.85),segments=40,ring_count=24); o=bpy.context.object; o.data.materials.append(bk); o.parent=K_; bpy.ops.object.shade_smooth(); lamp((-2,-2.5,4),170,1.5,(38,0,-35),(1,.93,.84)); lamp((2.5,1,3),90,1.5,(40,0,110),(.7,.85,1))
    PT=[(0,(0,-.65)),(.22,(0,-.65)),(.38,(0,.65)),(.66,(0,.65)),(.74,(0,0)),(.82,(-.62,0)),(.92,(-.62,-.65)),(9,(-.62,-.65))]
    def frame(t,f):
        k=t/T; put(stand(0)[0],f,(0,0,-60)); expr(f); i=max(j for j,q in enumerate(PT) if q[0]<=max(t,0)); a,b=PT[i],PT[i+1]; u=ss((max(t,0)-a[0])/(b[0]-a[0])); p=np.array(a[1])*(1-u)+np.array(b[1])*u; K_.location=(p[0],p[1],0); K_.rotation_euler=(rad(-9*p[1]),rad(9*p[0]),0); key(K_,f,'location','rotation_euler'); g=4 if t<.34 else 3 if t<.88 else 2
        for n_,(o1,o2) in TX.items():
            for o,h in((o1,n_==g),(o2,n_!=g)): o.hide_render=h; o.keyframe_insert('hide_render',frame=f)
        camera(f,(.25-.35*k,-2.5+.2*k,4.9-.3*k),(-.05,.05,.1),38,-4+7*k,1,9)
elif SHOT=='T':    # the engine holds it back
    R_,C=setup(inside=False); hide(HERO); ghost(C); gm=glow('eng',(.05,.95,.30),1.8); gd_=glow('eng2',(.02,.45,.15),1.0); al=flat('eal',(.40,.42,.44),.3,.9); box((0,-1.45,.62),(.52,.70,.34),gd_,C.e,.03); ps=[]; 
    for i in range(4): o=cyl((0,-1.72+.18*i,0),(0,-1.72+.18*i,.12),.072,gm,C.e,20); ps.append(o)
    cyl((0,-1.1,.52),(0,-.55,.48),.15,gd_,C.e,28); tube([(0,-.6,.47),(0,.5,.40),(0,1.42,.34)],.045,gm,C.e); cyl((-.72,1.42,.33),(.72,1.42,.33),.035,gm,C.e); ar=[farrow(GRN(),1.15) for _ in range(3)]; [setattr(o,'parent',C.e) for o in ar]; zs=[o.location.copy() for o in ps]
    def frame(t,f):
        k=t/T; W=drive(C,R_,f,46+17*t-1.8*t*t,-2); put(stand(0)[0],f,(0,0,-60)); expr(f)
        for i,o in enumerate(ps): o.location=zs[i]+V((0,0,.80+.07*sin(t*17+i*pi/2*(1 if i<2 else 3)))) ; key(o,f)
        for i,o in enumerate(ar): u=(t*.75+i/3)%1; aim_arrow(o,f,(1.45,-1.9+3.2*u,.85),(0,1,0),1.0*ss(u*6)*ss((1-u)*6)*ss((t-.15)/.25))
        ccam(f,W,(6.4-.4*k,-1.9+.6*k,2.1),(.35,-.28,.55),26,-4+6*k,1.1,8)
elif SHOT=='U':    # a warning lamp: no antilock brakes
    world_col((.008,.010,.013),.6); hide(HERO); rough('dsh',(.018,.019,.022),(.03,.031,.035),9,.8,.4); box((0,.12,1),(8,.02,8),bpy.data.materials['dsh']); am=glow('abs',(1,.48,.02),2.4); rd_=glow('abx',(1,.03,.01),2.0); E=empty('lmp'); E.location=(0,0,1); bpy.ops.mesh.primitive_torus_add(major_radius=.52,minor_radius=.045,rotation=(pi/2,0,0),major_segments=80); o=bpy.context.object; o.data.materials.append(am); o.parent=E; text((0,-.26,-.115),'ABS',.36,am,E); [tube([(sg*(.74*cos(a)),0,.74*sin(a)) for a in np.linspace(-.75,.75,20)],.045,am,E,40) for sg in(-1,1)]; x1,x2=Cable(.060,rd_,20,10),Cable(.060,rd_,20,10); bpy.ops.mesh.primitive_torus_add(major_radius=2.3,minor_radius=.16,location=(0,-1.0,.4),rotation=(rad(78),0,0),major_segments=90); bpy.context.object.data.materials.append(flat('gls',(.014,.014,.015),.4)); bpy.ops.object.shade_smooth(); lamp((-1.5,-3,3),55,1.5,(50,0,-28),(1,.9,.75)); lamp((0,-.9,1),10,.4,(90,0,0),(1,.55,.10))
    def frame(t,f):
        k=t/T; put(stand(0)[0],f,(0,0,-60)); expr(f)
        for c,te,p0,p1 in((x1,.30,(-.72,1.62),(.72,.38)),(x2,.50,(.72,1.62),(-.72,.38))): u=ss((t-te)/.16); c.set([(p0[0],-.16,p0[1]),(p0[0]+(p1[0]-p0[0])*u,-.16,p0[1]+(p1[1]-p0[1])*u)] if u>.02 else [(0,0,-60),(0,0,-60.01)])
        camera(f,(.3-.45*k,-4.6+.8*k,1.1),(0,0,1.0),44,4-7*k,1.2,7)
elif SHOT in 'ab': # the key, and the wheel that locks
    if SHOT=='a':
        world_col((.016,.018,.022),.7); hide(HERO); rough('dsh',(.030,.032,.037),(.050,.053,.060),14,.7,.4); box((0,.12,1),(9,.02,9),bpy.data.materials['dsh']); bz=flat('kbz',(.20,.21,.23),.28,.9); bk=flat('ibk',(.016,.016,.018),.38); ch=flat('ich',(.62,.63,.66),.2,1); cyl((0,-.10,1),(0,.12,1),.62,bk,None,80); bpy.ops.mesh.primitive_torus_add(major_radius=.62,minor_radius=.045,location=(0,-.10,1),rotation=(pi/2,0,0),major_segments=90); bpy.context.object.data.materials.append(bz); bpy.ops.object.shade_smooth(); wt=glow('kwt',(.95,.95,.92),1.2); rd_=glow('krd',(1,.03,.015),1.7); KY_=empty('key'); KY_.location=(0,-.10,1); cyl((0,-.06,0),(0,.02,0),.30,ch,KY_,56); box((0,-.16,0),(.045,.22,.30),ch,KY_,.01); soft_((0,-.52,0),(.15,.52,.56),bk,KY_,.06); tube([(0,-.80,-.14),(0,-.92,-.20),(0,-.86,-.30)],.03,ch,KY_,20)
        PO=[('LOCK',52,wt,.25),('ACC',4,wt,.13),('ON',-44,wt,.15)]
        for q,a,mt,z_ in PO: a=rad(a); text((-(1.08 if q=='LOCK' else .95)*sin(a),-.24 if q=='LOCK' else 0,1+(1.06 if q=='LOCK' else .90)*cos(a)-.05),q,z_,mt); o=box((-.53*sin(a),-.16,1+.53*cos(a)),(.03,.02,.10),mt); o.rotation_euler=(0,-a,0)
        ar=farrow(rd_,.30); ac=Cable(.030,rd_,40,10); x1,x2=Cable(.045,rd_,16,10),Cable(.045,rd_,16,10); lamp((-2,-3,3.4),330,1.4,(48,0,-34),(1,.90,.78)); lamp((2.4,-2,1),150,1.2,(85,0,50),(.7,.85,1))
    else: R_,C=setup(); inrig(C); cabin_(1.3); flutter(F,.006)
    def frame(t,f):
        k=t/T
        if SHOT=='a':
            put(stand(0)[0],f,(0,0,-60)); expr(f); KY_.rotation_euler=(0,rad(44-7*ss((t-.25)/.3)+1.5*sin(t*8)),0); key(KY_,f,'rotation_euler'); u=ss((t-.25)/.45); A_=[rad(-30+74*u*q) for q in np.linspace(0,1,20)]; P=[(-.74*sin(a),-.20,1+.74*cos(a)) for a in A_]; ac.set(P if u>.05 else [(0,0,-60),(0,0,-60.01)]); a=A_[-1]; aim_arrow(ar,f,(-.74*sin(a),-.20,1+.74*cos(a)),(-cos(a),0,-sin(a)),u); c=np.array((-1.08*sin(rad(52)),-.12,1+1.06*cos(rad(52))+.04))
            for cb,te,d in((x1,.85,1),(x2,1.02,-1)): v=ss((t-te)/.14); p0=c+np.array((-.40,0,.27*d)); p1=c+np.array((.40,0,-.27*d)); cb.set([tuple(p0),tuple(p0+(p1-p0)*v)] if v>.02 else [(0,0,-60),(0,0,-60.01)])
            camera(f,(.35-.5*k,-4.9+.5*k,1.25),(-.22,0,1.05),35,-3+5*k,.9,8)
        else: W=drive(C,R_,f,98+V0*t,-2); j_=sin(t*16); wr=6*ss(t/.2)+1.2*j_; C.sw.rotation_euler=(rad(-64),0,rad(wr)); key(C.sw,f,'rotation_euler'); go(drv(t,tor=(6,10+3*j_,6),look=(2,8,-4),lean=(2,3,0)),f); pain(f,.85,.5); eyes(f,0,0); ccam(f,W,(.16+.06*k,-.84,1.28),(.38,0,1.02),18,5-8*k,1.8,3.6)
elif SHOT in 'cdef': # the gravel ramp
    golden(40,(56,0,38),4.0); rampland(); TK=lorry(); YT={'c':lambda t:-60,'d':lambda t:34-21*t,'e':lambda t:-14-13*t+2.2*t*t,'f':lambda t:-47-7.0*(1-exp(-2.6*t))}[SHOT]; hide(HERO); sg_=signpost((6.3,8,GR*8-.1),180,'steep',1.25) if SHOT in 'cd' else None; sink=lambda y:-.30*ss((-y-6)/12)
    zt=lambda y:(GR*y if y>0 else UP*-y)+.06
    if SHOT=='c': ga=[garrow(YEL(),6.5,2.6) for _ in range(3)]
    bpy.context.view_layer.update()
    if SHOT=='e':   # the near row of posts would pass right in front of the lens
        for o in bpy.data.objects:
            if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0]=='rpo' and max((o.matrix_world@__import__('mathutils').Vector(v)).x for v in o.bound_box)>4.5: o.hide_render=True
    if SHOT=='d':   # the camera starts right on top of one of the left posts
        for o in bpy.data.objects:
            if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0]=='rpo' and max((o.matrix_world@__import__('mathutils').Vector(v)).x for v in o.bound_box)<0: o.hide_render=True; print('hid',o.name)
    if SHOT in 'ef':
        wy=(-5.55,-1.9,-.8,6.3,7.4); pebbles(F,lambda te,i:np.array(((1 if i%2 else -1)*1.1+.4,YT(max(0,te))+wy[i%5]+.3,zt(YT(max(0,te))+wy[i%5])+.05)),620 if SHOT=='e' else 170,4.6 if SHOT=='e' else 2.2,life=.6,size=(.03,.095),drift=(0,-10.5 if SHOT=='e' else 0,0)); gv=bpy.data.materials['gravel']
        wsm=[(x*1.15,y+.3,.72) for x in(-1,1) for y in wy]; _E=Car(); _E.e=TK.e; wsmoke(_E,F,wsm,6,5,(.45,2.4),.9,(.60,.54,.46),.42,(lambda t:1) if SHOT=='e' else (lambda t:max(0,1-t/.9)))
    def frame(t,f):
        k=t/T; put(stand(0)[0],f,(0,0,-60)); expr(f); y=YT(t); y1,y2=y-5.5,y+6.8; z1,z2=zt(y1)+sink(y1),zt(y2)+sink(y2); pt_=math.degrees(math.atan2(z2-z1,y2-y1)); TK.e.rotation_mode='ZYX'; TK.e.location=(.4,y,(z1+z2)/2-.0+.02*sin(t*31)*(SHOT!='f')) if SHOT!='c' else (0,0,-90); TK.e.rotation_euler=(rad(pt_),rad(.6*sin(t*13)*(SHOT!='f')),0); key(TK.e,f,'location','rotation_euler'); [(setattr(w,'rotation_euler',(y/.52,0,0)),key(w,f,'rotation_euler')) for w in TK.wheels]
        if SHOT=='c':
            for i,o in enumerate(ga): y_=-9-9*i; lay(o,f,(.4,y_,zt(y_)+.30),180,1.0*ss((t-.25-.12*i)/.2)); o.rotation_euler=(math.atan(UP),0,pi); key(o,f,'rotation_euler')
            camera(f,(1.2-.6*k,22-3*k,6.2),(-.6,-24,2.2),25,-3+5*k,1,11)
        elif SHOT=='d': camera(f,(-3.9+.6*k,-9+1.0*k,1.9),(.6,y-4,2.1+.0*y+max(0,zt(y)-.5)*.55),25,4-7*k,1.5+1.5*k,11)
        elif SHOT=='e': camera(f,(5.0-.3*k,y-4.6+.7*k,zt(y-4)+.85),(1.25,y-5.35+.7*k,zt(y-5.5)+.50),25,-5+7*k,2.0,7)
        else: camera(f,(7.4-.6*k,-64.5+1.5*k,zt(-60)+1.15),(.7,-50.5,zt(-50)+.85),27,3-5*k,1,11)
elif SHOT=='g':    # next time: before the hill
    R_,C=setup(bends=((60,150,-50),)); inrig(C); cabin_(1.1); signpost(R_.at(30,-5.7,0),180,'steep',1.3); ga=farrow(GRN(),1.1)
    def frame(t,f): k=t/T; a=-3+12*t; W=drive(C,R_,f,a,-2); go(drv(t,look=(0,0,-6+10*sin(t*1.5))),f); smile(f,.25,0,blink(t,.7)); eyes(f,0,0); aim_arrow(ga,f,tuple(R_.at(30,-5.7,5.6-.15*abs(sin(t*6)))),(0,0,-1),1.5*ss((t-.4)/.2)); camera(f,tuple(R_.at(a+7.5-1.2*k,2.4,1.45)),tuple(R_.at(a+.4,-2.2,1.0)),25,-3+5*k,1,8) if 0 else camera(f,tuple(R_.at(a-7.9+.9*k,-.6,2.25)),tuple(R_.at(a+12,-2.9,1.45)),25,-3+5*k,1,10)
elif SHOT=='j':    # yank, or shift?
    R_,C=setup(); inrig(C); cabin_(1.3); K=Controls(C); flutter(F,.006); lamp((-.38,-.55,1.20),7,.3,(20,-30,0),(1,.88,.72),C.e); yl=[farrow(YEL(),.19) for _ in range(2)]; [setattr(o,'parent',C.e) for o in yl]
    def frame(t,f): k=t/T; W=drive(C,R_,f,84+V0*t,-2); K.hand(f,4); K.gear(f,0,8); go(drv(t,ra=(.10+.01*sin(t*13),-.28+.07*sin(t*5),.95),look=(4,0,-14),tor=(6,0,-6),el=GRIP['el'],curl=.35),f); fright(t,f,.98,.95); aim_arrow(yl[0],f,(-.02,-.22,.93-.02*abs(sin(t*7))),(0,0,-1),.95*ss((t-.04)/.18)); aim_arrow(yl[1],f,(-.02,-.43,1.0-.02*abs(sin(t*7))),(0,0,-1),.95*ss((t-.60)/.18)); ccam(f,W,(-.64+.05*k,-.60+.03*k,1.20),(.08,-.24,.86),18,-4+6*k,1.5,4)
s.cycles.transparent_max_bounces=32
for f in range(-1,F+2): frame(f/FPS,f)
after(); render(F,(lambda t,f:(per(t,f),frame(t,f))) if SHOT in 'a' else per)   # threads and arcs are bare meshes, not keyed: redraw them for every rendered frame
