"""Sinking car, 28 shots.  python sinking_car.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
FRAMES=dict(A=57,B=41,C=43,D=51,E=50,F=56,G=45,H=33,I=55,J=45,K=93,L=58,M=60,N=43,O=36,P=32,Q=27,R=73,S=50,T=61,U=75,V=75,W=99,X=38,Y=108,Z=45,a=112,b=40)
FONT=os.environ['WORK'].rstrip('/')+'/font/m.ttf'; SHOT=sys.argv[1]; BLEND='prof.blend' if SHOT in 'UV' else 'driver.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'air.py')).read()); exec(open(os.path.join(HERE,'carstage.py')).read()); F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; after=lambda:None
if SHOT not in 'UV': dress((.55,.42,.06))
def river(sun=(52,0,-50),wave=.45): day(0,sun); water((.012,.060,.066),wave=wave); shore(); hills()
def bridge(x0=-26,x1=26,y=9,z=6.2):
    c=rough('conc',(.30,.29,.27),(.46,.45,.42),.6,.9,.4); st=flat('rail',(.42,.43,.44),.4,.7); box(((x0+x1)/2,y,z-.45),(x1-x0,7,.9),c); box(((x0+x1)/2,y,z-1.3),(x1-x0,4.4,.9),c)
    for x in(-15,15): box((x,y,(z-1.6)/2-3),(2.2,4.2,z+4),c)
    for sy in(-1,1):
        gap=lambda x:sy==-1 and abs(x)<2.2
        for x in np.arange(x0,x1,2.0): (box((x,y+sy*3.3,z+.45),(.12,.12,.95),st) if not gap(x) else None)
        for zz in(.42,.82):
            for a,b in(((x0,-2.4),(2.4,x1)) if sy==-1 else ((x0,x1),)): box(((a+b)/2,y+sy*3.3,z+zz),(b-a,.07,.14),st)
    for sx in(-1,1): o=box((sx*2.3,y-3.75,z+.45),(.07,1.0,.14),st); o.rotation_euler=(rad(-12),0,rad(sx*-28))
def float_(t,sink=0,k=1): return (0,0,-.62-sink+.045*k*sin(t*2.1)),4+1.6*k*sin(t*1.7+1),2.2*k*sin(t*1.4),2*k*sin(t*.8)
def lamps(e=1):
    if SHOT in 'CEHIJLMOPS': C.ws.hide_render=True
    lamp((.25,-.62,1.36),5.5*e,.3,(48,0,14),(1,.95,.88)); lamp((-.55,-.3,1.38),3.2*e,.35,(35,-30,0),(.72,.92,1))   # inside the cabin
def dayin(turn=40,e=2.6): day(turn,(46,0,40),e); BG.inputs[1].default_value=.75
if SHOT=='A':      # through the rail and off
    day(20,(50,0,-35)); water((.012,.060,.066),wave=.4); shore(-420 if 0 else 420); hills(); bridge(); C=car(inside=False); hide(HERO); crumbs=flat('cr',(.42,.41,.38),.9); bits([(0,(0,5.4,6.3),50,2.2,(0,-3.5,1.2),.7)],F,[crumbs],size=(.02,.10),stretch=0); C.tl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=8
    def frame(t,f):
        k=t/T; u=t+.12; y=6.6-7.6*u; z=6.2+.25*u-1.42*u*u if y<5.6 else 6.2; put(stand(0)[0],f,(0,0,-60)); pose(C,f,(0,y,z),-2+30*ss((u-.25)/1.8),4*sin(u*2),3*u)
        for w in C.wheels: w.rotation_euler=(-u*22,0,0); key(w,f,'rotation_euler')
        camera(f,(7.6-1.2*k,-9.6+.6*k,1.25+.3*k),(.3*k,y*.86-.2,z*.74+.9),22,-3+5*k,1.6,8)
    per=lambda t,f:hit(t,99)
elif SHOT=='B':    # nose first into the river
    river(); C=car(inside=False); hide(HERO); TE=.20; W_=flat('spray',(.80,.90,.94),.15,em=.12); bits([(TE,(0,-2.0,.1),620,5.2,(0,-1.2,4.6),.55),(TE+.12,(0,-.8,.1),420,4.6,(0,.4,5.2),.7)],F,[W_],size=(.008,.05),stretch=.35); mist(TE,F,1,9,3.2)
    def frame(t,f): k=t/T; u=t-TE; z=1.15-9*u if u<0 else 1.15-2.05*(1-exp(-u*3.4)); put(stand(0)[0],f,(0,0,-60)); pose(C,f,(0,.9-1.6*(1-exp(-max(0,t)*1.6)),z),30-14*ss(u/.9),3*sin(t*3),4); camera(f,(5.4-.5*k,-6.2+.5*k,1.35),(0,-.4,.95),31,3-6*k,1.4+10*exp(-max(0,u)*4)*(u>=0),6)
    per=lambda t,f:hit(t-0,TE,1.7,.75)
elif SHOT=='C':    # the jolt; water climbs the windshield
    dayin(); C=car(); inrig(C); belt(C); tk=tank(1.0); lamps(); mv=inner(F,C.e); jetw((.70,-.60,.42),(-1.2,.5,.4),F,160)
    for f in range(-1,F+2): t=f/FPS; tk.location.z=.55+.42*(1-exp(-t*3))+.10*sin(t*7)*exp(-t*1.5); key(tk,f)
    def frame(t,f): k=t/T; j=exp(-t*3.2); go(sit(t,tor=(26*j+3*sin(t*11)*j,0,4*sin(t*8)*j),look=(16*j-4,0,10*sin(t*3)*(1-j))),f); scared(f,.95,.35+.4*j); eyes(f,.1*sin(t*4),.05); camera(f,(-.10+.05*k,-.62,1.20+.02*k),(.36,.12,1.12),15,-5+8*k,1+5*j,4)
    per=lambda t,f:mv(t,.40+.05*t)
elif SHOT=='D':    # door, or window?
    river(); C=car(); inrig(C); lamps(.8); red=glow('red',(.85,.015,.01),1.6); gr=glow('green',(.03,.62,.14),1.6); D_=[(1*(hullx(y,z)+.012),y,z) for y,z in [(-.95,z) for z in np.linspace(.88,.33,9)]+[(y,.32) for y in np.linspace(-.9,.2,14)]+[(.225,z) for z in np.linspace(.35,.90,9)]+[(y,.90-.02*(y<-.5)) for y in np.linspace(.2,-.95,12)]]; do=tube(D_,.017,red,C.e,240); wo=tube([(gx(z)+.014,y,z) for y,z in((-.88,.975),(.20,.975),(.225,1.435),(-.265,1.425),(-.88,.975))],.017,gr,C.e,200)
    def frame(t,f):
        k=t/T; go(sit(t,look=(0,0,-20+30*sin(t*3.2))),f); scared(f,.8,.3); eyes(f,0,0); p=float_(t,.02); pose(C,f,*p); a,b=(t>.36)and(t<.92),t>.92
        for o,on in((do,a),(wo,b)): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
        camera(f,(4.3-.4*k,-2.0+.5*k,1.25),(.3,-.15,.42),29,-3+5*k,1.2,6)
    per=lambda t,f:hit(t,99)
elif SHOT=='E':    # she grabs the door handle and shoves
    dayin(); C=car(); inrig(C); tk=tank(.93); lamps(); mv=inner(F,C.e)
    def frame(t,f): k=t/T; q=ss(t/.4); p=ss((t-.5)/.18)*(.75+.25*sin(t*13)); go(sit(t,la=(.42+.27*q,-.36-.04*q,.95-.11*q),ra=(.225+.40*q,-.36+.08*q,.93+.10*q),tor=(4*p,9*q+7*p,12*q),look=(8,4*p,14*q),lean=(0,2*q,0),x=.38+.05*p),f); (scared(f,.8,.3) if t<.5 else pain(f,.75*p,.35)); eyes(f,.2,.1); camera(f,(-.22+.08*k,-.66,1.17),(.50,.02,.98),15,4-7*k,1+1.5*p,4)
    per=lambda t,f:mv(t,.48+.02*t)
elif SHOT in 'FG': # the river leans on the door
    fin=deep(9,depth=.88,bed=-2.6,F=F); C=car(); inrig(C); C.e.location=(0,0,0); lamps(2.2); up=glow('up',(.02,.42,.85),1.3); A_=[arrow(up,.30) for _ in range(9)]; motes(F,140,(2.5,3,1.4),(2,-.3,0)); bubbles([(.05*i,(.93,-.9+.13*(i%9),.35),2,.2,(.1,0,.2),.05) for i in range(int(F/FPS/.05))],F); after=fin
    def frame(t,f):
        k=t/T; p=.5+.5*sin(t*11); go(sit(t,la=(.69,-.38,.86),ra=(.62,-.28,1.02),tor=(4*p,9+7*p,12),look=(8,4*p,12),x=.38+.05*p),f); pain(f,.7,.3); eyes(f,.2,0); pose(C,f,(0,0,.03*sin(t*2)),5+1.5*sin(t*1.4),2*sin(t),0)
        for i,o in enumerate(A_):
            y=(-.72,-.36,0)[i%3]; z=(.42,.60,.78)[i//3]; a=ss((t-(.20 if SHOT=='F' else -.5)-.07*(i%3)-.10*(i//3))/.22); w=.05*sin(t*7+i*.4); aim_arrow(o,f,(.98+.42+w,y,z),(-1,0,0),(1.05+(.35*ss(t/1.1) if SHOT=='G' else 0)-.10*(i//3))*a)
        camera(f,(3.9-.5*k,-2.7+.4*k,.72),(.55,-.25,.62),27,-3+5*k,1,6) if SHOT=='F' else camera(f,(2.35-.35*k,-1.9+.35*k,.50),(.86,-.30,.64),24,6-9*k,1.4,5)
elif SHOT=='H':    # it will not move
    dayin(); C=car(); inrig(C); tk=tank(.97); lamps(1.1); mv=inner(F,C.e)
    def frame(t,f): k=t/T; q=ss((t-.62)/.2); p=(.7+.3*sin(t*15))*(1-q); go(sit(t,la=(.69,-.38,.86),ra=(.61,-.26,1.03),tor=(5*p,10+7*p,10),look=(8-6*q,4*p,8-32*q),x=.38+.05*p),f); (pain(f,.95*p,.6) if q<.5 else scared(f,.95,.5*q)); eyes(f,.15*(1-q),0); camera(f,(.06+.03*k,-.60,1.20),(.44,.06,1.16),21,-3+6*k,1.6,3.4)
    per=lambda t,f:mv(t,.52)
elif SHOT in 'IJ': # waiting while it fills
    dayin(60,2.0); C=car(); inrig(C); tk=tank(1.12 if SHOT=='I' else 1.22); lamps(.9); mv=inner(F,C.e); jetw((.72,-.55,.95 if SHOT=='J' else .80),(-1.3,.4,.3),F,240,2.0); H_=(lambda t:.60+.24*t) if SHOT=='I' else (lambda t:1.06+.055*t)
    if SHOT=='I':
        def frame(t,f): k=t/T; go(sit(t,la=(.68,-.28,1.13+.02*sin(t*4)),ra=(.20,-.24,.80),tor=(-4,0,0),look=(-4-4*k,0,12*sin(t*2.2)),el=[(.9,.2,RHZ+.3),(-.9,.2,RHZ+.3)]),f); scared(f,.9,.3+.2*nz(t,4,1),blink(t,.7)); eyes(f,.15*sin(t*2.2),.15); camera(f,(-.12+.06*k,-.66,1.26),(.36,.10,1.04),14,-4+6*k,1.6,4)
    else:
        def frame(t,f): k=t/T; go(sit(t,la=(.63,-.14,1.40),ra=(.10,-.04,1.40),tor=(-10,0,0),look=(-30,0,(9*sin(t*9))*ss((t-.75)/.15)),z=.60),f); scared(f,1,.35+.25*sin(t*6),blink(t,.4)); eyes(f,.1*sin(t*3),-.1); camera(f,(.02+.04*k,-.52,1.36),(.38,.10,1.24),19,3-7*k,2,3.4)
    per=lambda t,f:mv(t,H_(t),.018)
elif SHOT=='K':    # the heavy end goes first
    fin=deep(11,depth=2.0,bed=-5.2,F=F); C=car(); inrig(C); lamps(2); motes(F,160,(4,4,2.5)); og=glow('red',(1,.24,.02),2.2); eng=[soft_((0,-1.52,.60),(.62,.56,.40),og,C.e,.05)]+[soft_((x,-1.52+.13*i,.82),(.13,.09,.07),og,C.e,.02) for x in(-.18,.18) for i in(-1.5,-.5,.5,1.5)]; gh=C.paint; bubbles([(.04*i,(.7*(-1)**i,-1.6+.02*i,.9),3,.3,(0,.2,.5),.15) for i in range(int(F/FPS/.04))],F,(.006,.045)); after=fin
    m=bpy.data.materials['paint'].copy(); m.name='red_x'; PB(m).inputs['Alpha'].default_value=.16; me=C.hull.data; me.materials.append(m); c_=np.zeros(len(me.polygons)*3); me.polygons.foreach_get('center',c_); c_=c_.reshape(-1,3); me.polygons.foreach_set('material_index',((c_[:,1]<-1.0)&(c_[:,1]>-2.06)&(c_[:,2]>.55)).astype(int))
    red=glow('red2',(.85,.015,.01),1); ar=arrow(red,.42)
    def frame(t,f): k=t/T; q=ss((t-.3)/2.4); go(sit(t,la=(.62,-.40,1.06),ra=(.15,-.42,1.02),look=(-20*q,0,10*sin(t*2)),tor=(8*q,0,0)),f); scared(f,.95,.4); eyes(f,0,0); p=8+34*q; pose(C,f,(0,.2,.55-.95*q),p,3*sin(t),-3*t); w=V((0,-1.55*cos(rad(p))+.6*sin(rad(p)),.55-.95*q-1.55*sin(rad(p))-.0)); aim_arrow(ar,f,(.95,w.y+.1,w.z+.35),(0,0,-1),2.2*ss((t-1.15)/.25)); camera(f,(5.9-.7*k,-3.0+.3*k,-.35),(0,-.35,.15-.35*q),27,-2+4*k,1,7)
elif SHOT=='L':    # the water climbs over the glass
    dayin(60,1.6); C=car(); inrig(C); tk=tank(1.0); lamps(.9); mv=inner(F,C.e)
    for f in range(-1,F+2): t=f/FPS; tk.location.z=.99+.27*t+.012*sin(t*6); key(tk,f)
    def frame(t,f): k=t/T; go(sit(t,la=(.62,-.12,1.10),ra=(.16,-.36,.98),tor=(0,4,10),look=(0,0,30-6*k)),f); scared(f,.9,.35,blink(t,1.1)); eyes(f,.2,-.05); camera(f,(-.42+.05*k,-.30+.05*k,1.17),(.80,-.08,1.13),16,-5+8*k,1.2,5)
    per=lambda t,f:mv(t,.62+.12*t)
elif SHOT=='M':    # and pins it shut
    fin=deep(9,depth=2.3,bed=-2.6,F=F); C=car(); inrig(C); lamps(3.2); mv=inner(F,C.e); up=glow('up',(.02,.42,.85),1.3); A_=[arrow(up,.24) for _ in range(6)]; motes(F,140,(2,2.5,1.4),(1.6,-.3,1.0)); bubbles([(.05*i,(.88,-.8+.1*(i%9),.98),2,.2,(.1,0,.2),.05) for i in range(int(F/FPS/.05))],F); after=fin
    def frame(t,f):
        k=t/T; p=ss((t-.35)/.2)*(.75+.25*sin(t*12)); pose(C,f,(0,0,.02*sin(t*2)),6+1.5*sin(t*1.4),2*sin(t),0); go(sit(t,la=(.655,-.24,1.23),ra=(.645,-.02,1.20),tor=(0,6+6*p,22),look=(0,0,24),flat=1,curl=.15) if 0 else sit(t,la=(.655,-.24,1.23),ra=(.645,-.02,1.20),tor=(0,6+6*p,22),look=(0,0,24),curl=.15),f); (pain(f,.8*p,.4) if t>.35 else scared(f,.9,.3)); eyes(f,.1,0)
        for i,o in enumerate(A_): y=(-.50,-.18,.12)[i%3]; z=(1.05,1.30)[i//3]; aim_arrow(o,f,(gx(z)+.36+.04*sin(t*8+i),y,z),(-1,0,0),1.1*ss((t-.75-.06*i)/.2))
        camera(f,(2.75-.35*k,-1.75+.35*k,1.42),(.72,-.18,1.13),28,4-7*k,1,5)
    per=lambda t,f:mv(t,.86+.03*t)
elif SHOT=='N':    # start over: the second you hit
    river(); C=car(); inrig(C); lamps(.8); TE=.10; W_=flat('spray',(.80,.90,.94),.15,em=.12); bits([(TE,(.9,-1.4,.1),260,3.2,(1.2,-.6,3.0),.4),(TE,(-.9,-1.4,.1),260,3.2,(-1.2,-.6,3.0),.4)],F,[W_],size=(.008,.04),stretch=.35); mist(TE,F,1,7,2.4)
    def frame(t,f): k=t/T; u=t-TE; go(sit(t),f); scared(f,.9,.4); eyes(f,0,0); z=.6-5*u if u<0 else -.60+1.05*exp(-u*5)*cos(u*7)+.0; pose(C,f,(0,0,min(.8,z)),10*exp(-max(0,u)*2.5)+3,2*sin(t*4),6); camera(f,(3.9-.3*k,-5.2+.4*k,1.55),(0,-.3,.55),28,-4+7*k,1.2+8*exp(-max(0,u)*4)*(u>=0),6)
    per=lambda t,f:hit(t,TE,1.0,.9)
elif SHOT=='O':    # belt off
    dayin(40,2.6); C=car(); inrig(C); tk=tank(.80); lamps(1.3); b=belt(C); red_=flat('btn',(.75,.02,.015),.3,em=.4); bk=soft_((.135,.10,.535),(.034,.050,.085),C.trim,C.e,.010); bt=soft_((.135,.088,.580),(.024,.030,.012),red_,C.e,.004); tg=soft_((.150,.085,.605),(.030,.008,.045),flat('tng',(.7,.7,.72),.2,1),C.e,.003); me=b.data; base=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',base); base=base.reshape(-1,3); TE=.62
    def frame(t,f):
        k=t/T; q=ss(t/.45); r=ss((t-TE-.08)/.4); go(sit(t,ra=(.20-.05*q,-.30+.32*q,.86-.18*q+.10*r),look=(26*(1-r),0,-22*(1-r)),tor=(8,0,-8)),f); scared(f,.6,.2); eyes(f,-.1,.3); tg.location=(.150+.05*r,.085-.02*r,.605+.30*r); tg.rotation_euler=(1.2*r,.5*r,0); key(tg,f,'location','rotation_euler'); bt.location=(.135,.088,.580-.008*ss((t-TE+.06)/.06)); key(bt,f); camera(f,(-.20+.05*k,-.52+.04*k,.98),(.17,.06,.66),23,-6+9*k,1.2,3.4)
    def per(t,f): r=ss((t-TE-.05)/.45); w=np.linspace(0,1,len(base)//2).repeat(2)[:,None]; co=base+np.array((.42,.22,.42))*(w**1.2)*r; me.vertices.foreach_set('co',co.ravel()); me.update()
elif SHOT=='P':    # window down
    dayin(40,2.6); C=car(); inrig(C); tk=tank(.80); lamps(1.3); gr=glow('green',(.03,.62,.14),1.6); bpy.data.objects.remove(C.bl); bb=soft_((.725,-.20,.735),(.034,.080,.020),gr,C.e,.006)
    def frame(t,f): k=t/T; q=ss(t/.18); go(sit(t,la=(.62+.07*q,-.24,.90-.105*q),tor=(4,4,6),look=(10-18*ss((t-.4)/.3),0,30)),f); scared(f,.5,.2); eyes(f,.2,.15*(1-k)); window(C,f,ss((t-.22)/.75)); camera(f,(.02+.05*k,-.50,1.14),(.74,-.18,1.02),17,5-8*k,1,4)
elif SHOT=='Q':    # out she goes
    river(); C=car(); lamps(.8)
    def frame(t,f):
        k=t/T; u=ss((t+.25)/1.2); p,a,b,c=float_(t,.04); pose(C,f,p,a,b,c); window(C,f,1); H=TOP
        P=body((10,0,0),(4,0,0),(-62,0,0),(.24,-.34-.1*u,H*.98),(-.24,-.34-.1*u,H*.96),(.13,.10,ANK+.05),(-.13,.05,ANK+.10),flat=.6,curl=.2,toes=[(.1,.4,-.9),(-.1,.4,-.9)]); put(P,f,M.Translation((.62+.55*u,-.22,.36+.18*u))@M.Rotation(rad(90),4,'Z')@M.Rotation(rad(58+8*u),4,'X')@M.Translation((0,0,-1.12))); scared(f,.6,.35); eyes(f,0,0); camera(f,(3.6-.3*k,-1.9+.2*k,1.05),(.75,-.15,.52),33,-3+6*k,1.4,5)
    per=lambda t,f:hit(t,99)
elif SHOT=='R':    # children first: the older one is out, now the younger
    river(); C=car(); window(C,0,1); lamps(.8); boy=guest('boy.blend'); girl=guest('girl.blend'); cl=lambda r:[o for o in r.children if o.name.startswith('clothes')][0]; recolor(cl(boy),(.03,.16,.32)); recolor(cl(girl),(.50,.06,.10))
    def frame(t,f):
        k=t/T; u=ss((t+.2)/2.4); p,a,b,c=float_(t,.04); pose(C,f,p,a,b,c); window(C,f,1); who(hero); inrig(C); go(sit(t,la=(.60,-.30+.02*sin(t*4),1.12),ra=(.56,-.02,1.10),tor=(4,14,24),look=(0,0,20),x=.36),f); scared(f,.5,.3); eyes(f,.2,0)
        who(boy); put(swim(t,.1,look=(-74,0,0)),f,M.Translation((2.05+.10*t,-.95-.10*t,.03+.03*sin(t*5)))@M.Rotation(rad(62),4,'Z')@M.Rotation(rad(50),4,'X')@M.Translation((0,0,-TOP*.86))); boy.scale=(1,1,1); expr(f,mouth_open=.3,eyebrows_left_up=.5,eyebrows_right_up=.5); eyes(f,0,0)
        who(girl); H=REST['head'].to_translation().z; P=body((8,0,0),(2,0,0),(-64,0,0),(.26,-.30-.08*sin(t*5),H*.92),(-.24,-.36+.08*sin(t*5),H*.90),(.10,.12,ANK+.05),(-.10,.05,ANK+.12),curl=.2,toes=[(.1,.4,-.9),(-.1,.4,-.9)]); put(P,f,M.Translation((.66+.52*u,-.24,.40-.10*u))@M.Rotation(rad(88),4,'Z')@M.Rotation(rad(60+22*u),4,'X')@M.Translation((0,0,-H*.62))); scared(f,.6,.3); eyes(f,0,0); who(hero)
        camera(f,(4.6-.5*k,-2.5+.3*k,1.25),(1.05,-.35,.35),31,3-5*k,1.3,6)
    per=lambda t,f:hit(t,99)
elif SHOT in 'ST': # the call that costs the minute
    if SHOT=='S':
        dayin(60,1.8); C=car(); inrig(C); tk=tank(.95); lamps(.8); mv=inner(F,C.e); jetw((.72,-.55,.80),(-1.3,.4,.3),F,180,1.8); sc=flat('scr2',(.03,.10,.16),.1,em=1.4); ph=empty('ph'); ph.rotation_mode='QUATERNION'; soft_((0,0,0),(.074,.009,.152),flat('phb',(.02,.02,.022),.3),ph,.004); scn=box((0,-.0052,0),(.066,.001,.140),sc,ph); rd_=glow('red',(.85,.015,.01),2.2); bpy.ops.mesh.primitive_cylinder_add(radius=.013,depth=.002,location=(0,-.0062,-.045),rotation=(pi/2,0,0),vertices=32); bpy.context.object.data.materials.append(rd_); bpy.context.object.parent=ph; wh=glow('up',(.9,.95,1),1.5)
        for i in range(3): box((0,-.0062,.040-.016*i),((.040,.026,.032)[i],.001,.006),wh,ph)
        lamp((.30,-.10,1.24),.25,.05,(0,90,0),(.6,.85,1))
        for f in range(-1,F+2): tk.location.z=.95+.10*f/FPS; key(tk,f)
        def frame(t,f):
            k=t/T; w=.006*nz(t,4,1); go(sit(t,la=(.64,-.26,1.02),ra=(.235,.045,1.165+w),look=(2,-4,-8+10*sin(t*2)),tor=(4,0,0),curl=.6,el=[(.55,.1,RHZ-.1),(-.55,-.15,RHZ-.05)]),f); face(0,{**fear(.85,.22+.2*abs(sin(t*9))),'eye-left-closure':blink(t,.6),'eye-right-closure':blink(t,.6)},f); eyes(f,.15*sin(t*4),0); ph.parent=C.e; ph.location=(.262,.085,1.240+w); y=V((-1,.10,.0)).normalized(); z=V((.05,.42,1)); x=y.cross(z).normalized(); z=x.cross(y); y=-y; x=-x; ph.rotation_quaternion=M((x,y*1,z)).transposed().to_quaternion(); key(ph,f,'location','rotation_quaternion'); camera(f,(-.10+.05*k,-.60,1.24),(.35,.02,1.15),17,-4+7*k,1.5,3.6)
        per=lambda t,f:mv(t,.56+.14*t)
    else:
        river(); C=car(); hide(HERO); C.tl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=7; W_=flat('foamb',(.75,.86,.88),.2,em=.1); bits([(.05*i,(.5*sin(i*2.3),-.3+.5*sin(i*1.1),-.02),5,.5,(0,0,1.0),.35) for i in range(int(F/FPS/.05))],F,[W_],size=(.008,.035),stretch=.1)
        def frame(t,f): k=t/T; q=ss(t/2.3); put(stand(0)[0],f,(0,0,-60)); pose(C,f,(0,.3-.2*q,-1.15-1.25*q),32+16*q,3*sin(t),12); camera(f,(3.4-.3*k,5.6-.5*k,1.35),(0,.9,.35),30,-2+4*k,1.1,6)
        per=lambda t,f:hit(t,99)
elif SHOT in 'UV': # the tests: a crane, a lake, another car
    col=(.05,.16,.34) if SHOT=='U' else (.62,.60,.55); day(110,(40,0,60),3.6); water((.014,.055,.060),wave=.35); shore(); hills(); C=car(col,inside=SHOT=='V'); yl=flat('jib',(.72,.40,.02),.45,.2); w_=flat('cb',(.03,.03,.03),.5,.8); dk=rough('deck',(.20,.16,.11),(.33,.27,.19),3,.8,.3); br=[]
    for i in range(16): box((3.4+.0,-7.2+.31*i,.36),(2.6,.28,.08),dk)
    for y in(-7.2,-2.6): cyl((2.4,y,-2),(2.4,y,.36),.09,dk); cyl((4.5,y,-2),(4.5,y,.36),.09,dk)
    jb=empty('jib'); a,b=np.array((-9.,6.,7.)),np.array((0.,0.,9.2)); d=b-a; L_=np.linalg.norm(d); d/=L_; u_=np.cross(d,(0,0,1)); u_/=np.linalg.norm(u_); v_=np.cross(u_,d); cs=[(.28*x*u_+.28*y*v_) for x,y in((1,1),(1,-1),(-1,-1),(-1,1))]; [cyl(a+c,b+c*.6,.045,yl,None,8) for c in cs]; n=16
    for i in range(n):
        for j in range(4): p0=a+d*L_*i/n+cs[j]*(1-.4*i/n); p1=a+d*L_*(i+1)/n+cs[(j+1)%4]*(1-.4*(i+1)/n); cyl(p0,p1,.022,yl,None,6)
    hk=[Cable(.016,w_,4,6) for _ in range(5)]; TOPS=[(x,y,1.40) for x in(-.55,.55) for y in(-.2,.95)]; tm=flat('clip',(.62,.48,.30),.6); cb_=empty('clip'); cb_.rotation_mode='QUATERNION'; box((0,0,0),(.23,.008,.31),tm,cb_,.003); box((0,-.006,-.005),(.205,.003,.28),flat('pap',(.82,.82,.80),.8),cb_); box((0,-.008,.145),(.09,.012,.022),flat('cm',(.6,.6,.62),.25,1),cb_,.004); TE=.55
    if SHOT=='V': W_=flat('spray',(.80,.90,.94),.15,em=.12); bits([(TE,(0,-1.4,.1),420,3.0,(0,-.4,3.0),.6)],F,[W_],size=(.008,.04),stretch=.35); mist(TE,F,1,7,2.2)
    def frame(t,f):
        k=t/T; z=2.4-.75*t if SHOT=='U' else (.75-2.6*(t-.35)**1.0*(t>.35)-0 if t<TE else .23-1.0*(1-exp(-(t-TE)*2.6))); sw=2.5*sin(t*1.5); pose(C,f,(.04*sin(t*1.5),0,z),4+(0 if SHOT=='U' else 9*ss((t-TE)/1.2)),sw*.4,18+3*sin(t*.7))
        q=ss((t-1.0)/.4); pm=body((0,0,0),(6,0,0),(14-8*q,0,8),(.16,-.36,1.12),(-.06+.02*sin(t*14),-.34,1.18+.015*sin(t*9)),(.13,.02,ANK),(-.13,.02,ANK),curl=.7,toes=[(.12,-1,-.38),(-.12,-1,-.38)]); m=M.Translation((3.05,-3.2,.40))@M.Rotation(rad(-118),4,'Z') if SHOT=='U' else M.Translation((3.05,-3.0,.40))@M.Rotation(rad(-120),4,'Z'); put(pm,f,m); expr(f,eyebrows_left_down=.3,eyebrows_right_down=.3,eye_left_closure=blink(t,.8),eye_right_closure=blink(t,.8)); eyes(f,0,.1*(1-q)); h=m@pm.get('hand_l'); cb_.location=h.to_translation()+m.to_quaternion()@V((-.06,-.05,.10)); cb_.rotation_quaternion=m.to_quaternion()@Q((1,0,0),rad(-38)); key(cb_,f,'location','rotation_quaternion')
        camera(f,(6.6-.5*k,-6.6+.4*k,1.9),(1.0,-.6,2.0-.3*k),24,-2+3*k,.9,7) if SHOT=='U' else camera(f,(4.5-.3*k,-5.6+.3*k,2.05),(.9,-.8,.95),29,2-3*k,1+4*exp(-max(0,t-TE)*4)*(t>TE),6)
    def per(t,f):
        hit(t,TE if SHOT=='V' else 99,1.1,.9); bpy.context.view_layer.update(); mw=C.e.matrix_world; hp=V((0,0,(mw@V((0,.3,3.3))).z if not(SHOT=='V' and t>.35) else 3.9+min(2,(t-.35)*2)))
        for c,p in zip(hk,TOPS):
            c.set([tuple(hp),tuple(mw@V(p)) if not(SHOT=='V' and t>.35) else tuple(hp+V((p[0]*.5,p[1]*.3,-1.4)))])
        hk[4].set([tuple(hp),(0,0,9.2)])
elif SHOT=='W':    # the window is the way out
    fin=deep(11,depth=2.6,bed=-4.5,F=F); C=car(); lamps(2); motes(F,180,(4,4,2.5)); gr=glow('green',(.03,.62,.14),2.4); wo=tube([(gx(z)+.012,y,z) for y,z in((-.88,.975),(.20,.975),(.225,1.435),(-.265,1.425),(-.88,.975))],.016,gr,C.e,200); bubbles([(.05*i,(.9,-.3,1.0),3,.3,(.2,0,.5),.2) for i in range(int(F/FPS/.05))],F,(.005,.035)); after=fin
    def frame(t,f):
        k=t/T; u=keys(t,[(-.2,0),(1.0,.35),(2.2,.95),(3.3,1.7)]); pose(C,f,(-.3,0,-.9-.18*t),20+3*t,3,-4); window(C,f,1); an=rad(0); P=swim(t,.25,look=(-55,0,0)); x=.55+1.05*min(u,1)+.35*max(0,u-1); z=.15+.25*u+1.05*max(0,u-.45)**1.3; tilt=78-62*ss((u-.35)/.9); put(P,f,M.Translation((x,-.55-.25*u,z-.45))@M.Rotation(rad(80),4,'Z')@M.Rotation(rad(tilt),4,'X')@M.Translation((0,0,-1.0))); expr(f,mouth_compression=.6,eyebrows_left_up=.4,eyebrows_right_up=.4); eyes(f,0,-.1); camera(f,(5.0-.5*k,-3.3+.4*k,-.55+.25*k),(.75,-.3,.25+.45*k),27,-3+5*k,1,7)
elif SHOT in 'XY': # one hit with a steel point
    river((50,0,60),.4); C=car(); inrig(C); lamps(1.5); hm=hammer(); TE=9 if SHOT=='X' else .80
    if SHOT=='Y': shatter(C,F,TE,(-.10,1.17)); 
    def frame(t,f):
        k=t/T; p,a,b,c=float_(t,.10,.6); pose(C,f,p,a,b,c)
        if SHOT=='X': q=ss(t/.6); h=np.array((.42,-.12,1.12))*(1-q)+np.array((.40,-.02,1.26))*q; d=V((.95,-.25,.05))
        else: q=keys(t,[(0,0),(.35,-.25),(.62,-.45),(TE,1),(TE+.12,1.15),(1.5,.7),(3.6,.2)]); h=np.array((.42,-.03,1.20))+np.array((.255,-.07,-.045))*q; d=V((1,-.12,-.04))
        pm=sit(t,la=(.28,-.36,.93),ra=tuple(h),tor=(2,3,16),look=(2,0,42),curl=.95,el=[(.55,.1,RHZ-.1),(-.35,.55,RHZ+.55)]); go(pm,f); ex=ss((t-TE)/.1)*(1-ss((t-TE-.7)/.4)); (scared(f,.45,.15) if SHOT=='X' else face(0,{'eye-left-closure':.8*ex,'eye-right-closure':.8*ex,'eyebrows-left-down':.6,'eyebrows-right-down':.6,'mouth-retraction':.5*ex,'mouth-compression':.4*(1-ex)},f)); eyes(f,.1,0); hold(hm,pm[0],pm[1],f,'r',tuple(d),(0,0,1),.075,C.e)
        camera(f,(2.15-.2*k,-1.25+.15*k,.72),(.70,-.12,.56),34,-4+6*k,1,4) if SHOT=='X' else camera(f,(2.45-.45*k,-1.15+.55*k,.74+.04*k),(.72,-.16,.54),30,3-6*k,1+3*exp(-max(0,t-TE)*6)*(t>TE),5)
    per=lambda t,f:hit(t,99)
elif SHOT in 'Zab':
    day(70,(48,0,30),3.6); asp=rough('asph',(.045,.046,.048),(.085,.085,.085),7,.92,.5); box((0,0,-.05),(300,300,.1),asp); wl=flat('wl',(.62,.62,.60),.7); [box((x,0,.003),(.10,5.2,.006),wl) for x in np.arange(-8.4,9,2.8)]; gs=rough('grass',(.05,.10,.025),(.09,.15,.04),4,1,.5); box((0,32,.02),(300,50,.1),gs); shore(26,7,60,0,60,24,5,.6,0,0)
    if SHOT=='a':
        CS=[car((.42,.012,.012)),car((.60,.60,.58)),car((.03,.10,.24))]; hide(HERO); rg=glow('red',(.95,.02,.012),1.4); PB(rg).inputs['Alpha'].default_value=.62; rf=[]
        for i,c in enumerate(CS): c.e.location=((-1+i)*2.8,0,0)
        ci=CS[1]
        for k_ in('l','r','lr','rr'): o=ci.win[k_].copy(); o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(rg); o.location.x+=.012 if k_[0]=='l' else -.012; s.collection.objects.link(o); rf.append(o)
        bpy.ops.object.text_add(rotation=(pi/2,0,0)); 
        tx=bpy.context.object; tx.data.body='1 in 3'; tx.data.align_x='CENTER'; tx.data.size=.62; tx.data.extrude=.05; tx.data.bevel_depth=.008; tx.data.font=bpy.data.fonts.load(FONT); tx.data.materials.append(glow('red3',(.80,.008,.006),.35)); tx.location=(0,-.3,1.95)
        def frame(t,f):
            k=t/T; put(stand(0)[0],f,(0,0,-60)); on=ss((t-.55)/.25)
            for o in rf: o.hide_render=t<.60; o.keyframe_insert('hide_render',frame=f)
            z=ss((t-.62)/.25)*(1+.15*exp(-max(0,t-.8)*7)*sin(max(0,t-.8)*20)); tx.scale=(z+1e-4,)*3; tx.rotation_euler=(pi/2,0,rad(14-10*k)); key(tx,f,'scale','rotation_euler'); camera(f,(3.4-3.0*k,-7.6+.7*k,2.0-.2*k),(0,-.3,1.10),31,-2+3*k,.8,7)
    else:
        C=car((.03,.10,.24)); inrig(C); lamps(1.6)
        if SHOT=='Z':
            wt=flat('etch',(.92,.95,.96),.4,em=.5)
            for body_,z,sz in(('LAMINATED',1.045,.034),('SAFETY GLASS',1.018,.020)):
                bpy.ops.object.text_add(); o=bpy.context.object; o.data.body=body_; o.data.align_x='CENTER'; o.data.size=sz; o.data.font=bpy.data.fonts.load(FONT); o.data.materials.append(wt); o.location=(gx(z)+.004,-.02,z); o.rotation_euler=(rad(90),0,rad(90)); o.rotation_euler=__import__('mathutils').Matrix(((0,-.44/1.0925,.915),(1,0,0),(0,.915,.403))).to_euler(); o.parent=C.e
            tube([(gx(z)+.004,y,z) for y,z in((-.155,1.005),(.115,1.005),(.115,1.085),(-.155,1.085),(-.155,1.005))],.0014,wt,C.e,160)
            def frame(t,f): k=t/T; go(sit(t,la=(.60,-.30,.98),ra=(.22,-.36,.93),tor=(6,8,12),look=(16,0,34)),f); expr(f,eyebrows_left_down=.35,eyebrows_right_down=.35,eye_left_closure=blink(t,.8),eye_right_closure=blink(t,.8)); eyes(f,.15,.2); camera(f,(1.62-.32*k,-.50+.28*k,1.22-.05*k),(.80,-.03,1.09-.03*k),38,-5+6*k,.7,3.4)
        else:
            def frame(t,f): k=t/T; q=ss((t-.25)/.3); go(sit(t,la=(.60,-.30,.98),ra=(.22,-.36,.93),tor=(4,4,14),look=(12-12*q,0,30+18*q)),f); b=blink(t,.22,1.05); expr(f,eyebrows_left_up=.9*q,eyebrows_right_up=.5*q,mouth_compression=.35,eye_left_closure=b,eye_right_closure=b); eyes(f,.12,.15*(1-q)); camera(f,(2.05-.28*k,-.62+.08*k,1.22),(.50,-.02,1.17),40,2-3*k,.7,3.6)
if SHOT!='a': [setattr(window,'x',1)]
if SHOT in 'RTQXY':
    for o in s.objects:
        if o.type=='LIGHT': o.visible_glossy=False   # no lamps mirrored in the water
for f in range(-1,F+2): frame(f/FPS,f)
after(); render(F,per)
