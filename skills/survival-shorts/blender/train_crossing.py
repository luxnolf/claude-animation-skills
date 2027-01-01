"""Stuck on the tracks: run toward the train or away, 38 shots.  python train_crossing.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
ST=dict(A=0,B=1.2,C=2.42,D=3.72,E=4.86,F=6.24,G=8.32,H=9.18,I=10.3,l=11.2,J=12.06,K=13.95,L=14.95,M=15.92,N=17.9,O=19.26,P=20.8,Q=22.14,R=23.66,S=24.78,T=26.56,U=28.06,V=30.12,W=32.06,X=33.58,Y=34.86,Z=36.06,a=37.58,b=38.64,c=41.34,d=42.62,e=44.8,f=46.48,g=49.12,h=51.7,i=53.8,j=55.22,k=56.3,end=58.1)
_k=list(ST); FRAMES={k:round(ST[_k[i+1]]*30)-round(ST[k]*30) for i,k in enumerate(_k[:-1])}
SHOT=sys.argv[1]; BLEND='gus.blend' if SHOT in 'Il' else 'prof.blend' if SHOT=='e' else 'june.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
for _f in('air.py','carstage.py','stormstage.py','trainstage.py'): exec(open(os.path.join(HERE,_f)).read())
F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; after=lambda:None
if BLEND=='june.blend': dress((.62,.33,.03),(.035,.055,.12))
elif BLEND=='gus.blend': dress((.10,.12,.16),(.05,.06,.08))
else: dress((.30,.33,.36),(.05,.05,.06))
bpy.data.objects['shoes'].data.materials[0]=flat('shoe',(.42,.40,.37),.6); PALE=(.55,.58,.58); hero.parent=None
RC=lambda:glow('redf',(.95,.02,.01),1.7)
GC=lambda:glow('grn',(.03,.70,.14),1.7)
gone=lambda f:(put(stand(0)[0],f,(0,0,-60)),expr(f))
CM=M.Rotation(rad(90),4,'Z'); W_=lambda p:tuple(CM@V(p))   # car's own coordinates -> world, when it stands across the rails
def across(C,f,j=0): pose(C,f,(0,0,.02+j*.006*sin(f*2.1)),0,0,90)
def legs(t,x,y,h,v=1.75,lean=14,k=1,ph0=0): return run(t,x,y,gd(x,y)+.02,h,v,lean,k,ph0)   # h: 0 = toward -Y, 90 = +X, 180 = +Y (at the train)
def cabin(e=1): C.ws.hide_render=True; lamp((.25,-.75,1.40),8*e,.35,(54,0,12),(1,.80,.62),C.e); lamp((-.5,-.3,1.38),4*e,.35,(35,-30,0),(.75,.80,1),C.e); [setattr(PB(bpy.data.materials[n]).inputs['Emission Strength'],'default_value',v) for n,v in(('scr',.03),('dial',.15))]; [setattr(PB(bpy.data.materials[n]).inputs['Base Color'],'default_value',(.010,.012,.015,1)) for n in('scr','dial')]
def gates(F,down=True): return [signal(4.6,-4.9,F,180),signal(-4.6,4.9,F,0)]
if SHOT=='B':    # its light fills her window
    dusk(e=2.4); desert(veg=60); vista(); Tr=train(4,.5,glare=1.3); C=car(PALE); inrig(C); belt(C); cabin(1.0)
    def frame(t,f): k=t/T; q=ss((t-.42)/.25); go(sit(t,tor=(2,0,10-8*q),look=(0,0,60-112*q)),f); scared(f,1,.25+.45*q,blink(t,.44)); eyes(f,.12*(1-q),0); across(C,f,1); rail(Tr,f,30-15*t); camera(f,W_((-.56+.05*k,-.12,1.20)),W_((.44,.17,1.15)),23,-4+6*k,2,3)
elif SHOT=='C':    # away from it
    dusk(); desert(); vista(); Tr=train(6,.6); C=car(PALE); G=gates(F); r_=RC(); r_=glow('rr',(.95,.03,.02),.9); A_=[garrow(r_,3.0,1.3) for _ in range(3)]
    def frame(t,f):
        k=t/T; across(C,f); rail(Tr,f,44-15*t); [gate(g,f,0) for g in G]; go(std(t,.03,look=(0,0,70*ss((t-.2)/.4)),x=1.9,y=-2.0,rz=150),f); scared(f,.9,.3)
        for i,o in enumerate(A_): lay(o,f,(0,-1.4-3.4*i,.05),180,ss((t-.12-.14*i)/.2))
        camera(f,(4.9-.5*k,-10.5+.7*k,6.4),(.2,-1.2+1.6*k,.2),23,-5+6*k,1.6,9)
elif SHOT=='D':    # or at it
    dusk(); desert(); vista(); Tr=train(5,.5,glare=1.2); C=car(PALE); G=gates(F); g_=glow('gg',(.03,.75,.16),.9); A_=[garrow(g_,5.5,1.5)]
    def frame(t,f):
        k=t/T; across(C,f); rail(Tr,f,40-15*t); [gate(g,f,0) for g in G]; go(std(t,.05,la=(.36,-.20,1.0),ra=(-.36,-.16,.98),look=(-2,0,-14*ss(t/.4)),tor=(6,0,0),x=1.7,y=-2.2,rz=186),f); scared(f,.9,.3)
        for i,o in enumerate(A_): lay(o,f,(2.9,-1.7,.03),38,ss((t-.08)/.25))
        camera(f,(2.5-.3*k,-5.3+.5*k,2.35),(1.75,3,1.05),23,4-6*k,1.8,8)
elif SHOT=='E':    # bells
    dusk(); desert(veg=80); vista(); Tr=train(5,.4); G=signal(0,-5,F,0); gone_=1
    def frame(t,f): k=t/T; gone(f); gate(G,f,86-10*t); rail(Tr,f,150-24*t); camera(f,(1.35-.25*k,-7.5+.3*k,2.0),(.10,-5,2.95),30,-7+9*k,1.8,7) if 0 else camera(f,(1.0-.2*k,-7.9+.4*k,1.95),(.02,-5,2.85),30,-7+9*k,1.8,7)
elif SHOT=='F':    # far away, and not for long
    dusk(); desert((26,34)); vista(); Tr=train(12,1.2,glare=1.8); C=car(PALE); G=gates(F)
    def frame(t,f): k=t/T; across(C,f); go(sit(t,tor=(0,0,0)),f) if 0 else gone(f); rail(Tr,f,205-68*t); [gate(g,f,80*(1-ss(t/1.7))) for g in G]; camera(f,(-1.2+.3*k,-40+2*k,2.6),(.25,0,2.1),92+22*k,-3+4*k,.5,11)
elif SHOT=='G':    # belt off
    dusk(); desert(veg=30); Tr=train(3,.4); C=car(PALE); inrig(C); bl=belt(C); cabin(1.5); bk=flat('buck',(.02,.02,.022),.4); rd=flat('btn',(.7,.02,.01),.4); box((.13,.115,.50),(.055,.05,.13),bk,C.e,.012); box((.13,.09,.555),(.035,.012,.02),rd,C.e,.003); tn=empty('tng'); tn.parent=C.e; box((0,0,0),(.04,.012,.075),flat('stlb',(.6,.6,.62),.2,1),tn,.004); box((0,0,.055),(.075,.02,.045),bk,tn,.006); lamp((-.05,-.55,1.05),6,.25,(50,0,-10),(1,.85,.70),C.e)
    def frame(t,f): k=t/T; q=ss(t/.22); u=ss((t-.34)/.25); h=V((.13,.075,.62)); go(sit(t,la=(.52,-.20,.80),ra=(h.x+.02-.0*u,h.y-.05-.03*u,h.z+.10-.05*q+.10*u),tor=(8,0,-6),look=(26,0,-18),curl=.55),f); scared(f,.7,.3); eyes(f,0,-.4); s_=1-.45*u; fw=-.13*math.sin(math.pi*min(1,u*.75)); A=V((.80,.27,1.18)); bl.scale=(s_,)*3; bl.location=A*(1-s_)+V((0,fw,0)); key(bl,f,'location','scale'); tn.location=A+(V((.13,.10,.605))-A)*s_+V((0,fw,0)); tn.rotation_euler=(rad(-20*u),rad(50*u),0); key(tn,f,'location','rotation_euler'); across(C,f,1); rail(Tr,f,30-10*t); camera(f,W_((-.02+.03*k,-.66,1.04)),W_((.17,.08,.62)),30,-6+8*k,1.6,3.2)
elif SHOT=='H':    # the bag stays
    dusk(); desert(); vista(); Tr=train(5,.5); C=car(PALE); cabin(1.2); bg=rough('bag',(.22,.05,.035),(.32,.08,.05),8,.5,.2); soft_((-.36,.02,.66),(.34,.20,.26),bg,C.e,.07,(4,0,8)); tube([(-.48,.02,.78),(-.44,.02,.92),(-.28,.03,.92),(-.24,.03,.78)],.012,bg,C.e,20); ph=soft_((-.18,-.20,.60),(.075,.15,.012),flat('ph',(.02,.02,.022),.2,coat=1),C.e,.005,(8,0,20)); hide([C.win['l']]); r_=GC()
    def frame(t,f): k=t/T; across(C,f); rail(Tr,f,62-16*t); go(legs(t,-.75+1.0*t,1.75+2.3*t,157,1.8,16),f); scared(f,.7,.4); camera(f,W_((-.74+.03*k,-.30+.05*k,1.22)),W_((.30,.10,1.02)),18,-5+7*k,1.6,5)
elif SHOT in 'Il':    # the engineer
    dusk(); desert(); vista(); Tr=train(0,0,cab=True); e=Tr.e; C=car(PALE); hero.parent=e; bk=flat('ibk',(.05,.055,.06),.6); gy=rough('igy',(.10,.12,.11),(.16,.18,.17),3,.8,.1); mt=flat('imt',(.4,.4,.4),.35,.8); rd=flat('ird',(.6,.03,.02),.4)
    box((0,4.0,1.55),(3,2.9,.1),bk,e); box((-.72,2.86,2.55),(1.42,.40,1.05),gy,e,.05); box((.72,2.86,2.55),(1.42,.40,1.05),gy,e,.05); box((0,5.4,3.0),(3,.1,3),gy,e); [box((x,3.0,3.72),(w_,.10,1.0),gy,e) for x,w_ in((0,.16),(-1.45,.12),(1.45,.12))]; box((0,3.0,4.30),(3,.14,.25),gy,e); box((0,4.0,4.45),(3,2.9,.08),gy,e)
    for y in(3.05,4.2,5.3): box((-1.47,y,3.6),(.08,.10,1.3),gy,e); box((1.47,y,3.6),(.08,.10,1.3),gy,e)
    for x in(-1.47,1.47): box((x,4.1,2.4),(.08,2.7,1.2),gy,e)
    sx=.55; soft_((sx,4.55,2.14),(.55,.55,.14),bk,e,.05); soft_((sx,4.84,2.6),(.52,.14,.8),bk,e,.05); box((sx-.1,3.42,2.55),(.95,.45,.12),bk,e,.03); [box((sx-.35+.30*i,3.22,2.85),(.26,.05,.26),glow('sc%d'%i,(.10,.35,.30) if i%2 else (.35,.25,.08),1.0),e,.01) for i in range(3)]; SHOT=='I' and os.environ.get('WIDE') and box((sx+.14,3.80,2.575),(.46,.34,.07),bk,e,.02); lv=empty('lv'); lv.parent=e; lv.location=(sx-.42,3.50,2.60); cyl((0,0,0),(0,0,.24),.014,mt,lv,12); soft_((0,0,.27),(.05,.05,.09),rd,lv,.02); lamp((.1,3.2,3.9),26,.7,(58,0,10),(1,.78,.55),e); lamp((-1.1,4.6,3.9),14,.6,(30,-40,0),(.7,.8,1),e)
    def frame(t,f):
        k=t/T; across(C,f); t1=t+(.9 if SHOT=='l' else 0); q=ss((t1-.95)/.22); lv.rotation_euler=(rad(-52*q),0,0); key(lv,f,'rotation_euler'); P,m=sit(t,x=0,y=0,z=.56,la=(.16,-.60,1.02),ra=(-.40,-.86+.24*q,1.18-.12*q),tor=(6+6*q,0,0),look=(-4+4*q,0,0),feet=-.66); go((P,M.Translation((sx,4.40,1.62))@m),f); scared(f,.95,.2+.6*ss((t1-.45)/.2)); eyes(f,0,0); rail(Tr,f,(100 if SHOT=='I' else 54)-24.6*t1,1.4); y=Tr.e.location.y
        if SHOT=='I' and os.environ.get('WIDE'): camera(f,(-.50+.08*k,y+3.02,3.34),(.27,y+4.05,2.90),38,-3+4*k,1.4,4)
        elif SHOT=='I': camera(f,(-.14+.08*k,y+3.38,3.22),(.54,y+4.35,3.16),29,-4+6*k,2,4)
        else: camera(f,(.42,y+4.55-.15*k,3.60),(.20,y+0,3.0),23,4-5*k,2.4,8)
elif SHOT=='J':    # fifty-five miles an hour
    dusk((60,0,-62)); desert(cross=False,H=(26,60)); vista(); Tr=train(12,.6)
    def frame(t,f): k=t/T; gone(f); y=16-24.6*t; rail(Tr,f,y,1.5); camera(f,(-6.4,y-6.2+3.0*k-0.0,1.15),(.2,y+4.2+2*k,2.35),20,-6+9*k,2.6,8)
elif SHOT=='K':    # a very long train
    dusk((58,0,-60)); desert(cross=False,H=(26,60)); vista(); Tr=train(42,.6)
    def frame(t,f): k=t/T; gone(f); y=20-24.6*t; rail(Tr,f,y,0); camera(f,(15-1.5*k,y-13+3*k,11.5),(1.2,y+30,0),20,-6+8*k,1.2,11)
elif SHOT=='L':    # brakes
    dusk((60,0,-62)); desert(cross=False,H=(20,40),veg=60); Tr=train(3,.3); S_=sparks(F,[(sg*.80,3.6+d+q,.06) for sg in(1,) for d in(-1.7,0,1.7) for q in(.3,.45)],(1.0,8.0,1.6),420); lamp((2.6,1.5,.9),60,.8,(80,0,80),(1,.45,.12))
    def frame(t,f): k=t/T; gone(f); rail(Tr,f,0,2.2); camera(f,(3.0-.2*k,-.2+.5*k,.42),(.7,3.9,.62),24,5-8*k,3.4,5)
    _fr=frame
    def after():
        for o in list(bpy.data.objects):   # the ground streams past instead of the train
            if o.name.split('.')[0] in('stones','sc','box','sand','bal') and o.parent is None and not o.name.startswith('hl'):
                b0=o.location.copy()
                for f in(-1,F+1): o.location=b0+V((0,(18*f/FPS)%1e9,0)) if o.name.split('.')[0] in('stones','sc') else b0+V((0,(18*f/FPS)*(1 if o.modifiers else 0),0)); key(o,f)
                linear(o)
elif SHOT=='M':    # the legs' choice: straight down the line
    dusk(); desert(); vista(); Tr=train(6,.6); C=car(PALE); A_=[garrow(glow('rr',(.95,.03,.02),.9),3.0,1.7)]; flutter(F,.02); G=gates(F)
    def frame(t,f):
        k=t/T; across(C,f); y=-6-3.4*t; rail(Tr,f,44-15*t); [gate(g,f,0) for g in G]; go(legs(t,.15,y,0,1.8,16),f); scared(f,1,.7); eyes(f,0,0)
        for i,o in enumerate(A_): lay(o,f,(-.02,y-.12,.05),180,.42*ss((t-.5)/.25))
        camera(f,(.62-.2*k,y-3.1+.15*k,.95),(-.02,y+3.2,1.42),23,5-8*k,2.4,6)
elif SHOT=='N':    # the wrong side, from above
    dusk((48,0,-50),3.4); desert(); vista(); Tr=train(8,.5); C=car(PALE); G=gates(F); fn=fan(veil('vr',(1,.03,.01),.42,1.1),-1.4,34,24,.05)
    def frame(t,f): k=t/T; across(C,f); rail(Tr,f,26-12*t); [gate(g,f,0) for g in G]; go(legs(t,.1,-7-3.0*t,0,1.8,14),f); scared(f,.8,.5); q=ss((t-.10)/.45); fn.scale=(q+1e-3,q+1e-3,1); fn.location=(0,-1.4+1.4*q,0); key(fn,f,'location','scale'); camera(f,(-6.2+.8*k,-16.5+1.2*k,11),(.2,-4.6,0),22,6-8*k,1.4,11)
elif SHOT in 'AOPR': # the hit; A opens on it
    dusk(); desert(); vista(); Tr=train(6,.4); C=car(PALE,False); D=car(PALE,False); crumple(D,.9); TE={'A':-.58,'O':.50,'P':-.02,'R':-.55}[SHOT]; sl={'A':.24,'O':.55,'P':.60,'R':.45}[SHOT]; hide([o for o in C.e.children_recursive]) if SHOT=='A' else swap(C,D,F,TE); G=gates(F); flutter(F,.02); hide([C.win['l'],C.win['lr']]) if 0 else None
    plates(F,TE,(0,-.9,.8),(0,-19,3.6),70,5,PALE,sl,2,3.2,300); dustwind(F,(0,-6,.2),(5,8,1.2),(2,-10,0),10,3.0,(.62,.38,.24),.30)
    def frame(t,f):
        k=t/T; across(C,f); v=24.6*sl; u=max(0,t-TE); rail(Tr,f,1.02-v*(t-TE)*(1 if t<TE else .92),3 if t>TE else 1); us=u*sl; pose(D,f,(.5*us,-.3-27*us,max(.05,.05+5.2*us-4.9*us*us)),0,0,90) 
        D.e.rotation_mode='QUATERNION'; D.e.rotation_quaternion=Q((0,0,1),.9*us*1.6)@Q((1,0,0),4.4*us)@Q((0,0,1),rad(90)); key(D.e,f,'location','rotation_quaternion'); [gate(g,f,(4*sin(t*31)*exp(-u*2) if u else 0)) for g in G]
        if SHOT=='O': gone(f); camera(f,(8.8-.6*k,-8.6-1.2*k,1.25),(.3,-1.5-5*ss((t-.5)/.9),1.9),23,-5+9*k,2+6*exp(-u*6)*(u>0),8)
        elif SHOT=='P': gone(f); camera(f,(2.3,-24+1.5*k,1.0),(.2,-6-4*k,2.0),27,5-9*k,3.4,8)
        elif SHOT=='A': y=-10.3-3.0*t; go(legs(t,1.35+.35*t,y,8,1.9,20),f); scared(f,1,.9); eyes(f,0,0); camera(f,(1.3,y-3.0,.95),(.6,y+4,2.1),25,-5+7*k,3,7)
        else: y=-19.5-3.2*t; go(legs(t,1.2+.8*t,y,16,1.9,20),f); scared(f,1,.9); eyes(f,0,0); camera(f,(2.0,y-3.2,.95),(.95,y+4,1.95),23,-5+7*k,3,7)
elif SHOT=='Q':    # glass, steel
    dusk(); desert(veg=80,rocks=False); vista(); plates(F,-.32,(-.2,6.2,1.5),(.2,-9.5,2.6),90,11,PALE,.17,2,2.0,620); Tr=train(3,.35,glare=1.2)
    def frame(t,f): k=t/T; gone(f); rail(Tr,f,15-2.6*t); camera(f,(.45-.2*k,-3.2,1.35),(0,4,1.9),25,-8+14*k,1.8,4)
elif SHOT in 'S':  # at it
    dusk(); desert(); vista(); Tr=train(7,.6,glare=1.3); C=car(PALE); G=gates(F); g_=glow('gg',(.03,.75,.16),.9); A_=[garrow(g_,5.5,1.6)]; flutter(F,.02)
    def frame(t,f):
        k=t/T; across(C,f); rail(Tr,f,66-19*t); [gate(g,f,0) for g in G]; x,y=2.0+1.0*t,.6+2.6*t; go(legs(t,x,y,162,1.85,15),f); scared(f,.7,.4)
        for i,o in enumerate(A_): lay(o,f,(3.4,3.0,-.02),32,ss((t-.25)/.25)); o.rotation_euler=(rad(-2),0,rad(-32))
        camera(f,(x+.75-.3*k,y-3.2,2.15),(x+.15,y+3,.80),22,-5+7*k,2.6,7)
elif SHOT=='T':    # not between the rails
    dusk(); desert(); vista(); Tr=train(7,.6,glare=1.4); r_=RC(); A_=[garrow(glow('rr',(.95,.03,.02),.9),2.0,1.1) for _ in range(3)]; flutter(F,.02)
    def frame(t,f):
        k=t/T; rail(Tr,f,52-17*t); y=7.0+2.6*t; go(legs(t,0,y,180,1.8,14),f); scared(f,.8,.5)
        for i,o in enumerate(A_): lay(o,f,(0,9.6+2.4*i,.05),0,ss((t-.10-.12*i)/.2))
        camera(f,(-.60+.3*k,y-2.7,.42),(.1,y+4,1.55),20,6-9*k,2.6,6)
elif SHOT=='U':    # off them, out to the side
    dusk((48,0,-50),3.4); desert(); vista(); Tr=train(8,.5); C=car(PALE); G=gates(F); g_=GC(); A_=[farrow(g_,2.7) for _ in range(3)]; flutter(F,.02)
    def frame(t,f):
        k=t/T; across(C,f); rail(Tr,f,48-12*t); [gate(g,f,0) for g in G]; d=3.0*t; x,y=1.3+d*.72,2.2+d*.72; go(legs(t,x,y,135,1.85,15),f); scared(f,.7,.4)
        for i,o in enumerate(A_): p=1.0+3.4*i; aim_arrow(o,f,(1.9+.72*p+.9,2.2+.72*p-.9,.35),(1,1,0),1.05*ss((t-.12-.13*i)/.2))
        camera(f,(3.6+.6*k,-2.8+1.0*k,7.2),(3.5,5.6,0),21,-5+7*k,1.3,10)
elif SHOT=='V':    # forty-five degrees
    dusk((50,0,-50),3.6); desert(); vista(); Tr=train(8,.6); g_=GC(); a1=farrow(g_,2.7); wh=glow('whl',(.95,.92,.85),1.3); arcm=veil('vg',(.05,1,.25),.40,1.0); flutter(F,.02); C=car(PALE)
    v=[(2.4,4.5,-.42)]+[(2.4+4.4*sin(a),4.5+4.4*cos(a),-.42) for a in np.linspace(0,pi/4,20)]; w0=mesh('wedge',v,[(0,i+1,i) for i in range(1,20)],arcm); w0.visible_shadow=False; ln=box((2.4,11,-.42),(.10,13,.02),wh)
    def frame(t,f):
        k=t/T; across(C,f); rail(Tr,f,44-13*t); q=ss((t-.45)/.4); w0.scale=(q+1e-3,)*3; w0.location=(2.4*(1-q),4.5*(1-q),-.42*(1-q)); key(w0,f,'location','scale'); aim_arrow(a1,f,(2.4,4.5,-.18),(1,1,0),1.5*ss((t-.2)/.4)); d=2.0+2.4*t; go(legs(t,2.4+.72*d+.6,4.5+.72*d-.6,135,1.85,15),f); scared(f,.6,.35); camera(f,(7.4-.5*k,.6+.6*k,3.7),(4.2,8.9,.2),21,5-7*k,1.4,9)
elif SHOT=='W':    # it all goes the other way
    dusk((60,0,-30)); desert(); vista(); Tr=train(8,.4); C=car(PALE,False); D=car(PALE,False); crumple(D,.9); TE=.34; sl=.60; swap(C,D,F,TE); G=gates(F); plates(F,TE,(0,-.9,.8),(0,-19,3.6),70,7,PALE,sl,2,3.0,300); A_=[]
    def frame(t,f):
        k=t/T; across(C,f); u=max(0,t-TE); us=u*sl; rail(Tr,f,1.02-24.6*sl*(t-TE)*(1 if t<TE else .92),1); pose(D,f,(.4*us,-.3-27*us,max(.05,.05+5.2*us-4.9*us*us)),0,0,90); D.e.rotation_mode='QUATERNION'; D.e.rotation_quaternion=Q((0,0,1),1.4*us)@Q((1,0,0),4.4*us)@Q((0,0,1),rad(90)); key(D.e,f,'location','rotation_quaternion'); [gate(g,f,0) for g in G]
        go(std(t,.14,la=(.20,-.26,TOP-.02),ra=(-.42,-.05,1.02),look=(4,0,8),tor=(16,0,-8),x=8.6,y=9.2,rz=-34),f); scared(f,.8,.4)
        for i,o in enumerate(A_): aim_arrow(o,f,(5.2,-3-3.2*i,1.6),(0,-1,0),1.0*ss((t-TE-.12-.12*i)/.2))
        camera(f,(9.6-.2*k,11.6-.2*k,1.15),(4.6,-1,1.55),22,-4+6*k,1.8+3*exp(-u*6)*(u>0),9)
elif SHOT=='X':    # safe side
    dusk((60,0,-10)); desert(); vista(); Tr=train(12,.3); flutter(F,.035,('clothes','hair')); dustwind(F,(4,9,.6),(4,6,1.0),(1,-9,0),7,2.0,(.62,.38,.24),.22)
    def frame(t,f): k=t/T; rail(Tr,f,-32-18*t,1.5); go(std(t,.05,la=(.30,-.16,.95),ra=(-.34,-.14,.98),look=(-2,0,8*sin(t*2)-6),tor=(8+2*sin(t*6),0,0),x=6.2,y=9,rz=28),f); scared(f,.45,.45*(.5+.5*sin(t*7)),blink(t,.7)); eyes(f,0,0); camera(f,(7.05-.12*k,7.15+.1*k,.92),(5.95,9.1,1.02),32,-3+5*k,1.8,4)
elif SHOT=='Y':    # the engine just clicks
    dusk((66,0,-40),2.6); desert(veg=80); vista(); C=car(PALE); inrig(C); belt(C); cabin(1.3)
    def frame(t,f): k=t/T; a=abs(sin(t*8)); go(sit(t,la=(.55,-.27,.94),ra=(.30,-.44,.80+.01*a),tor=(8,0,-4),look=(8-12*ss((t-.7)/.3),0,-20),curl=.7),f); expr(f,eyebrows_left_down=.7,eyebrows_right_down=.7,mouth_compression=.5,eye_left_closure=blink(t,.66),eye_right_closure=blink(t,.66)); eyes(f,0,-.25*(1-ss((t-.7)/.2))); across(C,f); camera(f,W_((-.10+.05*k,-.82,1.22)),W_((.34,.05,1.04)),25,3-5*k,1.2,4)
elif SHOT=='Z':    # nothing there. yet
    dusk((62,0,-55)); desert(); vista(); C=car(PALE); G=gates(F); inrig(C)
    def frame(t,f): k=t/T; go(sit(t,look=(0,0,60*sin(t*2))),f); expr(f); across(C,f); [gate(g,f,84) for g in G]; camera(f,(-1.9+.4*k,-9.5+1.3*k,3.6-.5*k),(.35,8,.6),24,-3+4*k,1.0,10)
elif SHOT=='a':    # get out anyway
    dusk((60,0,-48)); desert(); vista(); C=car(PALE); G=gates(F); flutter(F,.01)
    def frame(t,f): k=t/T; across(C,f); [gate(g,f,84) for g in G]; go(legs(t,2.6+2.4*t,-.9-.8*t,72,1.35,9,.75),f); expr(f,eyebrows_left_down=.4,eyebrows_right_down=.4,mouth_open=.15); eyes(f,0,0); camera(f,(6.6-.1*k,-4.4+.3*k,1.05),(2.9+1.7*k,-.9,1.0),27,4-6*k,1.5,7)
elif SHOT in 'bc': # the blue sign
    dusk((62,0,-30)); desert(veg=120); vista(); C=car(PALE); e=bluesign(4.1,-5.4,14); G=signal(-4.6,4.9,F,0); 
    if SHOT=='c': pn=farrow(GC(),.16)
    def frame(t,f):
        k=t/T; across(C,f); gate(G,f,84)
        if SHOT=='b': q=ss(t/1.6); go(std(t,.02,la=(.30,-.10,.95),ra=(-.30+.12*ss((t-.5)/.4),-.16-.42*ss((t-.5)/.4),.95+.50*ss((t-.5)/.4)),look=(-2,0,-10),x=4.95,y=-4.75,rz=-24),f); expr(f,eyebrows_left_up=.4,eyebrows_right_up=.4,mouth_open=.12); eyes(f,-.15,0); camera(f,(4.0+.2*k,-7.3+.5*q,.98),(4.38,-5.2,1.07),25,-4+5*k,1.1,6)
        else: gone(f); aim_arrow(pn,f,(3.92+.02*sin(t*7),-5.62,gd(4.1,-5.4)+1.615),(1,.2,0),1e-4); camera(f,(3.93+.05*k,-6.45+.12*k,1.40),(4.1,-5.4,gd(4.1,-5.4)+1.60),32,-5+7*k,.8,6)
elif SHOT=='d':    # on the phone beside it
    dusk((60,0,-30)); desert(veg=120); vista(); C=car(PALE); e=bluesign(3.75,-5.2,20); ph=empty('ph'); soft_((0,0,0),(.072,.010,.15),flat('phb',(.02,.02,.022),.2,coat=1),ph,.004); ph.rotation_mode='QUATERNION'; G=signal(-4.6,4.9,F,0)
    def frame(t,f):
        k=t/T; across(C,f); gate(G,f,84); P,m=std(t,.02,la=(.26,-.12,.98),ra=(-.135,-.06,TOP-.01),look=(0,0,-14+10*sin(t*1.6)),x=4.7,y=-5.0,rz=-10,el=[(.6,.4,1.0),(-.75,-.25,1.05)],curl=.65); go((P,m),f); talk=max(0,sin(t*17)*.5+sin(t*11.3)*.5); expr(f,mouth_open=.10+.30*talk,eyebrows_left_up=.3,eyebrows_right_up=.3,eyebrows_left_inner_up=.4,eyebrows_right_inner_up=.4,eye_left_closure=blink(t,.9),eye_right_closure=blink(t,.9)); eyes(f,-.15,0)
        h=(m@P.get('hand_r')).to_translation(); hd=(m@P.get('head')).to_translation(); ph.location=hd+V((-.112,-.050,.045)); ph.rotation_quaternion=Q((1,0,0),rad(24))@Q((0,0,1),rad(82)); key(ph,f,'location','rotation_quaternion'); camera(f,(4.28+.1*k,-6.45+.12*k,1.05),(4.60,-5.0,1.06),33,3-5*k,1.1,5)
elif SHOT=='e':    # the railroad's control room
    world_col((.02,.03,.05),1); fl=flat('rf',(.04,.045,.055),.5); wl=flat('rw_',(.05,.06,.08),.7); box((0,0,-.05),(12,12,.1),fl); box((0,4.6,2),(12,.1,5),wl); scr=flat('scb',(.006,.010,.016),.25,em=1,emc=(.010,.020,.034)); box((0,4.45,2.35),(5.4,.08,2.5),scr); g1,g2,rr,ww=glow('lg',(.05,.75,.30),2.4),glow('ly',(1,.55,.06),2.4),glow('lr',(1,.03,.02),6),glow('lw',(.45,.60,.70),1.0); X4=4.39
    for i in range(6): z=1.45+.36*i; tube([(-2.5,X4,z),(-1.0+.1*i,X4,z),(-.6+.1*i,X4,z+(.16 if i%2 else -.12)),(2.5,X4,z+(.16 if i%2 else -.12))],.012,(g1,ww,g2)[i%3],None,30); [box((-2.2+.55*j+.13*(i%3),X4,z if j<3 else z+(.16 if i%2 else -.12)),(.16,.03,.07),(ww,g1,g2)[(i+j)%3]) for j in range(8)]
    tr=box((0,X4-.02,2.17),(.42,.03,.10),g2); xg=box((1.15,X4-.02,2.33),(.14,.03,.14),rr); dk=flat('dsk',(.09,.095,.10),.4); box((0,-.62,.74),(2.6,.75,.05),dk,None,.02); [soft_((x,-.30 if 0 else -.72,1.06),(.62,.04,.38),flat('mb',(.02,.02,.02),.5),None,.01,(0,0,r_)) for x,r_ in((-.72,18),(.72,-18))]; lamp((0,-1.0,1.3),16,.8,(100,0,0),(.55,.80,1)); lamp((1.8,.2,2.6),40,.9,(48,40,0),(1,.82,.62)); lamp((-1.9,1.2,2.4),34,.9,(-60,-40,0),(.35,.65,1)); soft_((0,.34,.80),(.52,.12,.72),flat('chr',(.03,.03,.035),.6),None,.05); hs=flat('hs',(.02,.02,.022),.4); hsE=empty('hs'); hsE.rotation_mode='QUATERNION'; tube([(.088*cos(a)*1.0,0,.0+.125*sin(a)) for a in np.linspace(0,pi,16)],.008,hs,hsE,24); [soft_((sg*.088,0,-.01),(.03,.06,.07),hs,hsE,.012) for sg in(-1,1)]; tube([(.088,-.02,-.03),(.080,-.09,-.075),(.030,-.125,-.085)],.0045,hs,hsE,14)
    def frame(t,f):
        k=t/T; q=ss((t-.35)/.25); P,m=sit(t,x=0,y=.12,z=.56,la=(.20,-.40,.82),ra=(-.20,-.42,.82+.02*sin(t*14)),tor=(6,0,0),look=(2-4*q,0,12-16*q)); go((P,m),f); talk=max(0,sin(t*17)*.5+sin(t*11)*.5); expr(f,mouth_open=.06+.30*talk*q,eyebrows_left_down=.4,eyebrows_right_down=.4,eye_left_closure=blink(t,.5),eye_right_closure=blink(t,.5)); eyes(f,0,-.05)
        hm=m@P.get('head'); hsE.location=hm.to_translation()+V((0,.005,.075)); hsE.rotation_quaternion=Q((0,0,1),rad(12-16*q)); key(hsE,f,'location','rotation_quaternion'); tr.location.x=-.9+1.1*t; key(tr,f); PB(rr).inputs['Emission Strength'].default_value=9 if int(t*5)%2==0 else 1; PB(rr).inputs['Emission Strength'].keyframe_insert('default_value',frame=f); camera(f,(.62-.12*k,-1.62+.08*k,1.32),(-.05,.6,1.26),25,-3+4*k,1.0,4)
elif SHOT=='f':    # stopped short
    dusk((60,0,-44)); desert(); vista(); Tr=train(9,.6); C=car(PALE); G=gates(F); S_=sparks(F,[(sg*.80,40+q,.06) for sg in(-1,1) for q in(3,5,7,18,20)],(0,-2,1.0),1) if 0 else None
    def frame(t,f):
        k=t/T; across(C,f); u=clamp(t/1.75); rail(Tr,f,30-17.5*(1-(1-u)**2),1-u*.8); [gate(g,f,0) for g in G]; P,m=std(t,.02,la=(.20,-.18,1.30+.06*ss((t-1.7)/.3)),ra=(-.18,-.20,1.28+.06*ss((t-1.7)/.3)),look=(-3,0,-6),x=3.0,y=-6.6,rz=184); go((P,m),f); expr(f); camera(f,(3.5-.4*k,-9.3+.4*k,1.05),(1.0,3,1.75),23,-3+5*k,1.4,9)
elif SHOT=='g':    # another crossing, after sunset
    dusk((60,0,-40),.5,(.42,.24,.24),(.12,.13,.24),(.02,.035,.09),.8,.35); desert(veg=100); vista(); Tr=train(12,1.0,glare=1.3); G=[signal(-4.6,-4.9,F,0)]; lamp((-3.0,-7.5,3.4),260,1.0,(60,0,-20),(1,.62,.36))
    def frame(t,f): k=t/T; gone(f); [gate(g,f,1.5*sin(t*8)) for g in G]; rail(Tr,f,46-24.6*t,1.5); camera(f,(-4.0+.3*k,-10.2+.4*k,1.05),(-1.6,0,2.35),21,5-8*k,2+2.5*ss((t-1.4)/.3),8)
elif SHOT=='h':    # three hours go by on a clock
    dusk((62,0,-30),3.2); desert(cross=False,H=(20,40),veg=60); vista(); Tr=train(14,.3); e=empty('clk'); e.location=(3.9,-2.6,-.55); bk=flat('ck',(.02,.02,.022),.4,.3); wf=flat('cf',(.80,.77,.70),.5,em=.12); cyl((0,0,0),(0,0,2.7),.06,bk,e,20); cyl((0,-.10,3.2),(0,.10,3.2),.62,bk,e,64); cyl((0,-.115,3.2),(0,-.105,3.2),.56,wf,e,64); wh_=glow('cw',(.9,.05,.03),.8)
    for i in range(12): a=2*pi*i/12; o=box((.47*sin(a),-.120,3.2+.47*cos(a)),(.030,.008,.12 if i%3==0 else .07),bk,e); o.rotation_euler=(0,a,0)
    hh=empty('hh'); mh=empty('mh_'); [setattr(q,'parent',e) for q in(hh,mh)]; hh.location=(0,-.130,3.2); mh.location=(0,-.140,3.2); box((0,0,.13),(.045,.008,.30),bk,hh); box((0,0,.19),(.026,.008,.44),wh_,mh); cyl((0,-.155,3.2),(0,-.13,3.2),.03,bk,e,20)
    def frame(t,f): k=t/T; gone(f); q=t/T; hh.rotation_euler=(0,rad(-60+90*q),0); mh.rotation_euler=(0,rad(1080*q),0); key(hh,f,'rotation_euler'); key(mh,f,'rotation_euler'); rail(Tr,f,-4-30*t,1.5); camera(f,(2.9+.25*k,-6.3+.3*k,1.75),(3.35,-2.6,2.42),27,-4+6*k,1.6,6)
elif SHOT=='i':    # the bells are ringing
    dusk(); desert(); vista(); Tr=train(6,.5); C=car(PALE); G=signal(3.4,-4.9,F,180); flutter(F,.015)
    def frame(t,f): k=t/T; across(C,f); gate(G,f,0); rail(Tr,f,90-22*t); q=ss((t-.55)/.25); go(std(t,.05,la=(.32,-.22,1.0),ra=(-.32,-.2,1.0),look=(-2,0,44-60*q),tor=(6,0,10-14*q),x=2.0,y=-3.0,rz=12),f); scared(f,.95,.35+.2*q,blink(t,.6)); eyes(f,.12*(1-q)-.05*q,0); camera(f,(1.52+.1*k,-4.65+.15*k,1.50),(1.98,-3,1.56),27,-4+6*k,1.8,4)
elif SHOT=='j':    # out of the side window
    dusk(e=2.6); desert(veg=80); vista(); Tr=train(6,.8,glare=1.7); C=car(PALE); inrig(C); cabin(.7); hide([C.win['l']])
    def frame(t,f): k=t/T; go(sit(t,y=.75,la=(.52,-.28,.95),ra=(.24,-.28,.95)),f); hide(HERO); expr(f); across(C,f,1); rail(Tr,f,40-22*t); camera(f,W_((.10,.02,1.20)),W_((3.0,.15-.1*k,1.35)),19,-5+7*k,2.6,7)
else:              # k: toward it, or away?
    dusk(); desert(); vista(); Tr=train(6,.5); C=car(PALE); G=[signal(-4.6,4.9,F,0)]; flutter(F,.02)
    def frame(t,f):
        k=t/T; across(C,f); [gate(g,f,2*sin(t*9)) for g in G]; rail(Tr,f,12-4.2*t,2); q=ss((t-.12)/.22)-ss((t-.72)/.26)*2; go(std(t,.05,la=(.38,-.20,1.0),ra=(-.38,-.20,.98),look=(-2,0,-40*q),tor=(6,0,-14*q),x=.62,y=-2.25,rz=0),f); scared(f,1,.5,blink(t,.62)); eyes(f,-.12*q,0); camera(f,(-.02-.1*k,-6.1+.1*k,1.20),(.14,0,2.0),30,-3*(1-k)-4*k,2.2,6)
s.cycles.transparent_max_bounces=32
for f in range(-1,F+2): frame(f/FPS,f)
after(); render(F,per)
