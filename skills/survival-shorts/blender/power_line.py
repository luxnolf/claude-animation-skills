"""A live power line on your car, 33 shots.  python power_line.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
ST=dict(A=0,B=1.12,C=2.45,D=3.98,E=6.38,F=8.05,G=9.5,H=11.66,I=13.25,J=14.85,K=16.76,L=18.2,M=19.95,N=21.25,O=23.65,P=25.33,Q=27.02,R=28.38,S=29.66,T=31.26,U=32.5,V=33.74,W=36.6,X=38.36,Y=40.22,Z=42.14,a=43.82,b=46.3,c=48.2,d=49.66,e=51.08,f=53.16,g=55.0,end=56.6)
_k=list(ST); FRAMES={k:round(ST[_k[i+1]]*30)-round(ST[k]*30) for i,k in enumerate(_k[:-1])}
SHOT=sys.argv[1]; BLEND='friend.blend' if SHOT=='c' else 'betty.blend' if SHOT=='d' else 'nora.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'air.py')).read()); exec(open(os.path.join(HERE,'carstage.py')).read()); exec(open(os.path.join(HERE,'wirestage.py')).read()); F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; after=lambda:None; CORAL=(.60,.13,.07); YEL=(.52,.30,.02)
if BLEND=='nora.blend': dress(CORAL,(.035,.045,.075))
LV=[]; per=lambda t,f:[q.set(t,f) for q in LV]
def scene(inside=True,fire_=0,line=True,opened=False,rainy=True,light=260):
    global C,WM; street(); lean(); C=car(YEL,inside); inrig(C); belt(C) if (inside and not opened) else None; WM=downed(C) if line else None; opendoor(C) if opened else None
    if light: arclight((-.55,-1.9,1.25),F,light,.10,1); arclight((-1.62,-2.95,.30),F,light*.7,.08,2)
    if rainy: rain(F)
    if fire_: fire((0,-1.55,.90),F,fire_,1); smokeup((0,-1.5,1.25),F,18,1.9,1.7,(.55,2.4),(.060,.055,.060),.6)
    if line: LV.append(Bolts([lambda t:((-.38,-1.65,.92),(-.62+.1*sin(t*9),-1.88,.80)),lambda t:((-.55,-2.12,.80),(-.40,-2.29+.05*sin(t*7),.52)),lambda t:((-1.65,-2.92,.03),(-1.95+.12*sin(t*8),-3.15,.02)),lambda t:((-1.60,-2.95,.03),(-1.32,-2.70+.1*sin(t*11),.03)),lambda t:((-1.65,-2.92,.05),(-1.72,-3.0,.30+.08*sin(t*13)))],.0065,.10))
def spk(p,n=22,gap=.10,v=2.2,push=(0,-.3,1.3),t0=0): sparks([(t0+gap*i,p,n,v,push,.02) for i in range(int((T-t0)/gap)+1)],F,(.003,.010),1.2)
def inside_(e=1,arc=1): C.ws.hide_render=True; lamp((.25,-.62,1.36),4.5*e,.3,(48,0,14),(1,.86,.70)); lamp((-.55,-.3,1.38),2.6*e,.35,(35,-30,0),(.62,.80,1)); lamp((.1,-1.7,1.45),70*arc,.5,(68,0,0),ARC)
LINE=lambda t,h=0:WM(t,h)
def still(t,h=0):
    [q.set(t,int(t*FPS)) for q in LV]; WM(t,h) if WM else None
if SHOT=='A':      # it lands
    scene(); spk((-.50,-1.95,.88),46,.12,3.4,(-.2,-.6,2.0),-.24); sparks([(-.10,(-.4,-1.7,.95),160,4.6,(0,-.6,2.6),.12),(.02,(.1,.2,1.56),60,3.2,(0,0,2),.08)],F,(.003,.013),1.3); arclight((-.3,-1.7,1.5),F,420,.2,4,(-1,.45))
    def frame(t,f): k=t/T; go(sit(t,la=(.62,-.40,1.18),ra=(.16,-.42,1.16),tor=(-8,0,0),look=(0,0,-6)),f); scared(f,1,.8); eyes(f,-.1,0); pose(C,f,(0,0,-.045*exp(-t*5)*cos(t*22)),1.2*exp(-t*4)*sin(t*20),0,0); camera(f,(-2.5+.4*k,-5.3+.7*k,1.75),(.35,-.3,1.02),27,-5+5*k,1.8+6*exp(-t*5),6)
    per=lambda t,f:still(t,.10*max(0,1-t/.10))
elif SHOT=='B':    # her face, lit blue
    scene(); inside_(.62,1.0)
    def frame(t,f): k=t/T; j=exp(-t*3); go(sit(t,la=(.60,-.36,1.10),ra=(.18,-.38,1.08),tor=(-6-6*j,0,0),look=(-4+4*nz(t,4,1),0,-10+20*k)),f); scared(f,1,.65+.2*nz(t,6,1),blink(t,.7)); eyes(f,.1*sin(t*4),.05); camera(f,(.13+.04*k,-.74,1.17),(.38,.06,1.12),38,-4+7*k,1.6,3.4)
    per=lambda t,f:still(t)
elif SHOT=='C':    # in, or out: the door from outside
    scene(); inside_(.9); C.ws.hide_render=False; volts(F,1.0,8)
    def frame(t,f): k=t/T; q=ss((t-.35)/.4); go(sit(t,la=(.44+.26*q,-.34,.96-.12*q),ra=(.2,-.30,.92),tor=(2,6*q,6*q),look=(6*q,0,14+22*sin(t*3.6))),f); scared(f,.85,.35,blink(t,.9)); eyes(f,.2*sin(t*3.6),-.1); camera(f,(3.1-.5*k,-1.5+.5*k,1.16),(.55,-.25,.96),34,5-8*k,1.2,5)
    per=lambda t,f:still(t)
elif SHOT in 'DS': # one foot reaches for the road
    scene(opened=True,fire_=.9 if SHOT=='S' else 0); volts(F,1.6,8,r0=.7); red=glow('redx',(.9,.015,.01),2.2); lamp((2.6,1.6,1.7),40,.5,(50,0,122),(.75,.85,1))
    def frame(t,f):
        k=t/T; q=(ss(t/1.7) if SHOT=='D' else .62*ss(t/.7)-.30*ss((t-.75)/.35)); door(C,f,62+2*sin(t*2)); o=(.50,.02,.575-RHZ); fz=.47-.355*q; P,m=sit(t,la=(.93,-.30,1.02),ra=(.50,-.22,.80),tor=(8,8,10),look=(18,8,24),x=.50,y=.06,lean=(0,4,34)); L=lambda p:tuple(np.array(p,float)-np.array(m.to_translation()))
        P=body((-8,4,42),(8,6,-6),(20,4,6),L((.98,-.42,1.0)),L((.42,-.35,.86)),L((1.06+.14*q,-.28,fz)),L((.72,-.56,.46)),curl=.6,kn=[(1.6,-1.2,RHZ+1.4),(.6,-2.6,RHZ+1.2)],toes=[(.75,-.6,-.30),(.4,-.8,.1)]); go((P,m),f); scared(f,.7,.3); eyes(f,0,-.3); camera(f,(2.7-.25*k,1.45-.2*k,.44+.05*k),(1.02,-.18,.42),30,-5+7*k,1,4)
    per=lambda t,f:still(t)
elif SHOT=='E':    # and the power takes her as its path
    scene(opened=True); volts(F,1.3,8,r0=.7); BL=(.16,.55,1.0); lamp((3.2,1.8,2.0),80,.5,(52,0,122),(.7,.85,1))
    LV.append(Current([(1.50,-.62,.97),(1.52,-.52,1.05),(1.54,-.34,1.20),(1.56,-.12,1.36),(1.56,.06,1.30),(1.57,.08,.95),(1.62,.20,.55),(1.64,.20,.10),(1.9,.4,.03),(3.0,1.3,.03)],F,7,2.4,(.20,.62,1.0),.020,.22,1.1,t0=.12))
    def frame(t,f):
        k=t/T; door(C,f,64); j=.012*sin(t*61)*ss((t-.3)/.1); P=body((4,0,0),(6+30*j,0,0),(-14,0,8+60*j),(.42+j,-.10,1.05),(-.56,-.04,.98),(.12,-.06,ANK),(-.10,.18,ANK+.10),curl=.8,toes=[(.1,-1,-.38),(-.1,-1,-.5)]); go((P,M.Translation((1.46,.06,0))@M.Rotation(rad(98),4,'Z')),f); pain(f,ss((t-.2)/.15),.7); eyes(f,0,0); camera(f,(4.5-.3*k,1.75-.3*k,1.05),(1.42,-.02,.86),30,5-8*k,1.4,6)
    hero.parent=None; per=lambda t,f:still(t)
elif SHOT=='F':    # from above: the street itself is live
    scene(light=330); volts(F,1.9,9.5,grow=lambda t:1.5+7*ss(t/1.1)); 
    def frame(t,f): k=t/T; go(sit(t),f); expr(f); eyes(f,0,0); camera(f,(2.2-1.2*k,-3.6+.6*k,10.6-.6*k),(0,-.2,0),29,-14+10*k,1,9)
    per=lambda t,f:still(t)
elif SHOT=='G':    # at road level
    scene(light=300); volts(F,2.0,10); spk((-1.62,-2.95,.05),24,.12,2.0,(-.4,-.8,1.3))
    def frame(t,f): k=t/T; go(sit(t,look=(4,0,20*sin(t*2)),la=(.60,-.35,1.05)),f); scared(f,.8,.3); eyes(f,0,0); camera(f,(-3.5+1.0*k,-6.9+.5*k,.30+.12*k),(-.2,-1.0,.62),26,6-9*k,1.2,8)
    per=lambda t,f:still(t)
elif SHOT=='H':    # and yet: nothing
    scene(); inside_(1.1,1.2)
    def frame(t,f): k=t/T; q=ss((t-.1)/.5); go(sit(t,la=(.56,-.30,.98+.03*sin(t*3)),ra=(.20,-.30,.98-.03*sin(t*3)),tor=(-2,0,0),look=(6*q,0,-24+44*ss((t-.2)/1.0)),curl=.15),f); face(0,{'mouth-open':.12,'eyebrows-left-up':.7*q,'eyebrows-right-up':.7*q,'eyebrows-left-inner-up':.6,'eyebrows-right-inner-up':.6,'eye-left-closure':blink(t,.9),'eye-right-closure':blink(t,.9)},f); eyes(f,-.2+.4*ss((t-.2)/.9),-.1); camera(f,(-.06+.10*k,-.76,1.18),(.36,.08,1.04),25,4-7*k,1,3.6)
    per=lambda t,f:still(t)
elif SHOT in 'IJ': # the tire does not save her
    scene(inside=False,light=300); volts(F,1.3,8,r0=.6); lamp((2.6,-2.6,1.2),26,.4,(65,0,45),(.8,.88,1)); go(sit(0),0); arclight((1.12,-1.55,.12),F,40 if SHOT=='I' else 45,.06,6); w0=(.93,-1.40,.33); n_=2 if SHOT=='I' else 5
    LV.append(Bolts([(lambda t,i=i:((.90,-1.38+.20*sin(i*2.1+t*3),.33-.20*abs(cos(i*1.3+t*2))),(1.02+.16*(i%3),-1.38+.34*sin(i*1.7+t*2.4),.015))) for i in range(n_)],.0045,.16,30,7,(.30,.60,1.0),5)); spk((1.05,-1.45,.03),14 if SHOT=='I' else 34,.12,1.7,(.7,-.2,1.0))
    def frame(t,f): k=t/T; (go(sit(t),f)); camera(f,(3.0-.3*k,-2.7+.25*k,.52),(.86,-1.38,.36),33,-4+6*k,1,4) if SHOT=='I' else camera(f,(2.05-.2*k,-1.85+.12*k,.20+.04*k),(.92,-1.38,.24),30,5-8*k,1.8,4)
    per=lambda t,f:still(t)
elif SHOT in 'KLM':# the metal shell carries it
    scene(light=220); volts(F,1.1,8) if SHOT=='M' else volts(F,.7,8); BL=(.10,.50,1.0); xs=lambda y,z:hullx(y,z)+.02
    PT=[[(.18,.35,1.56),(.52,.30,1.53),(.67,.27,1.45),(.78,.25,1.18),(.88,.24,.96),(xs(.2,.8),.22,.78),(xs(.2,.5),.21,.50),(.90,.6,.32),(.92,1.05,.30),(1.0,1.42,.10),(1.25,1.5,.02),(2.4,1.7,.02)],
        [(-.02,-.30,1.55),(.35,-.33,1.52),(.64,-.36,1.42),(.76,-.72,1.18),(.85,-1.0,.98),(xs(-1.1,.78),-1.1,.78),(xs(-1.2,.72),-1.38,.74),(1.02,-1.38,.34),(1.05,-1.40,.05),(1.4,-1.5,.02),(2.6,-1.9,.02)],
        [(-.38,-1.65,.93),(.1,-1.75,.92),(.55,-1.85,.86),(xs(-1.9,.7),-1.92,.70),(xs(-1.9,.45),-1.86,.45),(1.02,-1.6,.12),(1.5,-2.2,.02),(2.4,-3.0,.02)],
        [(.18,.35,1.56),(-.3,.32,1.54),(-.67,.27,1.45),(-.80,.25,1.15),(-.92,.22,.75),(-.95,-.6,.35),(-1.02,-1.38,.08),(-2.4,-1.7,.02)]]
    for i,p in enumerate(PT): LV.append(Current(p,F,6,2.2,BL,.016,.26,1.0,t0=(.05+.15*i if SHOT=='K' else -1)))
    inside_(.7,.3); C.ws.hide_render=False
    def frame(t,f):
        k=t/T; go(sit(t,la=(.50,-.10,.70),ra=(.26,-.10,.70),look=(0,0,20*sin(t*1.6)),tor=(-2,0,0),curl=.3),f); face(0,{'eyebrows-left-inner-up':.6,'eyebrows-right-inner-up':.6,'mouth-open':.12,'eye-left-closure':blink(t,.6),'eye-right-closure':blink(t,.6)},f); eyes(f,.15*sin(t*1.6),.05)
        if SHOT=='K': camera(f,(3.4-.5*k,-3.3+.4*k,2.55-.2*k),(.25,-.25,1.10),29,-6+8*k,1,6)
        elif SHOT=='L': camera(f,(4.7-.6*k,-1.6+1.6*k,1.35),(.25,-.15,.86),27,4-6*k,1,7)
        else: camera(f,(3.3-.2*k,-3.6+.4*k,.34),(.85,-.9,.42),28,-4+7*k,1.2,6)
    per=lambda t,f:still(t)
elif SHOT=='N':    # stay in and call
    scene(); inside_(1.1,1.0); ph=box((0,0,0),(.074,.155,.010),flat('phn',(.012,.012,.014),.2,coat=1),None,.012); sc_=box((0,0,-.006),(.066,.140,.002),glow('phs',(.55,.75,1),2.2),ph); ph.rotation_mode='QUATERNION'
    def frame(t,f):
        k=t/T; q=ss(t/.35); hx=.505; P,m=sit(t,la=(hx-.02,.03-.12*(1-q),1.10-.12*(1-q)),ra=(.24,-.28,.88),tor=(0,0,0),look=(2,-6*q,-10+8*sin(t*1.7)),curl=.55,el=[(.75,-.75,RHZ-.1),(-.55,.1,.3+RHZ-.2)]); go((P,m),f); sp_=.18+.32*abs(sin(t*8.5))*(.6+.4*sin(t*2.3)); scared(f,.45,sp_,blink(t,.8,1.9)); eyes(f,-.1,0)
        h=m@P.get('hand_l'); hd=m@P.get('head')@REST['head'].inverted()@V((.108,-.03,TOP-.005)); ph.location=hd; ph.rotation_quaternion=(m@P.get('head')).to_quaternion()@REST['head'].to_quaternion().inverted()@Q((0,1,0),rad(82))@Q((0,0,1),rad(18)); key(ph,f,'location','rotation_quaternion'); camera(f,(.04+.10*k,-.78,1.17),(.40,.06,1.06),26,-4+6*k,.9,3.8)
    per=lambda t,f:still(t)
elif SHOT=='O':    # keep back
    scene(light=300); volts(F,1.7,8.5); inside_(1,.6); C.ws.hide_render=False; g=guest('hero2.blend'); who(g); Kc=[o for o in g.children if o.name.split('.')[0]=='clothes'][0]; recolor(Kc,(.05,.12,.22),(.10,.09,.07)); who(hero)
    def frame(t,f):
        k=t/T; go(sit(t,la=(.66,-.16,1.22+.02*sin(t*9)),ra=(.2,-.28,.88),tor=(0,4,12),look=(0,0,52),curl=.0,el=[(.6,.1,.4+RHZ),(-.55,.1,.3+RHZ-.2)]),f); scared(f,.6,.3+.3*abs(sin(t*8))); eyes(f,.2,0); who(g); a=ss(t/.65); st=(1-a); ph=t*10; P=body((0,0,0),(8*st-7*a,0,0),(6,0,0),(.30+.10*a,-.40,1.10+.18*a),(-.30-.10*a,-.42+.3*st*sin(ph),1.08+.20*a),(.13,-.12+.42*st*sin(ph),ANK+.12*st*max(0,cos(ph))),(-.13,.10-.42*st*sin(ph),ANK+.12*st*max(0,-cos(ph))),curl=.1,toes=[(.12,-1,-.38),(-.12,-1,-.38)]); put(P,f,M.Translation((5.35+1.1*(1-ss(t/.7)),-2.4-1.0*(1-ss(t/.7)),0))@M.Rotation(rad(-62),4,'Z')); scared(f,.7,.4); eyes(f,0,-.1); who(hero); camera(f,(7.2-.3*k,-5.2+.2*k,1.75),(3.3,-1.4,.98),25,3-5*k,1.1,8)
    per=lambda t,f:still(t)
elif SHOT=='P':    # something burns
    scene(light=350); inside_(1.0,.6); smokeup((.05,-.74,.92),F,11,.42,1.5,(.10,.55),(.30,.29,.30),.42,3,drift=(.10,.30)); fl=lamp((.0,-1.5,1.35),20,.5,(75,0,0),(1,.45,.14)); 
    for f in range(-1,F+2): fl.data.energy=60*ss((f/FPS-.7)/.6); fl.data.keyframe_insert('energy',frame=f)
    def frame(t,f): k=t/T; q=ss((t-.45)/.35); go(sit(t,la=(.58,-.28,.92),ra=(.20,-.26,.92),tor=(6*q,0,0),look=(10*q-6*(1-q),0,-14*q)),f); d=fear(.8*q,.4*q); d['nose-compression']=.8*(1-q)*(.5+.5*sin(t*16)); face(0,{**d,'eye-left-closure':blink(t,.4),'eye-right-closure':blink(t,.4)},f); eyes(f,-.1*q,-.1*q); camera(f,(-.08+.08*k,-.76,1.20),(.34,.04,1.04),23,4-6*k,1.1,3.8)
    per=lambda t,f:still(t)
elif SHOT=='Q':    # the car is on fire
    scene(fire_=1.15,light=300); inside_(1,.2); C.ws.hide_render=False; volts(F,.8,8); sparks([(.1*i,(.0,-1.5,1.3),8,1.0,(0,.2,2.0),.25) for i in range(16)],F,(.003,.009),1)
    def frame(t,f): k=t/T; go(sit(t,la=(.56,-.10,1.12),ra=(.18,-.12,1.12),tor=(-10,0,0),look=(0,0,8*sin(t*5))),f); scared(f,1,.7); eyes(f,0,0); camera(f,(2.6-.6*k,-5.5+.7*k,1.05),(.05,-1.0,1.28),25,-5+8*k,1.5,6)
    per=lambda t,f:still(t)
elif SHOT=='R':    # firelight on her face
    scene(fire_=1.0,light=120); C.ws.hide_render=True; lamp((.1,-1.0,1.35),16,.4,(80,0,-10),(1,.46,.14)); lamp((-.55,-.3,1.38),1.6,.35,(35,-30,0),(.62,.80,1)); smokeup((.0,-.70,.95),F,9,.4,1.4,(.10,.5),(.20,.14,.10),.35,5,drift=(.1,.3))
    def frame(t,f): k=t/T; q=ss((t-.35)/.3); go(sit(t,la=(.55+.1*q,-.28,.94-.08*q),ra=(.2,-.3,.92),tor=(-4,0,6*q),look=(0,0,-12+44*q)),f); scared(f,1,.5+.2*nz(t,5,1),blink(t,.38)); eyes(f,-.1+.3*q,0); camera(f,(.14+.03*k,-.74,1.17),(.38,.05,1.10),32,3-6*k,1.4,3.4)
    per=lambda t,f:still(t)
elif SHOT in 'TU': # jump clear, feet together
    scene(fire_=1.0,opened=True,light=350); volts(F,1.5,8,r0=.7); lamp((4.2,1.8,2.4),130,.8,(50,0,118),(.75,.85,1)); hero.parent=None; TJ=.42 if SHOT=='T' else -.30; W_=flat('spl',(.55,.65,.75),.1,em=.15); bits([(TJ+.52,(2.06,-.25,.02),60,1.5,(0,0,1.3),.10)],F,[W_],size=(.003,.012),stretch=.6)
    def frame(t,f):
        k=t/T; door(C,f,68); u=clamp((t-TJ)/.52); cr=.16*ss((t+.1)/.4)*(1-ss((t-TJ)/.08)); ld=.20*ss((t-TJ-.50)/.08)*(1-.75*ss((t-TJ-.62)/.4)); x=.98+1.08*u; z=.36*(1-u)+.95*u*(1-u)*1.25; tk_=.16*sin(pi*u); dz=cr+ld
        P=body((6*dz/.2,0,0),(14*dz/.2+6,0,0),(8,0,0),(.17,-.26,1.02-dz*.9),(-.15,-.28,.98-dz*.9),(.062,.02,ANK+dz+tk_),(-.062,.02,ANK+dz+tk_),curl=.55,el=[(.9,-.2,.7),(-.9,-.2,.7)],toes=[(.03,-1,-.38-.5*tk_*4),(-.03,-1,-.38-.5*tk_*4)]); go((P,M.Translation((x,-.25,z-dz))@M.Rotation(rad(72),4,'Z')),f); scared(f,.8,.4); eyes(f,0,-.2)
        if SHOT=='T': camera(f,(4.9-.4*k,2.1-.3*k,.95),(1.45,-.3,.98),27,-5+8*k,1.4,6)
        else: camera(f,(3.5-.2*k,1.15-.15*k,.24+.05*k),(2.0,-.25,.26),31,5-8*k,1.5+3*exp(-abs(t-.22)*7),4)
    per=lambda t,f:still(t)
elif SHOT in 'VWX':# two feet, two voltages
    scene(fire_=.9,light=350); volts(F,2.6,9,sp=.0 if SHOT!='V' else .25,per_=1.05,ax=(1,1.2)); hero.parent=None; lamp((3.4,-2.6,2.0),70,.7,(52,0,45),(.8,.88,1)); X0=3.35; hot=(1.0,.40,.03); red=glow('redx',(1,.05,.01),2.6); og=glow('ogx',(1,.62,.08),2.6); A_=[arrow(red,.30),arrow(og,.30)]
    ank=lambda t:(X0-.36,X0+.36)
    if SHOT!='V': LV.append(Current([(X0-.9,-.3,.02),(X0-.40,-.3,.05),(X0-.33,-.30,.12),(X0-.27,-.35,.45),(X0-.12,-.30,.82),(X0,-.30,.92),(X0+.12,-.30,.82),(X0+.27,-.35,.45),(X0+.33,-.30,.12),(X0+.40,-.3,.05),(X0+.95,-.3,.02)],F,8,1.9,(.20,.62,1.0),.018,.20,1.1,t0=.35 if SHOT=='W' else -1))
    def frame(t,f):
        k=t/T; go(sit(0),f) if 0 else None; a=ss((t-.3)/.5) if SHOT=='V' else 1; j=.010*sin(t*57)*(SHOT!='V'); sp_=.10+.26*a; P=body((0,0,0),(8+30*j,0,0),(14,0,0),(.42+j,-.18,1.02),(-.42,-.18+j,1.02),(sp_,.0,ANK+.05*sin(pi*a)*(SHOT=='V')),(-sp_,.0,ANK),curl=.5,toes=[(.30,-1,-.38),(-.30,-1,-.38)]); dz=.10*a; P=body((0,0,0),(8+30*j,0,0),(14,0,0),(.36+j,-.16,.93-dz),(-.36,-.16+j,.93-dz),(sp_,.0,ANK+dz+.06*sin(pi*a)*(SHOT=='V')),(-sp_,.0,ANK+dz),curl=.5,toes=[(.30,-1,-.38),(-.30,-1,-.38)]); go((P,M.Translation((X0,-.3,-dz))),f); (scared(f,.7,.3) if SHOT=='V' else pain(f,.8,.5)); eyes(f,0,-.4)
        for i,o in enumerate(A_): sx=(-1,1)[i]; aim_arrow(o,f,(X0+sx*.36,-.62,.62-.05*abs(sin(t*6))),(0,0,-1),(1.7 if i==0 else 1.0)*ss((t-.9-.35*i)/.2)*(SHOT=='V'))
        if SHOT=='V': camera(f,(X0+.5-.5*k,-3.15+.2*k,.62),(X0,-.3,.34),31,-4+6*k,1,5)
        elif SHOT=='W': camera(f,(X0-.6+.5*k,-3.7+.2*k,.80),(X0,-.3,.62),29,4-6*k,1.2,5)
        else: camera(f,(X0+1.4-.4*k,-2.6+.2*k,.36),(X0,-.3,.52),27,-6+8*k,1.5,5)
    per=lambda t,f:still(t)
elif SHOT in 'YZ': # hop, both feet at once, well away
    scene(fire_=1.25,light=300); volts(F,1.5,9.5); hero.parent=None; lamp((3.2,-12.5,3.2) if SHOT=='Z' else (4.0,-7.4,2.4),150,1.0,(55,0,15),(.78,.87,1)); HP_=.46; W_=flat('spl',(.55,.65,.75),.1,em=.15)
    yb=(lambda t:-1.6-2.05*t) if SHOT=='Y' else (lambda t:-7.6-2.05*t); q_=lambda t:(t/HP_)%1
    bits([(HP_*i,(1.9,yb(HP_*i),.02),26,1.1,(0,-.3,1.0),.08) for i in range(int(T/HP_)+1)],F,[W_],size=(.003,.010),stretch=.6)
    def frame(t,f):
        k=t/T; i=int(t/HP_); u=q_(t); y=yb(HP_*(i+ss(clamp((u-.12)/.76)))); air_=clamp((u-.12)/.76); z=.55*air_*(1-air_); dz=.10*(1-ss(u/.14)*(1)+ss((u-.86)/.14)); dz=.10*(1-sin(pi*u)**.5); P=body((4,0,0),(10+30*dz,0,0),(2,0,4*sin(t*3)),(.20,-.30,1.16-dz),(-.18,-.32,1.13-dz),(.062,.02,ANK+dz+.10*sin(pi*air_)),(-.062,.02,ANK+dz+.10*sin(pi*air_)),curl=.6,el=[(.9,-.1,.7),(-.9,-.1,.7)],toes=[(.03,-1,-.38-.7*sin(pi*air_)),(-.03,-1,-.38-.7*sin(pi*air_))]); go((P,M.Translation((1.9,y,z-dz))),f); scared(f,.7,.35,blink(t,.6)); eyes(f,0,0)
        if SHOT=='Y': camera(f,(2.7-.6*k,-8.2+.0*k,.70),(1.55,y*.6-1.0,.95),25,4-6*k,1.3,6)
        else: camera(f,(4.4-.6*k,-15.6+.3*k,2.6),(1.15,-7.2,.85),31,-3+4*k,1.0,9)
    per=lambda t,f:still(t)
elif SHOT in 'ab': # Ohio, 2018: poles come down across a line of cars
    day(120,(58,0,-60),1.3); BG.inputs[1].default_value=.42; street(1,False,True,False); hide(HERO); rain(F,(0,-4,2.4),(6,6,3.4),200,.22); fill(.35,(70,0,20),(.8,.9,1)); COLS=[(.30,.32,.34),(.035,.10,.30),(.60,.60,.58),(.05,.16,.09),(.42,.02,.02)]; CS=[car(c_,False) for c_ in COLS]; YS=[-6.4,-.2,6.0,12.2,18.4]; [pose(q,0,(0,y,0)) for q,y in zip(CS,YS)]; PL=[pole(5.5,y+1.0,9.0) for y in(-9,.6,10.2,19.8)]; wr=flat('wirep',(.012,.012,.013),.5); WR=[Cable(.018,wr,30,8) for _ in range(9)]
    t0=lambda i:(.45+.28*i) if SHOT=='a' else -.95+.28*i
    def ang(i,t): u=max(0,t-t0(i)); th=4+.0*u+34*u*u+30*u; mx=79.5-1.0*(i%2); b=th if th<mx else mx-2.2*abs(sin((u)*9))*exp(-(u-.9)*3.5); return b
    topw=lambda i,t,q:(lambda a:(5.5-(9.0-.3)*sin(a)+q*cos(a),PL[i].location.y-.12,(9.0-.3)*cos(a)+q*sin(a)))(rad(ang(i,t)))
    B_=Bolts([(lambda t,i=i:((lambda p:(p,(p[0]+.5*sin(t*9+i),p[1]-.4,max(.1,p[2]-.7))) )((.4-.3*i%1,PL[i].location.y-.3,1.45)) if t>t0(i)+1.02 and t<t0(i)+1.9 else None)) for i in range(4) for _ in(0,1)],.010,.14,26,16); LV.append(B_); sparks([(t0(i)+1.02+.10*j,(.3,PL[i].location.y-.2,1.6),44,3.6,(0,-.4,2.2),.25) for i in range(4) for j in range(3)],F,(.006,.020),1.2)
    [arclight((.2,PL[i].location.y-.6,2.2),F,900,.2,i,(t0(i)+1.02,t0(i)+1.6)) for i in range(4) if t0(i)+1.6>0]
    def frame(t,f):
        k=t/T
        for i,e in enumerate(PL): e.rotation_euler=(rad(3*sin(i)),rad(-ang(i,t)),0); key(e,f,'rotation_euler')
        for i,(q,y) in enumerate(zip(CS,YS)): j=sum(exp(-max(0,t-t0(m_)-1.02)*5)*(t>t0(m_)+1.02)*exp(-abs(PL[m_].location.y-y)*.5) for m_ in range(4)); pose(q,f,(0,y,-.05*j*cos(t*24)),1.0*j*sin(t*22),0,0)
        camera(f,(-3.9+.5*k,-15.0+1.2*k,1.7),(1.1,-1.5,2.3),24,-3+5*k,1.4,9) if SHOT=='a' else camera(f,(-4.6+.6*k,-13.2+.8*k,3.3),(.6,-2.6,1.0),27,4-6*k,2.2,8)
    def per(t,f):
        [q.set(t,f) for q in LV]
        for i in range(3):
            for j,q in enumerate((-1.05,.15,1.05)): p0,p1=np.array(topw(i,t,q)),np.array(topw(i+1,t,q)); u=np.linspace(0,1,18)[:,None]; P=p0+(p1-p0)*u; P[:,2]-=(2.4*u*(1-u))[:,0]*(1+.3*sin(t*5+j)); P[:,2]=np.maximum(P[:,2],.03); WR[i*3+j].set(P)
elif SHOT in 'cd': # they wait
    day(120,(58,0,-60),1.6); BG.inputs[1].default_value=.55; street(1,False,True,False); C=car((.035,.10,.30) if SHOT=='c' else (.60,.60,.58)); inrig(C); belt(C); C.ws.hide_render=True; lamp((.25,-.80,1.40),14,.3,(56,0,10),(1,.95,.9)); lamp((-.55,-.3,1.38),6,.35,(35,-30,0),(.72,.85,1)); PB(bpy.data.materials['scr']).inputs['Emission Strength'].default_value=.03; PB(bpy.data.materials['scr']).inputs['Base Color'].default_value=(.01,.012,.015,1); wr=flat('wirep',(.012,.012,.013),.5); P0=pole(5.5,2.4,9); P0.rotation_euler=(0,rad(-79),0); [tube([(1.2,3.2+q,1.7),(.9,1.6+q,1.25),(1.3,0+q*.3,1.12),(1.6,-1.4,.6),(2.0,-3,.05)],.016,wr,None,60) for q in(0,.5)]; dress((.20,.21,.24),(.03,.035,.05)) if SHOT=='c' else dress((.08,.20,.16),(.05,.05,.06))
    if SHOT=='d': g=guest('office.blend'); inrig(C,g); who(g); recolor([o for o in g.children if o.name.split('.')[0]=='clothes'][0],(.16,.13,.10),(.04,.04,.05)); who(hero)
    def frame(t,f):
        k=t/T
        if SHOT=='c': go(sit(t,la=(.55,-.06,.72),ra=(.24,-.06,.72),tor=(-3,0,0),look=(-4,0,26*ss(t/.5)-20*ss((t-.75)/.4)),curl=.3),f); face(0,{'mouth-open':.05,'eyebrows-left-inner-up':.7,'eyebrows-right-inner-up':.7,'eye-left-closure':blink(t,.55,1.2),'eye-right-closure':blink(t,.55,1.2)},f); eyes(f,.25*ss(t/.4)-.2*ss((t-.75)/.3),0); camera(f,(-.10+.10*k,-.76,1.18),(.37,.08,1.04),25,-3+5*k,.8,4)
        else:
            go(sit(t,la=(.50,-.10,.74),ra=(.12,-.06,.70),look=(0,0,-22-8*sin(t*2)),curl=.3),f); face(0,{'mouth-corner-puller':.15,'eyebrows-left-inner-up':.6,'eyebrows-right-inner-up':.6,'eye-left-closure':blink(t,.6),'eye-right-closure':blink(t,.6)},f); eyes(f,-.2,0); who(g); go(sit(t,x=-.38,la=(-.10,-.05,.70),ra=(-.52,-.08,.74),look=(0,0,24+4*sin(t*2)),curl=.3),f); face(0,{'eyebrows-left-inner-up':.4,'eyebrows-right-inner-up':.4,'mouth-open':.15+.2*abs(sin(t*8)),'eye-left-closure':blink(t,.9),'eye-right-closure':blink(t,.9)},f); eyes(f,.2,0); who(hero); camera(f,(.02-.04*k,-1.02+.06*k,1.24),(0,.25,1.08),16,2-4*k,.8,5)
elif SHOT=='e':    # everyone out, everyone fine
    day(70,(56,0,-46),3.0); BG.inputs[1].default_value=.85; street(1,False,True,False); CS=[car(c_,False) for c_ in((.30,.32,.34),(.035,.10,.30),(.60,.60,.58))]; [pose(q,0,(1.2,y,0),0,0,0) for q,y in zip(CS,(4.5,10.8,17.2))]; PL=pole(5.5,12.0,9); PL.rotation_euler=(0,rad(-79),0)
    CA=[('friend.blend',(.20,.21,.24),(.03,.035,.05),-1.0,.2),('betty.blend',(.08,.20,.16),(.05,.05,.06),-.30,-.35),('office.blend',(.16,.13,.10),(.04,.04,.05),.38,.1),('prof.blend',(.10,.13,.22),(.08,.07,.06),1.06,-.15),('girl.blend',None,None,.05,-1.05),('hero2.blend',(.30,.10,.04),(.05,.06,.09),-1.70,.35),('driver.blend',(.32,.24,.05),(.06,.07,.11),1.76,.25)]; G=[]
    for nm,a_,b_,x,y in CA:
        g=guest(nm); who(g)
        if a_: recolor([o for o in g.children if o.name.split('.')[0]=='clothes'][0],a_,b_)
        G.append((g,x,y,.74 if nm=='girl.blend' else 1))
    who(hero); hide(HERO)
    def frame(t,f):
        k=t/T
        for i,(g,x,y,h) in enumerate(G):
            who(g); ph=t*5.6+i*1.9; sp_=.24; hh=REST['head'].to_translation().z/1.55; hz_=REST['thigh_l'].to_translation().z; A=REST['foot_l'].to_translation().z; P=body((0,0,3*sin(ph)),(3,0,-4*sin(ph)),(-2,0,10*sin(t*1.3+i*2)),(.27*hh,-.05-.18*sin(ph)*hh,.84*hh),(-.27*hh,-.05+.18*sin(ph)*hh,.84*hh),(.09,sp_*sin(ph)*hh,A+.10*max(0,cos(ph))*hh),(-.09,-sp_*sin(ph)*hh,A+.10*max(0,-cos(ph))*hh),curl=.35,toes=[(.08,-1,-.36),(-.08,-1,-.36)]); put(P,f,(x,y+.3-1.02*t,-.012)); smile(f,.75,.25*max(0,sin(t*3+i)),blink(t,.5+.23*i,1.6)); eyes(f,.1*sin(t+i),0)
        camera(f,(.7-.6*k,-5.6-.5*k,1.35),(0,-.6-.9*t,1.12),27,-3+5*k,1.0,6)
elif SHOT in 'fg': # so: in, or out?
    scene(light=300); volts(F,1.6,8.5); inside_(1,.6); C.ws.hide_render=SHOT=='g'; spk((-.50,-1.95,.88),20,.14,2.4,(-.2,-.4,1.6))
    if SHOT=='g': PB(bpy.data.materials['scr']).inputs['Emission Strength'].default_value=.03; PB(bpy.data.materials['scr']).inputs['Base Color'].default_value=(.01,.012,.015,1); lamp((-.2,-.2,1.3),2.2,.3,(60,0,-70),(.8,.9,1))
    def frame(t,f):
        k=t/T
        if SHOT=='f': go(sit(t,la=(.62,-.35,1.08),ra=(.18,-.36,1.06),look=(0,0,14*sin(t*2.4)),tor=(-4,0,0)),f); scared(f,.9,.35,blink(t,.8)); eyes(f,.1*sin(t*2.4),0); camera(f,(-3.5+1.5*k,-5.3+.2*k,1.5),(0,-.7,.92),26,5-8*k,1.2,7)
        else: q=ss(t/.55)*(.86+.08*sin(t*3)); go(sit(t,la=(.42+.255*q,-.34-.05*q,.95-.12*q),ra=(.20,-.28,.90),tor=(3,5*q,10*q),look=(8,2,10+26*sin(t*2.6))),f); scared(f,.95,.3,blink(t,.5)); eyes(f,.25*sin(t*2.6),-.05); camera(f,(-.03+.08*k,-.74,1.17),(.47,.02,1.02),21,-5+8*k,1.2,4)
    per=lambda t,f:still(t)
s.cycles.transparent_max_bounces=24
for f in range(-1,F+2): frame(f/FPS,f)
after(); render(F,per)
