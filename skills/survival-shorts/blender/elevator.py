"""Falling elevator, 26 shots, A..Z.  python elevator.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
FRAMES=dict(A=40,B=56,C=72,D=48,E=50,F=50,G=66,H=75,I=84,J=87,K=69,L=84,M=62,N=63,O=72,P=55,Q=69,R=54,S=52,T=84,U=59,V=63,W=61,X=105,Y=83,Z=52)
SHOT=sys.argv[1]; BLEND='betty.blend' if SHOT in 'RSTUV' else 'office.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'air.py')).read()); exec(open(os.path.join(HERE,'shaft.py')).read()); F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS
go=lambda pm,f:put(pm[0],f,pm[1]); INSIDE=lambda:(ghost(C,'front'),world_col((.55,.65,.8),.10))+(() if SHOT in 'CILUX' else (box((0,0,-.70 if SHOT=='O' else -.16),(14,14,.1),flat('void',(.004,.004,.005),1)),box((0,6,-3),(14,.1,6),bpy.data.materials['void']),*[box((x*4.32,.1,1),(6,.1,14),bpy.data.materials['void']) for x in((-1,1) if WIDE else ())]))
def soft(e=1): lamp((-.62,-.80,1.95),20*e**.5,.45,(58,0,-32),(1,.93,.85)); lamp((.85,-.78,1.15),9*e**.5,.45,(82,0,48),(.60,.78,1)); lamp((0,-3.2,1.9),40*e,1.6,(72,0,0),(1,.95,.9))   # camera-side light for the cutaway shots
def shaftlight(F,v=0,e=1):   # what the passing floor lamps throw on the car
    for x,y,k in((-1.45,-1.1,1),(1.45,-1.2,.6),(-.9,1.15,.7)):
        l=lamp((x,y,HT+1.9),70*e*k,.7,(0,0,0),(1,.78,.50))
        for f in range(-1,F+2): l.data.energy=70*e*k*(1 if v==0 else .35+.65*(.5+.5*sin(2*pi*(v*f/FPS)/FL))**2); l.data.keyframe_insert('energy',frame=f)
def bend(p0,L,az,fn,n=40,up=1):   # a loose cable: fn(u) = how far it leans from straight, radians
    P=[np.array(p0,float)]; a=np.array((cos(az),sin(az),0)); b=np.array((-sin(az),cos(az),0))
    for i in range(n): u=(i+.5)/n; th=fn(u); tw=.5*sin(u*7+az); P.append(P[-1]+L/n*(np.array((0,0,up*cos(th)))+sin(th)*(a*cos(tw)+b*sin(tw))))
    return np.array(P)
CX=[(-.30,-.10),(-.15,.10),(0,-.10),(.15,.10),(.30,-.10),(0,.12)]
def loose(CB,t,z0,L=2.6,k=1):   # the car's end of the cut cables, thrashing upward as it drops
    for i,(c,(x,y)) in enumerate(zip(CB,CX)): c.set(bend((x,y,z0),L*(.8+.12*i),i*2.4,lambda u:k*(1.5*u**1.2*sin(t*9+i*1.9-u*5)+.7*u*sin(t*5.3+i))))
if SHOT in 'ABCDEFGHIJKLMNOWXYZ': C=cabin()
if SHOT in 'RSTU': C=cabin(True)
if SHOT=='A':      # the cable goes
    world_col((.5,.6,.8),.05); shaft(-3,5); shaftlight(F,0,1.6); lamp((1.3,-1.1,HT+3.4),130,.6,(25,30,0),(.75,.86,1)); w_=wire(3); LO=[Cable(.017,w_) for _ in CX]; UP=[Cable(.017,w_) for _ in CX]; TS=[.62,.30,.46,.22,.54,.38]; ZB=HT+1.42
    sparks([(q,(CX[i][0],CX[i][1],ZB),70,2.6,(0,0,.6),.02) for i,q in enumerate(TS)],F)
    for f in range(-1,F+2): t=f/FPS; C.e.location=(0,0,-4.4*max(0,t-.62)**2+.012*sin(t*60)*(t>.2)); key(C.e,f)
    def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,-30)); z=-3.0*max(0,t-.62)**2; camera(f,(.95-.05*k,-1.05,HT+2.35+z*.3),(0,0,HT+1.0+z),24,-8+14*k,1.6+2*(t>.2),5.6)
    def per(t,f):
        z=C.e.location.z
        for i,(x,y) in enumerate(CX):
            u=max(0,t-TS[i]); q=1-exp(-u*9); d=.010*sin(t*70+i)*(t<TS[i]); b=lambda v,i=i,u=u,q=q:q*(1.9*v**1.3*sin(u*11+i*1.7-v*4)+.9*v)
            LO[i].set(bend((x+d,y,HT+.58+z),ZB-HT-.58 if u==0 else 1.0,i*2.1,b)); UP[i].set(bend((x+d*.5,y,HT+9),HT+9-ZB-min(3.2,u*u*22+u*3.5),i*2.1+1,lambda v,b=b:.55*b(v),up=-1))
elif SHOT=='B':    # inside: the jolt, lights stutter
    INSIDE(); soft(.35); flick(C,lambda t:1 if t<.12 else (.15 if t<.22 else .9 if t<.36 else .1 if t<.50 else .75+.2*nz(t,14,3)),F); sh=[(0,0),(.10,.0),(.18,1),(.30,-.6),(.45,.3),(.65,0)]
    def frame(t,f):
        k=t/T; q=ss((t-.12)/.22); r=ss((t-.7)/.5); j=keys(t,sh); la=(.30+.18*q,-.10-.26*q,.86+.36*q+.05*nz(t,4,1)); ra=(-.30-.14*q,-.12-.30*q,.86+.22*q+.05*nz(t,4,2))
        go(stand(t,.03+.10*q-.03*r,la,ra,(8*q-34*r,0,10*nz(t,2,3)),(10*q-6*r,5*j,4*j),w=.15+.10*q,rz=8),f); scared(f,q,.25+.45*q-.1*r); eyes(f,0,-.3*r); camera(f,(.35-.15*k,-2.30+.2*k,1.42),(0,0,1.36+.05*r),30,-3+5*k+5*j,1+3*abs(j),3.2)
elif SHOT=='C':    # cut open: he and the car fall side by side
    INSIDE(); soft(.8); e=shaft(-15,8,front=False); shaftlight(F,9); glide(e,F,lambda t:7*t+4.9*t*t*.5); red=glow('red',(.85,.015,.01),.7); A_=[arrow(red,.36) for _ in range(4)]
    def frame(t,f):
        k=t/T; p=floaty(t,(-6,0,0),.7*ss(t/1.2)); put(p,f,(0,0,.02+.10*ss(t/1.6))); scared(f,.9,.5); eyes(f,.1*sin(t*3),0); w=.05*sin(t*5)
        for i,(x,z,a) in enumerate(((-.78,-.40,.15),(.78,-.40,.22),(-.72,1.75,.95),(.72,1.75,1.02))): aim_arrow(A_[i],f,(x,-1.1,z+w),(0,0,-1),ss((t-a)/.25)*(2.6 if i<2 else 1.9))
        camera(f,(.9-1.3*k,-5.9,1.5-.4*k),(0,0,.98),31,-3+5*k,1.8,8)
elif SHOT=='D':    # shoes leave the floor
    INSIDE(); soft(.5); wh=flat('cup',(.75,.73,.70),.4); cof=flat('cof',(.07,.03,.012),.12); ph=box((0,0,0),(.075,.155,.009),flat('ph',(.10,.30,.55),.1,em=1.6,coat=1),bev=.004); cu=lathe([(0,0,.034,.034),(.004,0,.036,.036),(.10,0,.044,.044),(.101,0,.041,.041),(.02,0,.034,.034)],wh); dr_=[]
    for i in range(16): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); o=bpy.context.object; o.data.materials.append(cof); bpy.ops.object.shade_smooth(); dr_.append(o)
    def frame(t,f):
        k=t/T; q=ss((t-.12)/1.3); j=lambda a:.03*nz(t,2,a)*q
        put(body((0,0,0),(6,0,0),(20,0,0),(.45,-.2,1.2),(-.45,-.2,1.2),(.13+j(1),-.05*q+j(2),ANK+.10*q),(-.13+j(3),.09*q+j(4),ANK+.05*q),toes=[(.12,-1+.5*q,-.38-.5*q),(-.12,-1+.4*q,-.38-.7*q)]),f,(0,0,.24*q)); scared(f,.9,.4)
        ph.location=(.33-.04*q,-.42,.02+.34*q); ph.rotation_euler=(1.6*t*q,.9*t*q,.5+.4*t); key(ph,f,'location','rotation_euler'); cu.location=(-.17-.05*q,-.44,.05+.36*q); cu.rotation_euler=(rad(90)+1.1*t*q,.8*t*q,.3); key(cu,f,'location','rotation_euler')
        for i,o in enumerate(dr_): a=i*2.4; r=.03+.13*q*(.4+.6*abs(sin(i*1.7))); o.location=(-.20+r*cos(a),-.42+r*.6*sin(a),.12+.44*q+.10*q*sin(i*3.3)); z=(.005+.012*abs(sin(i*5.1)))*ss((t-.25)/.4); o.scale=(z*(1+.2*sin(t*9+i))+1e-4,z+1e-4,z*(1-.2*sin(t*9+i))+1e-4); key(o,f,'location','scale')
        camera(f,(.62-.25*k,-1.75+.15*k,.18+.05*k),(0,-.1,.27+.10*k),36,-4+7*k,1.4,4)
elif SHOT in 'ES': # riding the roof, floors flying up
    old=SHOT=='S'; world_col((.5,.6,.8),.05); v0,ac=(15,9.8) if not old else (12,9.8); e=shaft(-19,4,old); glide(e,F,lambda t:v0*t+ac/2*t*t); shaftlight(F,17,2.4); lamp((0,-1.0,HT+3.0),90,.8,(20,0,0),(.7,.82,1)); CB=[Cable(.016,wire(3)) for _ in CX]
    def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,.3)); camera(f,(.55-.5*k,-.85+.2*k,HT+3.7-.5*k) if not old else (-.7+.6*k,-.6,HT+3.3+.5*k),(0,.05,HT-.8),21,-20+34*k if not old else 16-30*k,3.4,8)
    per=lambda t,f:loose(CB,t,HT+.58)
elif SHOT=='F':    # 44 mph: his face, everything shaking
    INSIDE(); soft(.35); flutter(F,.012,v=6); passing(F,16,30); flick(C,lambda t:.75+.35*nz(t,18,3),F)
    def frame(t,f): k=t/T; put(floaty(t,(-4+4*nz(t,4,20),4*nz(t,3,21),12*sin(t*2.4)),.8,la=(.40,-.42,1.42+.04*nz(t,6,1)),ra=(-.42,-.40,1.30+.04*nz(t,6,2))),f,(0,0,.16+.03*sin(t*3))); scared(f,1,.55+.3*nz(t,7,4),blink(t,.7)); eyes(f,.25*sin(t*4),0); camera(f,(.32-.2*k,-1.55+.15*k,1.80),(0,0,1.76),44,-8+13*k,3.2,3)
elif SHOT=='G':    # should he jump? he gets down, ready
    INSIDE(); soft(.45); passing(F,16,30); flick(C,lambda t:.8+.25*nz(t,16,3),F)
    def frame(t,f):
        k=t/T; q=ss(t/.35); c=keys(t,[(0,.0),(.5,.06),(1.15,.12),(1.6,.30),(2.3,.36)]); a=ss((t-1.15)/.5); go(stand(t,c,(.42+.05*nz(t,3,1),-.10+.38*a,1.02-.05*a),(-.42+.05*nz(t,3,2),-.10+.38*a,1.02-.05*a),(-4-14*a+6*nz(t,2,5),0,12*sin(t*2.6)*(1-a)),(8+20*a,0,0),w=.17,rz=-14,fy=.02),f); scared(f,.75-.3*a,.2+.15*a,blink(t,.55,1.5)); eyes(f,.25*sin(t*2.6)*(1-a),-.15*a); camera(f,(-.7+.5*k,-3.1+.45*k,.72+.1*k),(0,0,.86),30,4-6*k,1.6+1.2*k,4)
elif SHOT=='H':    # his face: a hope, then not
    INSIDE(); soft(.4); passing(F,16,24); flick(C,lambda t:.8+.22*nz(t,16,3),F)
    def frame(t,f):
        k=t/T; a=ss((t-1.35)/.4); n=8*sin(t*8.5)*ss(t/.2)*(1-ss((t-1.0)/.25)); put(floaty(t,(n-4*a,0,6*sin(t*1.7)),.4,la=(.36,-.22,1.02),ra=(-.36,-.22,1.0)),f,(0,0,.05)); b=blink(t,.95,2.0); h=1-a
        face(0,{**fear(.25*h+.85*a,.10*h+.45*a),'mouth-corner-puller':.45*h,'eye-left-closure':b,'eye-right-closure':b,'eye-left-opened-up':.9*a*(1-b)+.2*h,'eye-right-opened-up':.9*a*(1-b)+.2*h,'eyebrows-left-up':.5*h,'eyebrows-right-up':.5*h},f); eyes(f,.1*sin(t*2),.12*a); camera(f,(-.30+.15*k,-1.30+.22*k,1.66),(0,0,1.62+.02*k),50,-3+5*k,1.6+a,3)
elif SHOT=='I':    # small arrow up, big arrow down
    INSIDE(); soft(.8); e=shaft(-22,6,front=False); shaftlight(F,19); glide(e,F,lambda t:19.7*t); red=glow('red',(.85,.015,.01),.7); up=glow('up',(.02,.42,.85),1); A_=arrow(red,.52); B_=arrow(up,.30)
    def frame(t,f):
        k=t/T; z=max(0,1.02*(t-.35)-.0*(t-.35)**2) if t>.35 else 0; z=.62*(1-exp(-1.9*max(0,t-.35))); c=.34*(1-ss(t/.35)) if t<.35 else 0; h=ss((t-.30)/.25)
        P,m=stand(t,c if t<.35 else -z,(.40+.12*h,.24-.40*h,.98+.74*h),(-.40-.12*h,.24-.40*h,.98+.74*h),(-8,0,0),(26*(1-h),0,0),w=.13)
        if t>=.35: P=body((0,0,0),(4,0,0),(-12,0,0),(.52,-.16,1.66+.03*nz(t,3,1)),(-.52,-.16,1.64+.03*nz(t,3,2)),(.13,.02,ANK),(-.13,.06,ANK+.05),toes=[(.1,-.5,-.85),(-.1,-.45,-.88)]); m=M.Translation((0,0,z*.75))
        put(P,f,m); scared(f,.8,.4); eyes(f,0,0); w=.03*sin(t*5); aim_arrow(B_,f,(-.78,-1.05,.55+w),(0,0,1),1.5*ss((t-.45)/.22)); aim_arrow(A_,f,(.82,-1.05,2.25-w),(0,0,-1),4.0*ss((t-1.6)/.25)); camera(f,(-.7+1.1*k,-5.6,1.25),(0,0,1.12),31,3-5*k,1.6,8)
elif SHOT=='J':    # the bottom of the shaft
    world_col((.5,.6,.8),.08); ghost(C,'front'); soft(1.0); TE=1.72; e=shaft(0,16,front=False,pit=0); shaftlight(F,0,1.4); lamp((-1.3,-1.1,1.6),60,.5,(60,0,-40),(1,.8,.5)); lamp((1.2,-2.6,3.2),110,1.2,(55,0,25),(.75,.86,1)); sp=[]
    for x in(-.6,.6): sp+=[cyl((x,0,0),(x,0,.62),.11,C.st),cyl((x,0,.62),(x,0,.70),.17,flat('rub',(.02,.02,.02),.8))]
    zc=lambda t:max(.40,.40+19.7*(TE-t)) if t<TE else .40+.16*exp(-(t-TE)*5)*abs(sin((t-TE)*11))
    for f in range(-1,F+2): t=f/FPS; C.e.location=(0,0,zc(t)); C.e.rotation_euler=(0,rad(2.2*ss((t-TE)/.1)),0); key(C.e,f,'location','rotation_euler')
    linear(C.e); dust(TE,F,12,2.3,(.95,.88,.78),p=(0,-.7,.1),v0=1.8,up=1.3); sparks([(TE,(-1.3,-.6,.5),90,4,(0,0,1.5),.1),(TE,(1.3,-.6,.5),90,4,(0,0,1.5),.1)],F); flick(C,lambda t:.9 if t<TE else (.05 if t<TE+.12 else .35+.4*nz(t,17,2) if t<TE+.6 else .06),F); hide(HERO)
    def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,-30)); camera(f,(1.0-.4*k,-5.9,1.0),(0,0,2.0-.35*ss((t-TE)/.4)),25,3-4*k,1.2+16*exp(-max(0,t-TE)*4)*(t>=TE),8)
elif SHOT=='K':    # no windows: he turns, touches the walls
    INSIDE(); soft(.4); passing(F,16,26); flick(C,lambda t:.75+.25*nz(t,15,3),F)
    def frame(t,f):
        k=t/T; r=keys(t,[(0,-50),(.7,40),(1.3,150),(2.3,215)]); u=ss((t-.2)/.4); go(stand(t,.06,(.50,-.42*u,1.18+.2*u+.04*nz(t,3,1)),(-.46,-.36*u,1.15+.2*u+.04*nz(t,3,2)),(4,0,18*sin(t*3)),(6,0,8*sin(t*3)),w=.15,rz=r),f); scared(f,.9,.35,blink(t,.5,1.4)); eyes(f,.2*sin(t*3),0); camera(f,(.25-.5*k,-.72,2.30),(0,.12,1.0),19,-14+24*k,2,5.6)
elif SHOT=='L':    # standing: it all goes up through the legs
    INSIDE(); soft(.8); TE=.95; e=shaft(-1,3,front=False); shaftlight(F,0); red=glow('red',(.85,.015,.01),.9); A_=[arrow(red,.32) for _ in range(2)]; flick(C,lambda t:.9 if t<TE else .55+.35*nz(t,15,2),F); dust(TE,F,8,.55,(.9,.88,.85),p=(0,-.2,0),v0=.9,up=.10,al=.25)
    rg=[]
    for i in range(6): bpy.ops.mesh.primitive_torus_add(major_radius=.145,minor_radius=.009,major_segments=40,minor_segments=10); o=bpy.context.object; o.data.materials.append(red); rg.append(o)
    def frame(t,f):
        k=t/T; u=max(0,t-TE); c=.26*(1-exp(-u*9))*(1+.25*exp(-u*4)*cos(u*16)) if t>TE else 0; q=ss(u/.18); go(stand(t,.02+c,(.36+.18*q,-.12-.05*q,.92+.02*q),(-.36-.18*q,-.12-.05*q,.92+.02*q),(16*q,0,0),(4+18*q,0,0),w=.14),f); (pain(f,.9*q,.6*q) if t>TE else scared(f,.9,.3)); eyes(f,0,0)
        for i,x in enumerate((-.42,.42)): aim_arrow(A_[i],f,(x,-.65,.02),(0,0,1),2.3*ss((t-TE)/.14)*(1+.06*sin(t*12)))
        for i,o in enumerate(rg):
            v=((u*1.7+(i//2)/3)%1); s_=1 if i%2 else -1; o.location=(s_*(.14-.03*v),-.10*sin(pi*v)*(c/.26 if c else 0)-.02,-.0+.10+.56*v); z=ss(u/.12)*min(1,v*8)*min(1,(1-v)*6); o.scale=(z+1e-4,)*3; key(o,f,'location','scale')
        camera(f,(1.3-.5*k,-3.7+.3*k,.62),(0,0,.78),33,-3+4*k,1.2+12*exp(-u*5)*(t>=TE),5)
elif SHOT in 'MN': # flat on his back; hands over his head
    INSIDE(); passing(F,16,18); soft(.9); flick(C,lambda t:.85+.2*nz(t,15,3),F)
    if SHOT=='M':
        def frame(t,f): k=t/T; P,m=lying(t,0,-.05,0,(0,0,-10),90); m=M.Translation((0,0,.30*(1-ss(t/.8))))@m; put(P,f,m); scared(f,.6,.2,blink(t,.9)); eyes(f,0,0); camera(f,(.9-.7*k,-2.9+.1*k,.62+.15*k),(0,0,.22),29,4-6*k,1.4,4)
    else:
        def frame(t,f): k=t/T; q=ss((t-.35)/.4); P,m=lying(t,0,0,q,(0,0,0),90); put(P,f,m); b=max(.9*q,0); face(0,{**fear(.7,.12),'eye-left-closure':b,'eye-right-closure':b,'eye-left-opened-up':0,'eye-right-opened-up':0,'mouth-compression':.5*q},f); eyes(f,0,0); camera(f,(-.52-.06*k,-.05,2.05-.12*k),(-.52,0,0),24,80+10*k,1.6,5)
elif SHOT=='O':    # the same force, spread along the whole body
    INSIDE(); soft(.9); up=glow('up',(.02,.42,.85),1); A_=[arrow(up,.34) for _ in range(9)]; off(C,'floor'); gl_=box((0,0,-.01),(2.3,1.7,.02),flat('fl2',(.10,.11,.12),.3))
    def frame(t,f):
        k=t/T; P,m=lying(t,0,.0,1,(0,0,0),90); put(P,f,M.Translation((0,0,.0))@m); face(0,{'eye-left-closure':.95,'eye-right-closure':.95,'mouth-compression':.4,'eyebrows-left-inner-up':.5,'eyebrows-right-inner-up':.5},f); eyes(f,0,0)
        for i,o in enumerate(A_): aim_arrow(o,f,(-.84+.21*i,-.98,-.58+.02*sin(t*5+i)),(0,0,1),1.5*ss((t-.15-.05*abs(i-4))/.25))
        camera(f,(.5-.7*k,-3.5+.2*k,.55),(0,0,.02),32,2-3*k,.8,8)
elif SHOT in 'PQ': # New York, 1945, fog
    D_=640; world_col(FOG,1.0); hide(HERO); tower(D_); city(D_); bpy.ops.object.light_add(type='SUN',rotation=(rad(40),0,rad(40))); bpy.context.object.data.energy=1.7; bpy.context.object.data.angle=.4; pl=twin()
    if SHOT=='P':
        [setattr(cloud(i,sz,mat=fogmat(.6,FOG,i%4)),'location',(x,y,z)) for i,(sz,x,y,z) in enumerate(((420,-120,120,110),(380,170,60,60),(300,-40,-60,30),(260,60,-120,190)))]
        def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,-90)); pl.location=(-300+40*t,60,330); key(pl,f); camera(f,(120-25*k,-430+18*k,150+22*k),(0,0,235+8*k),27,-2+4*k,2,11)
    else:
        for i,(x,z,sz,y0) in enumerate(((-14,-4,46,95),(20,9,50,140),(-24,10,60,190),(10,-14,52,225),(26,2,60,280),(-8,14,48,300))): o=cloud(i,sz,mat=fogmat(.55,FOG,i%4)); o.location=(24+x,-360+y0,288+z)
        def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,-90)); y=-330+80*t; bk=1.6*sin(t*1.5); pl.location=(16-4*t+bk*.4,y,289-1.5*t+.5*sin(t*2)); pl.rotation_euler=(rad(-2),rad(5*sin(t*1.5)),rad(182)); key(pl,f,'location','rotation_euler'); camera(f,(9+9*k,y-31+5*k,294-3*k),(15-6*k,y+30,290),27,-7+11*k,5,11)
elif SHOT=='R':    # Betty Lou, the operator, as it lets go
    INSIDE(); soft(.35); passing(F,3,30,acc=9); flick(C,lambda t:1 if t<.35 else (.1 if t<.45 else .8+.3*nz(t,17,3)),F)
    def frame(t,f): k=t/T; q=ss((t-.35)/.25); r=ss((t-.8)/.4); H=TOP/1.62; go(stand(t,.02+.07*q,(.26+.14*q,-.12-.26*q,(.90+.34*q)*H),(-.26-.10*q,-.12-.30*q,(.90+.46*q)*H),(-2+6*q-26*r,0,8*sin(t*2)),(8*q-4*r,4*nz(t,5,3)*q,0),w=.10+.05*q,rz=-10),f); scared(f,.15+.8*q,.6*q,blink(t,.2)); eyes(f,0,-.25*r); camera(f,(-.42+.2*k,-2.0+.25*k,1.40),(0,0,1.32+.03*r),34,3-6*k,1+2.4*q,3.2)
elif SHOT=='T':    # the cut cables coil up under the car like a spring
    world_col((.6,.55,.5),.10); e=shaft(0,6,True,front=False,pit=0); shaftlight(F,0,1.2); lamp((-1.5,-2.4,2.0),70,.8,(65,0,-30),(1,.78,.5)); lamp((1.6,-2.4,1.2),45,.8,(75,0,35),(.7,.84,1)); ghost(C,'front'); hide(HERO); w_=wire(60); R=random.Random(4); CO=[Cable(.028,w_,520,8) for _ in range(4)]; RP=[]
    for c in range(4):
        a=np.linspace(0,2*pi*13,520*2); r=.62+.26*np.sin(a*.31+c*1.7)+.10*np.sin(a*.83+c); cx=.35*np.sin(a*.11+c*2.1); cy=.18*np.cos(a*.13+c); RP.append(np.stack([cx+r*np.cos(a+c*1.6),cy+.72*r*np.sin(a+c*1.6),.04+a/(2*pi*13)*1.75+.05*np.sin(a*2.3+c*2)],1))
    TE=1.35; zb=lambda t:keys(t,[(0,8.6),(.5,6.3),(TE,2.10),(TE+.32,1.18),(TE+.65,1.52),(TE+1.0,1.36),(TE+1.5,1.40)])
    for f in range(-1,F+2): C.e.location=(0,0,zb(f/FPS)); key(C.e,f)
    dust(TE,F,8,1.4,p=(0,-.5,.2),v0=1.3,up=.6,al=.35)
    def per(t,f):
        s_=clamp(.25+t/TE*.80); q=clamp((zb(t)-.36)/1.80,.4,1) if t>TE*.8 else 1
        for i,(c,P) in enumerate(zip(CO,RP)):
            n=max(4,int(len(P)*min(1,s_))); A=P[:n]*np.array((1+.12*(1-q),1+.10*(1-q),q))
            if s_<1: p=A[-1]; u=np.linspace(0,1,60)[1:]; A=np.r_[A,np.stack([p[0]*(1-u)**2+.10*np.sin(u*9+t*14+i),p[1]*(1-u)**2+.08*np.cos(u*8+t*12+i),p[2]+u*(zb(t)-.3-p[2])],1)]
            c.set(A)
    def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,-30)); camera(f,(1.1-.5*k,-5.0+.4*k,1.15),(0,0,1.45),27,-3+5*k,1+9*exp(-max(0,t-TE)*4)*(t>=TE),7)
elif SHOT=='U':    # air trapped under the car pushes back
    world_col((.6,.55,.5),.12); ghost(C,'front'); soft(.8); e=shaft(-12,5,True,front=False); glide(e,F,lambda t:13*t-3.0*t*t); shaftlight(F,8,1.2); lamp((0,-2.6,-1.4),60,1.2,(100,0,0),(.6,.8,1)); up=glow('up',(.02,.42,.85),1.1); A_=[arrow(up,.36) for _ in range(5)]
    def frame(t,f):
        k=t/T; put(floaty(t,(0,0,0),.3),f,(0,0,.02)); scared(f,.9,.4); eyes(f,0,.2)
        for i,o in enumerate(A_): aim_arrow(o,f,(-1.0+.5*i,-.95,-1.32+.10*sin(t*7+i)),(0,0,1),2.3*ss((t-.08-.05*abs(i-2))/.22))
        camera(f,(-.9+1.0*k,-6.4,.35),(0,0,.45),30,-3+5*k,1.6,8)
elif SHOT=='V':    # alive, in the dust, light from above
    world_col((.8,.75,.7),.12); con=rough('conc',(.16,.14,.12),(.30,.27,.23),1.1,.95,.6); box((0,0,-.1),(8,8,.2),con); box((0,2.0,2),(8,.2,4),tiles('brick',(.20,.075,.045),(.26,.11,.065),.42,.13,(.14,.13,.12),.92,.5,.012,'w')); R=random.Random(3); br=brushed('brass',(.55,.36,.13),.4); lamp((.9,-.4,3.4),190,.5,(0,14,0),(1,.92,.78)); lamp((-1.6,-2.2,1.2),20,1,(80,0,-35),(.6,.75,1)); hide([C_ for C_ in []])
    for i in range(26): x,y=R.uniform(-1.9,1.9),R.uniform(-.5,1.8); 
    for i in range(90):
        a=R.uniform(0,6.28); r=R.uniform(.62 if a<3.1 else 1.25,2.4); q=R.uniform(.03,.14)*(1.4 if r>1.1 else .8); o=box((r*cos(a),.35+r*sin(a)*.8,q*.3),(q*R.uniform(.8,1.8),q,q*R.uniform(.5,1)),con,bev=.01); o.rotation_euler=(R.uniform(-.5,.5),R.uniform(-.5,.5),a)
    for i in range(5): P=[]; c=Cable(.018,wire(9),160,8); a=np.linspace(0,2*pi*R.uniform(1.5,3),160); q=R.uniform(.35,.6); x=(-1)**i*R.uniform(1.0,1.4); c.set(np.stack([x+q*np.cos(a+i)+.1*a/6,.7+.5*q*np.sin(a+i),.03+.03*a+.05*np.sin(a*2)],1))
    for i,(x,rz) in enumerate(((-1.05,18),(1.25,-24))): g=empty(); g.location=(x,1.45,0); g.rotation_euler=(rad(-12),rad(rz*.4),rad(rz)); [cyl((u,0,0),(u,0,1.7),.013,br,g) for u in np.linspace(-.35,.35,6)]; [box((0,0,z),(.76,.02,.03),br,g) for z in(.05,.85,1.68)]
    m_=bpy.data.materials.new('beam'); 
    for i in range(6):
        o=cloud(i,2.6,(1,.9,.74),.5,.16)
        for f in(-1,F+1): o.location=(.4+.5*sin(i*2),.9-.2*i*.5,.5+.42*i+.05*f/FPS); key(o,f)
    def frame(t,f):
        k=t/T; H=TOP/1.62; q=ss((t-1.15)/.5); b=max(blink(t,.45),1-ss((t-.05)/.35)); P=body((-14,0,0),(8,3,0),(18-40*q,0,-8+10*q),(.30,-.16,.96*H),(-.13,-.24,1.06*H),(.17,-.62,1.00*H-.52),(-.12,-.70,1.00*H-.78),curl=.45,kn=[(.25,-1.2,1.6),(-.2,-1.2,1.3)],toes=[(.2,-.8,-.4),(-.15,-.5,.7)]); hz=REST['pelvis'].to_translation().z
        put(P,f,M.Translation((0,.15,.15-hz+.004*sin(t*4)))); face(0,{'eye-left-closure':b,'eye-right-closure':b,'eyebrows-left-inner-up':.8,'eyebrows-right-inner-up':.8,'mouth-open':.12+.12*q,'mouth-corner-puller':.35*q,'mouth-depression-retraction':.2*(1-q)},f); eyes(f,0,-.2*q); camera(f,(-.75+.25*k,-2.15+.25*k,.95),(.02,.05,.58),36,3-4*k,.7,4)
elif SHOT=='W':    # today: eight steel ropes
    world_col((.5,.6,.8),.08); e=shaft(-3,7); shaftlight(F,0,1.6); lamp((1.2,-1.1,HT+2.6),150,.6,(60,0,40),(.8,.88,1)); w_=wire(20); C8=[(-.35+.1*i,.09*(-1)**i) for i in range(8)]; [cyl((x,y,HT+.60),(x,y,HT+.80),.030,C.m['trim'],C.e) for x,y in C8]
    for x,y in C8: c=Cable(.016,w_,60); c.set([(x,y,HT+.55),(x,y,22)])
    for f in range(-1,F+2): e.location=(0,0,-1.1*f/FPS); key(e,f)
    linear(e)
    def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,.0)); hide(HERO); camera(f,(1.15-.4*k,-1.12,HT+.95+.2*k),(-.05,.0,HT+1.35+.9*k),24,-5+9*k,.8,5.6)
elif SHOT=='X':    # cut seven of them: the last one holds
    INSIDE(); soft(.9); world_col((.5,.6,.8),.10); e=shaft(-2,6,front=False); shaftlight(F,0,1.2); lamp((.8,-2.8,HT+1.4),75,1,(75,0,15),(.8,.9,1)); w_=wire(3); gr=glow('gr',(.03,.62,.14),1.2); C8=[(-.49+.14*i,0) for i in range(8)]; TS=[1.10,1.24,1.38,1.52,None,1.66,1.80,1.94]; LO=[Cable(.017,w_) for _ in C8]; UP=[Cable(.017,w_) for _ in C8]; keep=Cable(.024,gr); ZB=HT+1.55; sparks([(q,(C8[i][0],0,ZB),36,2,(0,0,.5),.02) for i,q in enumerate(TS) if q],F)
    dz=lambda t:-.05*ss((t-1.94)/.10)*(1+.8*exp(-max(0,t-2.0)*4)*sin(max(0,t-2.0)*18))
    for f in range(-1,F+2): C.e.location=(0,0,dz(f/FPS)); key(C.e,f)
    def per(t,f):
        for i,(x,y) in enumerate(C8):
            if TS[i] is None: LO[i].set([(x,y,HT+.55),(x,y,ZB)]); UP[i].set([(x,y,ZB),(x,y,16)]); keep.set([(x,y,HT+.55),(x,y,HT+.55+15*ss((t-2.05)/.5)+.001)]); continue
            u=max(0,t-TS[i]); q=1-exp(-u*8); b=lambda v,i=i,u=u,q=q:q*((1.6+.5*exp(-u*2)*sin(u*10))*v**1.1*(1 if i%2 else -1)+.5*v*sin(u*8+i))
            LO[i].set(bend((x,y,HT+.55+dz(t)),ZB-HT-.55,i*.9,b)); UP[i].set(bend((x,y,HT+9),HT+9-ZB-min(2.8,u*u*14+u*3),i*.9,lambda v,b=b:.4*b(v),up=-1))
    def frame(t,f): k=t/T; q=ss((t-1.94)/.15); go(stand(t,.03+.05*q*exp(-max(0,t-2.1)*2),look=(-22*ss((t-1.1)/.4),0,0)),f); expr(f,eyebrows_left_up=.6,eyebrows_right_up=.6,mouth_open=.15*q,eye_left_closure=blink(t,.6,2.7),eye_right_closure=blink(t,.6,2.7)); eyes(f,0,-.2); camera(f,(1.0-1.2*k,-5.6+.5*k,HT+.35),(0,0,HT-.12+.25*k),29,2-3*k,1+2*exp(-max(0,t-1.94)*3)*(t>1.94),8)
elif SHOT=='Y':    # the brakes bite the rail
    world_col((.5,.6,.8),.07); ghost(C,'front'); e=shaft(-14,5); v0=13; TB=.55; hz_=HT/2+.55; tz=lambda t:v0*t if t<TB else v0*TB+v0*(1-(1-min(1,(t-TB)/1.15))**2)*1.15/2; glide(e,F,tz); shaftlight(F,8,.8); lamp((1.30,-1.18,hz_+.9),26,.3,(50,0,-10),(.85,.92,1)); xr=SX-.20; hz=HT/2+.55; yl=flat('jaw',(.72,.36,.02),.42,.2,coat=.4); st2=brushed('jaw2',(.55,.56,.58),.3); J=[]
    bk=box((WD+.12,0,hz),(.10,.62,.85),C.m['dk'],None,.02)
    for sg in(-1,1):
        g=empty('jaw'); me=[(0,-.24),(.17,-.24),(.17,.24),(.065,.24)]; m=bpy.data.meshes.new('w'); m.from_pydata([(a,b,c) for a in(-.13,.13) for b,c in me],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]); m.materials.append(yl); o=bpy.data.objects.new('w',m); s.collection.objects.link(o); b=o.modifiers.new('b','BEVEL'); b.width=.012; b.segments=3; o.parent=g; o.scale=(1,sg,1); pd=box((0,sg*.012,0),(.24,.022,.46),st2,g,.004); [cyl((-.14,sg*.09,z),(.145,sg*.09,z),.022,st2,g) for z in(-.12,.06)]; J.append((g,sg))
    lk=box((WD+.22,0,hz-.40),(.12,.40,.10),C.st,None,.015)
    sparks([(TB+.05*i,(xr-.02,-.05*(-1)**i,hz-.05),int(46*max(.15,1-i/26)),2.4,(-.5,-1.3,5.5*max(.1,1-i/24)),.025) for i in range(23)],F,(.0025,.008),1.8)
    gl_=lamp((xr-.15,-.35,hz),0,.12,col=(1,.5,.15),kind='POINT')
    for f in range(-1,F+2): t=f/FPS; gl_.data.energy=9*(1+.5*nz(t,25,1))*ss((t-TB)/.05)*(1-ss((t-1.55)/.2)); gl_.data.keyframe_insert('energy',frame=f)
    def frame(t,f):
        k=t/T; q=ss((t-TB+.10)/.10); put(stand(0)[0],f,(0,0,-30)); w=.004*sin(t*90)*(t>TB)*(t<1.7)
        for g,sg in J: g.location=(xr+.02,sg*(.13-.098*q),hz-.10+.12*q+w); key(g,f)
        camera(f,(xr-.24-.05*k,-1.20+.10*k,hz+.30),(xr-.03,0,hz-.02),25,-6+9*k,1+3.5*(TB<t<1.65),4)
elif SHOT=='Z':    # so, would you?
    INSIDE(); soft(.55)
    def frame(t,f): k=t/T; q=ss((t-.35)/.35)*(1-ss((t-1.35)/.3)); go(stand(t,.02,(.36+.16*q,-.10-.22*q,.88+.22*q),(-.36-.16*q,-.10-.22*q,.88+.22*q),(2,6*q,0),(2,0,0),w=.12,flat=0,rz=4,curl=.2),f); b=blink(t,.25,1.25); expr(f,eyebrows_left_up=.9*q,eyebrows_right_up=.9*q,mouth_corner_puller=.35,mouth_compression=.4*q,eye_left_closure=b,eye_right_closure=b); eyes(f,0,0); camera(f,(.30-.2*k,-2.15+.35*k,1.50),(0,0,1.42),35,-2+3*k,.8,3.2)
s.cycles.transparent_max_bounces=40
for f in range(-1,F+2): frame(f/FPS,f)
render(F,per)
