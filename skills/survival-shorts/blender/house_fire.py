"""A fire on the other side of your bedroom door: open it or not? 32 shots.  python house_fire.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
ST=dict(A=0,B=1.28,C=2.92,D=4.48,E=6.06,F=8.76,G=10.2,H=11.6,I=13.9,J=15.0,K=17.2,L=18.4,M=19.36,N=21.2,O=23.04,P=24.86,Q=26.08,R=27.84,S=29.1,T=31.34,U=33.6,V=35.9,W=38.16,X=40.06,Y=40.86,Z=42.06,a=43.28,b=45.24,c=47.58,d=49.58,e=51.92,f=54.0,end=56.8)
_k=list(ST); FRAMES={k:round(ST[_k[i+1]]*30)-round(ST[k]*30) for i,k in enumerate(_k[:-1])}
SHOT=sys.argv[1]; BLEND='lily.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
for _f in('air.py','carstage.py','stormstage.py','firestage.py'): exec(open(os.path.join(HERE,_f)).read())
F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; after=lambda:None; hero.parent=None
dress((.50,.56,.60),(.055,.075,.16)); bpy.data.objects['shoes'].data.materials[0]=flat('sock',(.55,.53,.50),.9)
for _v,_n in[(v,v.normal.copy()) for v in bpy.data.objects['shoes'].data.vertices]:   # the sock's leg goes under the trousers
    _z=(bpy.data.objects['shoes'].matrix_world@_v.co).z; _v.co-=_n*.022*min(1,max(0,(_z-.10)/.05))
print('SOCK',min((bpy.data.objects['shoes'].matrix_world@v.co).z for v in bpy.data.objects['shoes'].data.vertices),max((bpy.data.objects['shoes'].matrix_world@v.co).z for v in bpy.data.objects['shoes'].data.vertices),bpy.data.objects['shoes'].data.shape_keys)
RC=lambda e=.5:glow('redf',(.95,.02,.01),e); GC=lambda e=.7:glow('grn',(.03,.70,.14),e); BC=lambda e=.9:glow('blu',(.04,.34,1),e)
def farrow(mat,l=1.0):
    bpy.ops.mesh.primitive_cylinder_add(radius=.075*l,depth=l*.62,location=(0,0,l*.31),vertices=28); a=bpy.context.object; bpy.ops.mesh.primitive_cone_add(radius1=.20*l,depth=l*.40,location=(0,0,l*.80),vertices=36); b=bpy.context.object; a.select_set(True); b.select_set(True); bpy.context.view_layer.objects.active=b; bpy.ops.object.join(); b.data.materials.clear(); b.data.materials.append(mat); bpy.ops.object.shade_smooth_by_angle(); s.cursor.location=(0,0,0); bpy.ops.object.origin_set(type='ORIGIN_CURSOR'); b.rotation_mode='QUATERNION'; b.visible_shadow=False; return b
gone=lambda f:(go((stand(0)[0],M.Translation((0,0,-300))),f),expr(f))
def rg(x,y,rz,p,dz=0): return tuple((M.Translation((x,y,-dz))@M.Rotation(rad(rz),4,'Z')).inverted()@V(p))   # a point of the room, as the rig sees it
def st_(t,x,y,rz,la=None,ra=None,dz=.02,z=0,**kw):
    P,m=stand(t,dz,rg(x,y,rz,la,dz) if la else None,rg(x,y,rz,ra,dz) if ra else None,x=x,y=y,rz=rz,**kw); return P,M.Translation((0,0,z))@m
def crawl(t,x,y,rz=-90,v=1,z=0,look=(-34,0,0),low=0,la=None,ra=None,ph=0):   # on hands and knees, head low
    a=sin(t*5.2*v+ph)*.14; h=.46-.10*low; th=80-4*low; m=M.Translation((x,y,z+h))@M.Rotation(rad(rz),4,'Z')@M.Rotation(rad(th),4,'X')@M.Translation((0,0,-.93)); q=m.inverted(); up=.07*max(0,cos(t*5.2*v+ph)); up2=.07*max(0,-cos(t*5.2*v+ph)); L=m.to_3x3().inverted(); fw=M.Rotation(rad(rz),4,'Z'); W=lambda sx,fy,zz:tuple(q@(V((x,y,z))+fw@V((sx,fy,zz))))
    P=body((0,3*sin(t*5.2*v),0),(-6,4*sin(t*5.2*v),0),look,rg3(m,la) if la else W(.20,-.50-a,.055+up),rg3(m,ra) if ra else W(-.20,-.50+a,.055+up2),W(.13,.42-a*.8,.10),W(-.13,.42+a*.8,.10),flat=.9,curl=.12,kn=[W(.15,-.6,-.3),W(-.15,-.6,-.3)],el=[W(.45,-.1,.35),W(-.45,-.1,.35)],toes=[(.0,-.2,-1),(-.0,-.2,-1)])
    [palm(P,sd,k,L@(fw@V((k*.18,-1,-.10-1.2*u))),L@(fw@V((-k,0,0)))) for sd,k,h_,u in(('l',1,la,up),('r',-1,ra,up2)) if not h_]; return P,m
def palm(P,sd,k,d,med,curl=.10):   # the hand laid along d, thumb side toward med, whatever way the body is tipped
    d=d.normalized(); P.aim('hand_'+sd,d); q=lambda n:P.par(n+'_01_'+sd).to_translation(); w=q('index')-q('pinky'); w-=d*w.dot(d); e=med-d*med.dot(d); a=math.degrees(math.atan2(d.dot(w.cross(e)),w.dot(e))); P.aim('hand_'+sd,d,a)
    for fn in SPL:
        for i in '123':
            b=fn+'_0'+i+'_'+sd
            if b in REST: P.set(b,P.par(b)@M.Rotation(rad((6 if fn=='thumb' else 40)*curl),4,'X'))
def rg3(m,p): return tuple(m.inverted()@V(p))
def moon(e=60): lamp((5.2,-.3,2.2),e,1.4,(0,72,0),(.45,.62,1)); lamp((2.2,-2.2,2.3),e*.16,1.6,(48,0,0),(.45,.60,1))
def hallfire(F,k=1.0,on=None,front=-.5,y1=1.5,x0=-3.0,x1=-.22,n=58,big=1.0,sm=True):
    blaze(F,(x0,x1,front+.12,y1,0),int(n*k*1.35),(.7*big,2.0*big),1,on=on,xmax=-.10); rollover(F,(x0,x1-1.5,front+.1,y1),HC,22,3,(1,0),(.7,1.2),on=on,xmax=-.10); flicker((-1.4,.4,1.2),330*k,.9,(0,0,0),F,1,kind='POINT',on=on); flicker((-1.2,-1.9,1.3),70*k,1.4,(90,0,0),F,4,on=on)
    if sm: smokelayer(F,(x0,-.42,front,y1),lambda t:1.95,HC,26,8,(.22,.42),(.9,0),smokemesh((.05,.035,.03),.55,.05))
def under(F,k=1.0): # the light under the door
    flicker((.10,0,.03),16*k,.10,(0,-90,0),F,6,sy=.8)
def cross(p,l=1.0,mat=None,rx=90): e=empty('x'); e.location=p; e.rotation_euler=(rad(rx),0,0); [box((0,0,0),(l*.17,l,.10*l),mat,e,.02).__setattr__('rotation_euler',(0,0,rad(a))) for a in(45,-45)]; return e
C0=lambda f,k:camera(f,(.62-.12*k,-3.25+.25*k,1.42),(.10,.1,1.22),27,-2+3*k,1.0,8)
# ---------- the shots
if SHOT in 'Af':      # the wall sawn open: fire, a door, and her
    nightworld(); H=house(front=-.62,char=1); swing(H.door,0,180); hallfire(F); embers(F,(1.3,.6,1.0),(-1.5,-.1,1.2),50); moon(46 if SHOT=='A' else 150); under(F,1.6)
    if SHOT=='A': smokejet(F,(.09,0,.02),(1,0,.15),12,1.3,(.03,.20),.5,.25,3,.25,w=(0,.4,0))
    else: H.bed.location=(1.02,.62,0)
    def frame(t,f):
        k=t/T
        if SHOT=='A': u=ss(t/1.25); hd=(.30-.17*u,-.36,1.02); go(st_(t,.80,-.30,-90,la=None,ra=hd,tor=(12,0,6),look=(6,0,0),curl=.25),f); scared(f,.45,.25,blink(t,.7)); eyes(f,0,-.2); C0(f,k)
        else: P,m=sit(t,x=0,y=0,z=.575,feet=-.80,la=(.30,.12,.60),ra=(-.30,.12,.60),look=(-6,0,-34),lean=(8,0,0)); go((P,M.Translation((1.02,.50,.0))@m),f); expr(f,mouth_open=.06,eyebrows_left_inner_up=.45,eyebrows_right_inner_up=.45,eye_left_closure=blink(t,1.1),eye_right_closure=blink(t,1.1)); eyes(f,-.2,0); camera(f,(.72-.22*k,-3.5+.15*k,1.62),(.30-.10*k,.2,1.12),26,2-2*k,.7,8)
elif SHOT=='B':        # the knob
    nightworld(); H=house(hall=False,front=-1.7,win=False); swing(H.door,0,180); moon(30); under(F,2.2); lamp((1.6,-1.4,2.0),16,.8,(50,0,48),(.60,.72,1)); ex_=flicker((-.5,0,1.0),40,.8,(0,-90,0),F,2); smokejet(F,(.07,0,.02),(1,0,.35),22,1.4,(.04,.30),.7,.28,3,.55,w=(0,.42,0)); rc=RC(1.0); X_=cross((.55,-.38,1.02),.34,rc,0)
    X_.rotation_euler=(0,rad(90),0)
    def frame(t,f): k=t/T; b=ss((t-.62)/.10); hd=(.17+.02*sin(t*9)+.32*b,-.375-.04*b,1.03+.10*b); go(st_(t,.92+.1*b,-.32,-90,ra=hd,tor=(10-14*b,0,4),curl=.22+.2*b),f); scared(f,.5+.5*b,.3); X_.scale=(1e-3,)*3; q=ss((t-.66)/.14); X_.location=(.16,-.38,1.02); X_.scale=(max(1e-3,q),)*3; key(X_,f,'location','scale'); camera(f,(.86-.10*k,-1.06+.06*k,1.30),(.13,-.36,1.0),35,4-5*k,1.0+4*exp(-abs(t-.66)*9),4)
elif SHOT in 'CDH':    # inside the hallway: the whole corridor burning toward us
    nightworld((.02,.008,.004)); L=7.0; hm=burnt('hw',(.26,.18,.11),.40,.68); fl=burnt('hf',(.16,.09,.04),.40,.70); hc=burnt('hc2',(.14,.10,.07),.45,.8); [box((sx*.80,L/2,HC/2),(.10,L+2,HC),hm) for sx in(-1,1)]; box((0,L/2,-.06),(1.6,L+2,.12),fl); box((0,L/2,HC+.06),(1.6,L+2,.12),hc); box((0,L+.6,HC/2),(1.7,.1,HC),hm); wt=burnt('tr',(.42,.40,.36),.35,.6)
    [box((sx*.74,y_,1.0),(.03,.85,2.02),wt) for sx,y_ in((-1,2.2),(1,3.8))]; sg=1 if SHOT!='H' else 1
    # the bedroom door at the end, still white
    dm=rough('dwood',(.52,.47,.40),(.62,.57,.50),3,.45,.12); D=door(); D.location=(-.45,L+.5,.0); D.rotation_euler=(0,0,rad(-90)); [box((sx*.49,L+.5,1.05),(.07,.10,2.1),dm) for sx in(-1,1)]; box((0,L+.5,2.10),(1.05,.10,.08),dm)
    for i,(y_,z_) in enumerate(((1.5,1.5),(3.1,1.45),(4.6,1.55))): a=(-1 if i%2 else 1); box((a*.735,y_,z_),(.02,.42,.56),flat('fr%d'%i,(.05,.03,.02),.5)); box((a*.722,y_,z_),(.01,.34,.48),rough('pic%d'%i,(.10,.08,.05),(.35,.26,.14),4,.6,.2))
    y_0=1.3 if SHOT!='D' else 3.9; blaze(F,(-.76,-.46,y_0,L,0),46,(.7,1.9),1); blaze(F,(.46,.76,y_0,L,0),46,(.7,1.9),2); blaze(F,(-.45,.45,y_0+1.6,L-.6,0),16,(.35,.9),5); rollover(F,(-.7,.7,.3,L-.5),HC,44,3,(0,-1),(.8,1.6)); [flicker((0,y_,1.5),130,.5,(0,0,0),F,i,kind='POINT') for i,y_ in enumerate((.8,3.0,5.4))]; embers(F,(.6,3,1.0),(0,2.6,1.2),70,v=(0,-1.0,1.0)); smokelayer(F,(-.75,.75,.1,L),lambda t:(2.15 if SHOT!='H' else 2.0-1.0*ss(t/2.0)),HC,70 if SHOT=='H' else 30,8,(.25,.5),(0,-.9),smokemesh((.040,.032,.030),.75,.04))
    def frame(t,f):
        k=t/T; gone(f)
        if SHOT=='C': camera(f,(.05,-1.2+1.7*k,1.15),(0,L,1.25),20,-5+9*k,3.4,9)
        elif SHOT=='D': camera(f,(-.25+.2*k,3.2+1.5*k,.95+.15*k),(.0,L+.5,1.35),24,6-9*k,3.0,6)
        else: camera(f,(.12,.2-.8*k,.85-.25*k),(0,L*.6,1.55-.2*k),20,-4+6*k,2.4,9)
elif SHOT=='E':        # looking through her: one breath
    world_col((.05,.016,.010),1.0); lamp((-1.4,-1.6,2.3),60,1.0,(55,0,-40),(1,.45,.15)); lamp((1.4,-1.2,1.2),26,.9,(80,0,48),(.55,.68,1)); lamp((0,1.6,1.9),70,1.0,(-70,0,180),(1,.32,.08)); PB(bpy.data.materials['clothes']).inputs['Alpha'].default_value=.12; PB(bpy.data.materials['skin']).inputs['Alpha'].default_value=.60; blaze(F,(-2.2,2.2,3.4,4.4,.3),40,(.9,2.0),4,k=1.0); L_=empty('lungs'); lob=[]; lm=flat('lung',(.80,.26,.25),.42,em=.30,emc=(1,.25,.20),coat=.4); lp=PB(lm)
    for sx in(-1,1):
        o=ball((0,0,0),1,lm,L_,seg=56)
        for v_ in o.data.vertices: x,y,z=v_.co; w_=(.78-.42*z) if z>0 else (.80+.16*z); v_.co=V((x*w_-.12*sx*(z<.1)*(1-abs(z))*.5,y*w_,z))*(1+.05*noise.noise(V((x*2,y*2,z*2+sx))))
        lob.append((o,sx))
    zc=(REST['spine_03'].to_translation().z+REST['neck_01'].to_translation().z)/2-.045; tr=flat('trach',(.85,.45,.40),.4,em=.35); tube([(0,-.03,zc+.24),(0,-.03,zc+.10)],.013,tr,L_,8); [tube([(0,-.03,zc+.10),(sx*.035,-.03,zc+.06),(sx*.07,-.03,zc+.02)],.009,tr,L_,10) for sx in(-1,1)]; hot=glow('hot',(1,.24,.01),1.7); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); hb_=bpy.context.object; hb_.data.materials.append(hot); hb_.hide_render=True; R=random.Random(3); HB=[]
    for i in range(150): o=bpy.data.objects.new('hb',hb_.data); s.collection.objects.link(o); o.parent=L_; o.visible_shadow=False; HB.append((o,R.random(),R.choice((-1,1)),[R.gauss(0,1) for _ in range(3)],R.uniform(.006,.013)))
    def frame(t,f):
        k=t/T; g=ss((t-.25)/1.0); P,m=stand(t,0,look=(-6*g,0,0),tor=(-4*g,0,0)); go((P,m),f); scared(f,.6+.4*g,.55*g*(1-ss((t-1.9)/.4))+.15); eyes(f,0,0); stick(L_,P,m,'spine_03',f); h=ss((t-1.0)/.9); lp.inputs['Emission Strength'].default_value=.22+1.0*h*(1+.15*sin(t*16)); lp.inputs['Emission Strength'].keyframe_insert('default_value',frame=f); lp.inputs['Emission Color'].default_value=(1,.25-.05*h,.20-.18*h,1); lp.inputs['Emission Color'].keyframe_insert('default_value',frame=f)
        for o,sx in lob: z=.72+.42*g; o.location=(sx*(.066+.018*g),-.015,zc); o.scale=(.062*z*1.05,.068*z,.125*(.84+.24*g)); key(o,f,'location','scale')
        for o,u0,sx,j,r in HB:
            u=(t-.15)/1.5-u0*.75; K_=[(0,(j[0]*.10,-.46+j[1]*.05,TOP+.05+j[2]*.10)),(.35,(j[0]*.012,-.115,TOP+.045+j[2]*.006)),(.5,(0,-.045,TOP-.05)),(.68,(0,-.03,zc+.10)),(1.0,(sx*(.07+.018*j[0]),-.02+.018*j[1],zc+.045*j[2]))]; p=[keys(clamp(u),[(a,b[c]) for a,b in K_]) for c in range(3)]; q=r*min(1,max(0,u)*8)*(1 if u<1 else 1); o.location=p; o.scale=(q+1e-5,)*3; key(o,f,'location','scale')
        camera(f,(.72-.35*k,-1.55+.12*k,TOP-.02),(0,-.06,TOP-.12),33,-5+8*k,1.4,5)
elif SHOT in 'Fd':     # from the street
    nightworld((.012,.020,.045)); lawn(); lamp((-7,-14,12),900,4,(42,0,-26),(.45,.60,1)); s.view_settings.exposure=.25
    fs=[(0,0,lambda t:1),(0,1,lambda t:ss((t-.30)/.25)),(2,0,lambda t:ss((t-.55)/.25)),(1,1,lambda t:ss((t-.85)/.25))] if SHOT=='F' else [(i,j,lambda t:1) for i,j in((0,0),(2,0),(0,1),(1,1),(2,1))]
    e_,O=fronthouse(F,fs); R=random.Random(3)
    [ball((x,-.7+R.uniform(-.2,.2),.35),.55,rough('bush',(.010,.028,.010),(.03,.065,.02),6,.95,1),None,(1.2,.8,.85)) for x in(-3.6,-2.4,2.2,3.5)]
    if SHOT=='d': X_=cross((0,-.95,1.35),1.7,RC(1.1),90); embers(F,(3,1,3),(0,-1,5),60,v=(.4,0,2.0),size=(.012,.03))
    def frame(t,f):
        k=t/T
        if SHOT=='F': gone(f); camera(f,(-3.2+1.2*k,-12.6+.8*k,1.7),(0,0,3.5),25,-3+4*k,1.2,9)
        else: q=ss((t-.25)/.5); a=ss((t-.95)/.2); go(st_(t,.75,-7.6,180-34*(1-q),tor=(4,0,0),look=(-4,0,10*sin(t*1.2)),curl=.4),f); expr(f,mouth_open=.15); X_.scale=(max(1e-3,a*(1+.25*exp(-max(0,t-.95)*9)*sin(max(0,t-.95)*24))),)*3; key(X_,f,'scale'); camera(f,(.10-.15*k,-10.9+.5*k,1.55),(.15,0,2.55),27,3-4*k,1.0,8)
elif SHOT=='G':        # she hears it
    nightworld((.02,.03,.06)); H=house(hall=False,win=False,front=-1.7); lamp((-.2,-1.0,.5),26,.9,(105,0,-40),(1,.38,.10)); flicker((.3,-.3,.4),46,.6,(110,0,60),F,3); lamp((.7,-1.5,1.9),13,.7,(60,0,-25),(.45,.62,1)); smokejet(F,(.2,.4,.02),(1,-.1,.4),10,1.4,(.05,.35),.7,.25,3,.5,w=(0,.42,0))
    def frame(t,f): k=t/T; go(st_(t,1.35,-.2,-70,tor=(4,0,0),look=(0,0,6*sin(t*2))),f); scared(f,1,.35+.15*sin(t*8),blink(t,.75)); eyes(f,.2*sin(t*5),-.25*ss((t-.5)/.2)); camera(f,(.50+.10*k,-.74,1.40),(1.33,-.22,1.40),40,-5+7*k,1.8,3)
elif SHOT=='I':        # smoke, not flame
    nightworld((.02,.03,.055)); H=house(hall=False,win=False,front=-1.7); under(F,5); lamp((2.4,-1.4,2.2),75,1.2,(56,0,60),(.55,.70,1)); s_m=smokemesh((.050,.047,.050),.90); smokejet(F,(.08,0,.03),(1,0,.30),46,1.6,(.05,.46),.95,.28,3,.9,w=(0,.42,0),mats=s_m); smokejet(F,(.08,0,2.03),(1,0,.25),26,1.5,(.05,.42),.8,.22,6,.3,w=(0,.42,0),mats=s_m); smokejet(F,(.08,-.46,1.0),(1,0,.3),14,1.4,(.04,.26),.6,.2,8,.4,w=(0,.01,.9),mats=s_m)
    def frame(t,f): k=t/T; gone(f); camera(f,(3.0-.3*k,-.85,1.0),(.15,.0,1.02),23,-4+6*k,1.8,6)
elif SHOT in 'JK':     # it fills from the top
    nightworld(); H=house(front=-.62); swing(H.door,0,180); hallfire(F,.9); H.bed.location=(1.55,.55,0); moon(60); under(F,2); lv=(lambda t:2.35-.95*ss(t/2.1)) if SHOT=='J' else (lambda t:1.38-.12*t); smokelayer(F,(.12,3.2,-.55,1.5),lv,HC,95,2,(.25,.5),(.22,0),smokemesh((.045,.043,.046),.80)); smokejet(F,(.09,0,2.04),(1,0,.2),16,1.2,(.05,.35),.8,.2,6,.2,w=(0,.4,0)); A_=[farrow(RC(1.0),.62) for _ in range(2)] if SHOT=='J' else []
    def frame(t,f):
        k=t/T
        if SHOT=='J':
            q=ss((t-.35)/.5); P,m=sit(t,x=0,y=0,z=.575,feet=-.80,la=(.30,.12,.60),ra=(-.30,.12,.60),look=(-10-14*q,0,-14*q),lean=(10,0,0)); go((P,M.Translation((1.55,.46,.0))@m),f); scared(f,.8*q,.4*q,blink(t,.3)); eyes(f,0,.4*q)
            for i,o in enumerate(A_): aim_arrow(o,f,((.62,2.25)[i],-.45,lv(t)-.12),(0,0,-1),1.0*ss((t-.75-.12*i)/.2))
            camera(f,(1.55-.35*k,-3.3+.25*k,1.40),(1.05,.2,1.22),26,-2+3*k,.8,8)
        else:
            u=clamp(t/.75); q=ss(u); a=90*q
            P,m=(sit(t,x=0,y=0,z=.575,feet=-.80,la=(.36,-.2,.75),ra=(-.30,-.1,.70),look=(14,0,0),lean=(-14*q,0,0)) if u<.45 else crawl(t,0,0,-90,0,low=1)); go((P,(M.Translation((1.55-.2*q,.46-1.0*q,-.10*q))@M.Rotation(rad(-70*q),4,'Z')@m) if u<.45 else M.Translation((1.42-.25*ss((t-.4)/.6),-.48,.18*(1-ss((t-.33)/.2))))@m),f); scared(f,.7,.3); camera(f,(1.65-.2*k,-3.0+.1*k,1.05),(1.1,.0,.90),27,3-4*k,1.6,8)
elif SHOT in 'LP':     # crawling under it
    nightworld((.02,.03,.055)); H=house(hall=False,front=-1.7,win=True); under(F,5); H.bed.location=(3.05,.55,0); moon(80); lamp((1.4,-1.5,.9),12,1.0,(78,0,10),(.55,.68,1)); smokelayer(F,(.12,3.9,-1.6,1.6),lambda t:(1.02 if SHOT=='L' else 1.1),HC,120,2,(.3,.55),(.25,0),smokemesh((.045,.043,.046),.85)); smokejet(F,(.08,0,.03),(1,0,.6),14,1.4,(.05,.35),.7,.25,3,1.0,w=(0,.42,0))
    def frame(t,f):
        k=t/T; x=(2.3-.75*t) if SHOT=='L' else (1.62-.55*t); go(crawl(t,x,-.35,-90,1,low=.8,look=(-46,0,4*sin(t*3))),f); scared(f,.7,.25,blink(t,.4)); eyes(f,0,.1)
        if SHOT=='L': camera(f,(x-1.55,-.78,.42),(x-.55,-.36,.55),27,-4+6*k,2.0,4)
        else: camera(f,(1.0-.35*t,-1.62+.1*k,.62),(x-.42,-.2,.56),25,4-6*k,2.0,6)
elif SHOT in 'MNO':    # hot above, cooler below
    world_col((.05,.05,.06),.8); s.view_settings.exposure=.1; m,t_,n,p=nodes('heatw'); g=n.new('ShaderNodeNewGeometry').outputs['Position']; sp=n.new('ShaderNodeSeparateXYZ'); t_.links.new(g,sp.inputs[0]); a_=n.new('ShaderNodeMath'); a_.operation='MULTIPLY_ADD'; t_.links.new(nse(t_,1.4,3,g,.6),a_.inputs[0]); a_.inputs[1].default_value=.22; dv=n.new('ShaderNodeMath'); dv.operation='DIVIDE'; dv.inputs[1].default_value=2.7; t_.links.new(sp.outputs[2],dv.inputs[0]); t_.links.new(dv.outputs[0],a_.inputs[2]); c_=ramp(t_,a_.outputs[0],[(.10,(.010,.075,.34)),(.27,(.02,.28,.42)),(.40,(.70,.36,.03)),(.54,(.80,.10,.008)),(1.0,(.55,.012,.004))]); t_.links.new(c_,p.inputs['Base Color']); t_.links.new(c_,p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.50; p.inputs['Roughness'].default_value=.9
    box((0,1.25,1.3),(9,.1,2.8),m); [box((sx*2.4,-.2,1.3),(.1,3,2.8),m) for sx in(-1,1)]; box((0,-.2,-.05),(9,3.2,.1),rough('flh',(.012,.05,.16),(.02,.08,.24),3,.5,.1)); box((0,-.2,2.70),(9,3.2,.1),rough('clh',(.25,.012,.006),(.45,.03,.01),2,.8,.3)); studs=rough('stud',(.42,.27,.13),(.55,.37,.19),4,.8,.3); [box((q*.5,-.2,2.88),(.06,3.2,.26),studs) for q in range(-8,9)]; [box((q*.5,-.2,-.24),(.06,3.2,.28),studs) for q in range(-8,9)]
    lamp((0,-1.4,2.55),75,2.2,(28,0,0),(1,.25,.05)); lamp((-1.4,-2.0,.5),30,1.2,(82,0,-35),(.35,.62,1)); lamp((1.6,-2.4,1.6),30,1.4,(72,0,36),(1,.80,.62)); smokelayer(F,(-2.3,2.3,-.9,1.1),lambda t:1.75+.03*sin(t*2),2.65,54,2,(.25,.45),(.3,0),smokemesh((.22,.035,.012),.60,.16)); rollover(F,(-2.2,1.2,-.7,.9),2.62,18,3,(1,0),(.6,1.1),k=1.6) if SHOT!='O' else None; A_=farrow(RC(1.0) if SHOT!='O' else BC(1.0),.5)
    def frame(t,f):
        k=t/T
        if SHOT=='M': go(st_(t,0,0,0,ra=(-.05,-.24,1.33),tor=(6,0,0),look=(4,0,0),curl=.5),f); scared(f,.8,.4); aim_arrow(A_,f,(.86,-.35,1.46),(-1,0,0),1.0*ss((t-.35)/.2)); camera(f,(.35-.25*k,-3.7+.3*k,1.30),(0,0,1.25),27,-2+3*k,.8,8)
        elif SHOT=='N': go(st_(t,0,0,0,tor=(8,0,3*sin(t*5)),look=(2,0,8*sin(t*2)),curl=.6),f); pain(f,.9,.35+.2*sin(t*7)); camera(f,(-.26+.22*k,-1.25+.10*k,1.44),(0,0,1.47),36,4-5*k,1.6,4)
        else: x=.80-.32*t; go(crawl(t,x,-.1,-90,1,low=.7,look=(-30,0,0)),f); expr(f,mouth_open=.12,eyebrows_left_inner_up=.4,eyebrows_right_inner_up=.4); eyes(f,0,0); aim_arrow(A_,f,(x-.62,-.35,.42),(-1,0,0),.8*ss((t-.4)/.2)); camera(f,(.10-.2*k,-3.1+.2*k,.95),(-.05,0,.86),27,-3+4*k,.8,8)
elif SHOT in 'QR':     # the back of the hand
    nightworld((.02,.03,.06)); H=house(hall=False,win=False,front=-1.7); under(F,3); lamp((1.3,-1.3,2.0),20,.9,(52,0,42),(.60,.72,1)); hp=[]; dm=bpy.data.materials['dwood']; pb=PB(dm); g=dm.node_tree.nodes.new('ShaderNodeNewGeometry').outputs['Position']; dst=dm.node_tree.nodes.new('ShaderNodeVectorMath'); dst.operation='DISTANCE'; dm.node_tree.links.new(g,dst.inputs[0]); dst.inputs[1].default_value=(.03,-.05,1.18); dm.node_tree.links.new(ramp(dm.node_tree,dst.outputs['Value'],[(.0,(1,.20,.015)),(.40,(.55,.03,.0)),(.85,(0,0,0))]),pb.inputs['Emission Color']); smokejet(F,(.07,0,.03),(1,0,.5),12,1.4,(.05,.30),.6,.25,3,.8,w=(0,.42,0)); flicker((.35,-.1,1.15),8,.4,(0,90,0),F,3)
    def frame(t,f):
        k=t/T
        if SHOT=='Q': u=ss((t-.10)/.55); hd=(.36-.275*u,-.04,1.16); gl=.10+.75*ss((t-.8)/.6); cb=0
        else: b=ss((t-.16)/.12); hd=(.085+.36*b,-.04-.10*b,1.16+.12*b); gl=.9+.25*sin(t*13); cb=b
        pb.inputs['Emission Strength'].default_value=gl; pb.inputs['Emission Strength'].keyframe_insert('default_value',frame=f); P,m=st_(t,.60+.14*cb,.26,-90,la=hd,tor=(8-14*cb,0,-6),look=(8,0,8),curl=.12+.3*cb,dz=.22); P.aim('hand_l',(m.to_3x3().inverted()@V((-.18,-.10,.97))).normalized()) if not cb>.5 else None; go((P,m),f); scared(f,.4+.6*cb,.2+.35*cb,blink(t,.5)); eyes(f,-.1,-.1); camera(f,((1.02-.08*k,-1.05,1.42) if SHOT=='Q' else (1.12-.1*k,-1.22,1.42)),(.14+.16*(SHOT=='R'),-.02+.04*(SHOT=='R'),1.20+.06*(SHOT=='R')),38-9*(SHOT=='R'),-4+6*k,1.1+4*exp(-abs(t-.2)*9)*(SHOT=='R'),4)
elif SHOT=='S':        # the door from the edge: fire held on one side
    nightworld((.012,.018,.04)); H=house(front=-.47,upper=True,win=False); swing(H.door,0,180); hallfire(F,1.3,big=1.1); embers(F,(1.3,.6,1.0),(-1.5,-.1,1.2),50); lamp((1.6,-1.6,1.9),44,1.3,(58,0,38),(.50,.68,1)); A_=[farrow(RC(1.1),.55) for _ in range(3)]; gl=GC(1.3); gb=box((.032,0,1.03),(.012,.88,2.03),gl)
    def frame(t,f):
        k=t/T; gone(f)
        for i,o in enumerate(A_): pu=.07*abs(sin(t*6+i)); aim_arrow(o,f,(-.70+pu,-.45,(.55,1.15,1.75)[i]),(1,0,0),1.0*ss((t-.12*i-.05)/.2))
        q=ss((t-.85)/.25); gb.scale=(1,1,max(1e-3,q)); gb.location=(.034,0,1.03*q); key(gb,f,'location','scale'); camera(f,(.62-.30*k,-2.55+.25*k,1.35),(.02,0,1.18),27,2-3*k,1.8,7)
elif SHOT in 'TU':     # two rooms, one with the door shut
    nightworld((.05,.06,.08),.6); s.view_settings.exposure=.15; studs=rough('stud',(.42,.27,.13),(.55,.37,.19),4,.8,.3)
    def dio(z0,bad):
        W,D,Hh=3.2,2.4,2.3; wm=burnt('wb',(.16,.12,.09),.55,.90) if bad else paper('wg',(.24,.34,.36),(.30,.41,.43)); fl=burnt('fb',(.10,.06,.04),.5,.9) if bad else planks(); cl=burnt('cb',(.10,.08,.07),.6,.95) if bad else rough('cg',(.60,.59,.56),(.66,.65,.62),2,.9,.1); e=empty('dio'); e.location=(0,0,z0); dx=-.72
        box((0,0,-.06),(W,D,.12),fl,e); box((0,0,Hh+.05),(W,D,.10),cl,e); [box((sx*(W/2+.05),0,Hh/2),(.10,D,Hh),wm,e) for sx in(-1,1)]; a,b=dx-.42,dx+.42; [box(((q0+q1)/2,D/2+.05,(z_0+z_1)/2),(q1-q0,.10,z_1-z_0),wm,e) for q0,q1,z_0,z_1 in((-W/2,a,0,Hh),(b,W/2,0,Hh),(a,b,1.98,Hh))]; [box((q*.45,0,-.24),(.05,D,.24),studs,e) for q in range(-3,4)]
        wt=burnt('tb',(.20,.18,.15),.5,.9) if bad else flat('trimw',(.62,.60,.56),.45); [box((q,D/2-.02,1.0),(.07,.04,2.03),wt,e) for q in(a-.03,b+.03)]; box((dx,D/2-.02,2.02),(.98,.05,.07),wt,e)
        D_=door(e,burnt('db',(.16,.12,.09),.5,.9) if bad else rough('dwood',(.60,.55,.47),(.68,.63,.55),3,.45,.12),.84,1.97); D_.location=(b,D/2-.02,0); D_.rotation_euler=(0,0,rad(90 if not bad else 205)); 
        bb=bed(.62,.16,0,col=(.05,.045,.04) if bad else (.12,.20,.42)); bb.parent=e
        if bad:
            for c in bb.children:
                if c.type=='MESH': c.data.materials.clear(); c.data.materials.append(burnt('bbd',(.12,.09,.07),.5,.9))
        else: box((-.05,1.0,.24),(.36,.34,.48),rough('nt',(.18,.10,.05),(.26,.15,.08),3,.5,.2),e); cyl((-.05,1.0,.48),(-.05,1.0,.66),.02,flat('lb',(.5,.4,.2),.4),e); cyl((-.05,1.0,.64),(-.05,1.0,.84),.10,glow('lsh',(1,.80,.52),1.6),e,28); lamp((-.05,.85,.80),14,.2,(0,0,0),(1,.78,.50),e,kind='POINT')
        return e
    dio(2.75,True); dio(0,False); blaze(F,(-1.25,-.2,1.3,1.9,2.75),16,(.9,2.0),2); blaze(F,(.1,1.2,-.6,.9,3.2),14,(.4,1.0),5); smokelayer(F,(-1.5,1.5,-1.0,1.0),lambda t:3.95,5.03,40,2,(.25,.5),(.35,0),smokemesh((.05,.035,.03),.75,.06)); flicker((-.7,.7,3.9),110,.6,(0,0,0),F,3,kind='POINT'); flicker((.6,-.4,3.9),50,.5,(0,0,0),F,5,kind='POINT'); lamp((.8,-1.3,2.1),34,1.2,(42,0,20),(.75,.86,1)); flicker((-.72,1.30,.03),5,.8,(90,0,0),F,6,sy=.05); gl=GC(1.2); ck=empty('ck'); [setattr(box(p_,d_,gl,ck,.02),'rotation_euler',(0,rad(r_),0)) for p_,d_,r_ in(((-.19,0,-.06),(.16,.10,.42),-45),((.14,0,.08),(.16,.10,.80),40))]; X_=cross((-1.15,-1.35,4.45),.52,RC(1.1),90)
    def frame(t,f):
        k=t/T; gone(f); a=ss((t-.45)/.2) if SHOT=='T' else 1; b=ss((t-1.15)/.2) if SHOT=='T' else 1; X_.scale=(max(1e-3,a if SHOT=='T' else 1e-3),)*3; key(X_,f,'scale'); ck.location=(1.12,-1.32,1.72) if SHOT=='T' else (.42,-.6,1.72); ck.scale=(max(1e-3,b if SHOT=='T' else ss((t-.9)/.2))*.62,)*3; key(ck,f,'location','scale')
        if SHOT=='T': camera(f,(.35-.3*k,-6.8+.4*k,2.55),(0,0,2.42),32,-1.5+2.5*k,.6,9)
        else: camera(f,(.55-.6*k,-3.5+.5*k,1.45),(-.05,.3,1.02),28,2-3*k,.7,7)
elif SHOT=='V':        # towels
    nightworld((.02,.03,.06)); H=house(hall=False,win=False,front=-1.7); ul=flicker((.10,0,.03),70,.10,(0,-90,0),F,6,sy=.8,on=lambda t:1-.93*ss((t-.75)/.45)); lamp((1.2,-1.3,1.9),24,1.0,(52,0,40),(.60,.72,1)); on=lambda t:1-.95*ss((t-.7)/.4); smokejet(F,(.07,0,.03),(1,0,.5),26,1.3,(.05,.42),.8,.28,3,.9,w=(0,.42,0),on=on); T1=towel((0,0,.07),.96,(.62,.58,.50),1,r=.085); T2=towel((0,0,.07),.7,(.10,.22,.42),2,r=.07)
    def frame(t,f): k=t/T; u=ss((t-.10)/.75); x=.62-.505*u; pu=.03*max(0,sin((t-1.0)*8))*(t>1.0); T1.location=(x-pu*.3,.0,.065); T2.location=(max(x+.12,.225)-pu*.4,-.10,.06+.05*u); [key(o,f) for o in(T1,T2)]; go(crawl(t,1.02-.12*u,-.12,-90,.0,low=.75,la=(x+.12-pu,-.30,.14),ra=(x+.12-pu,.16,.14),look=(4,0,0)),f); scared(f,.5,.15); eyes(f,0,-.3); camera(f,(1.12-.15*k,-1.25+.08*k,1.02),(.28,-.02,.24),28,-5+7*k,1.3+2*exp(-abs(t-.85)*7),5)
elif SHOT in 'WX':     # the other way out
    nightworld((.05,.10,.24),1.0); H=house(hall=False,front=-1.7,wnd=(-.75,.55,.80,2.05)); H.bed.location=(2.6,.98,0); H.bed.rotation_euler=(0,0,rad(0)); under(F,3); bpy.ops.mesh.primitive_uv_sphere_add(radius=1.6,location=(40,-3,19)); mo=bpy.context.object; mo.data.materials.append(glow('moon',(.85,.90,1),5)); lamp((5.0,-.1,2.0),150,1.6,(0,70,0),(.50,.68,1)); lamp((1.4,-1.4,1.0),14,1.0,(80,0,-40),(1,.50,.22)); smokelayer(F,(.12,3.9,-1.6,1.6),lambda t:1.62-.05*t,HC,90,2,(.3,.5),(.25,0),smokemesh((.045,.043,.046),.8)); cu=rough('curt',(.30,.10,.07),(.42,.15,.10),6,.95,.4)
    for sy,y0 in((-1,-.92),(1,.72)):
        Y,Z=np.meshgrid(np.linspace(-.24,.24,40),np.linspace(.45,2.2,12)); o=grid('cur',Y*0,Y,cu); o.data.vertices.foreach_set('co',np.stack([3.86+.035*np.sin(Y*48),y0+Y,Z],-1).ravel()); o.data.update()
    R=random.Random(2); [box((9+R.uniform(0,14),q*5.0,-1.0),(5,4.2,5.5),flat('nb',(.010,.014,.028),.9)) for q in range(-4,5)]; gw=[box((3.90,a_,b_),(.05,c_,d_),GC(1.5),None,.01) for a_,b_,c_,d_ in((-.10,.76,1.44,.07),(-.10,2.09,1.44,.07),(-.80,1.42,.07,1.36),(.60,1.42,.07,1.36))] if SHOT=='X' else []
    def frame(t,f):
        k=t/T
        if SHOT=='W': q=ss((t-.45)/.45); go(crawl(max(0,t-1.0),1.05+.45*ss((t-1.0)/.8),-.35,-90+190*q,.8,low=.5,look=(-34,0,0)),f); scared(f,.6,.25,blink(t,.6)); eyes(f,.3*(q<.9),.1); camera(f,(3.0-.25*k,-1.05,.80),(1.15,-.30,.62),27,4-6*k,1.2,5)
        else: gone(f); q=ss((t-.10)/.15); [(setattr(o,'scale',(max(1e-3,q),)*3),key(o,f,'scale')) for o in gw]; camera(f,(1.15+.75*k,-.35+.1*k,1.20),(4.0,-.10,1.40),25,-3+4*k,1.4,8)
elif SHOT=='Y':        # a long way down
    nightworld((.015,.025,.055)); lawn(); e_,O=fronthouse(F,((0,0,lambda t:1),(0,1,lambda t:1))); lamp((2.7,-3.4,4.0),70,1.0,(0,0,0),(.55,.68,1)); lamp((6,-9,11),2200,4,(40,0,32),(.50,.66,1)); s.view_settings.exposure=.35; [ball((x,-.8,.35),.55,rough('bush',(.010,.028,.010),(.03,.065,.02),6,.95,1),None,(1.2,.8,.85)) for x in(1.9,3.9)]
    def frame(t,f): k=t/T; q=ss(t/.45); gone(f); camera(f,(2.3,-.75-.10*q,5.3),(2.2,-5.0+3.3*q,1.6-1.6*q),19,-4+8*k,2.2,9)
elif SHOT=='Z':        # calling
    nightworld((.02,.03,.06)); H=house(hall=False,front=-1.7); H.bed.location=(1.2,.95,0); lamp((4.6,-.6,1.9),70,1.0,(0,75,0),(.50,.68,1)); flicker((.6,-.9,.6),40,.8,(95,0,-60),F,3); lamp((2.2,-1.6,1.6),9,.8,(75,0,-15),(.8,.85,1)); smokelayer(F,(.12,3.9,-1.6,1.6),lambda t:1.75,HC,80,2,(.3,.5),(.25,0),smokemesh((.045,.043,.046),.8)); ph=phone(); gl=lamp((2.86,-.50,1.42),1.2,.05,(0,0,0),(.6,.8,1),kind='POINT')
    def frame(t,f):
        k=t/T; P,m=st_(t,3.0,-.35,-52,ra=None,la=None,tor=(8,0,0),look=(4,0,-8),dz=.12); hh=m@P.get('head'); hp=hh.to_translation(); rt=m.to_quaternion()@V((-1,0,0)); fw=m.to_quaternion()@V((0,-1,0)); ear=hp+rt*.095+V((0,0,.020))+fw*.045; pr=ear+rt*.058-V((0,0,.135))-fw*.005
        P,m=st_(t,3.0,-.35,-52,ra=tuple(pr),tor=(8,0,0),look=(4,0,-8),dz=.12,curl=.55,el=[(.5,.1,.7),(-.75,-.35,TOP-.55)]); palm(P,'r',-1,V((.10,-.22,1)),V((0,1,.2)),.45); go((P,m),f); ph.location=ear-V((0,0,.03))+fw*.03; ph.rotation_quaternion=((M.Rotation(rad(-52),4,'Z')@M.Rotation(rad(-90),4,'Z')@M.Rotation(rad(22),4,'Y')).to_quaternion()); key(ph,f,'location','rotation_quaternion'); talk=.18+.22*abs(sin(t*9)); scared(f,.7,talk,blink(t,.7)); eyes(f,.2*sin(t*3),0); camera(f,(2.15+.10*k,-1.05,1.45),(2.92,-.42,1.45),36,-4+6*k,1.6,3.5)
elif SHOT=='a':        # a light in the window
    nightworld((.012,.020,.045)); lawn(); s.view_settings.exposure=.25; lamp((7,-12,11),800,4,(44,0,30),(.45,.60,1)); e_,O=fronthouse(F,((0,0,lambda t:1),(0,1,lambda t:1),(1,1,lambda t:.9))); O[2,1].hide_render=True; [setattr(o,'hide_render',True) for o in e_.children if o.type=='MESH' and abs(o.location.x-2.9)<.01 and abs(o.location.z-4.25)<.01]; box((2.9,-.004,4.25),(1.12,.02,1.42),flat('dkr',(.05,.030,.020),.9)); tr=torch_(); lamp((2.6,-1.0,5.0),16,.4,(60,0,20),(1,.75,.5)); fl_=[lamp((-8,-14,1.8),1,1.5,(80,0,-40),(1,.05,.03)),lamp((-6,-14,1.8),1,1.5,(80,0,-30),(.15,.30,1))]; smokejet(F,(2.9,-.08,4.85),(0,-.3,1),16,1.8,(.10,.8),1.0,.2,5,.4,w=(.45,0,0),mats=smokemesh((.05,.045,.045),.6))
    def frame(t,f):
        k=t/T; w_=sin(t*6.5); X0,Y0=2.85,.11; ha=(3.02+.34*w_,-.52,5.10+.10*cos(t*13)); lz=4.25-1.52; P,m=st_(t,X0,Y0,0,tor=(40,0,6*w_),look=(-34,0,0),dz=0); m=M.Translation((0,0,lz))@m; q=m.inverted(); P=body((0,0,0),(50,0,6*w_),(-44,0,0),tuple(q@V(ha)),tuple(q@V((2.50,-.16,3.63))),(.14,.42,ANK),(-.14,.42,ANK),curl=.8,el=[(.9,-.3,1.2),(-.9,-.1,1.0)]); go((P,m),f); scared(f,.8,.5+.2*sin(t*8)); eyes(f,0,-.1); h=(m@P.get('hand_l')); c=h.to_translation()+h.to_quaternion()@V((0,.08,0)); tr.location=c; tr.rotation_quaternion=(V((-1.2+.9*w_,-7,-3.2)).normalized()).to_track_quat('Z','Y'); key(tr,f,'location','rotation_quaternion')
        for i,l in enumerate(fl_): l.data.energy=900*max(0,sin(t*9+pi*i))**2; l.data.keyframe_insert('energy',frame=f)
        camera(f,(1.75+.3*k,-4.3+.4*k,2.9),(2.72,0,4.42),31,4-5*k,1.4,7)
elif SHOT in 'bc':     # if it is cool
    nightworld((.02,.03,.05)); H=house(char=0,front=-.62 if SHOT=='c' else -1.7,cut=SHOT=='c'); moon(50); lamp((-1.6,-.2,2.3),60,1.2,(0,0,0),(1,.80,.58)); lamp((2.0,-1.6 if SHOT=='b' else -2.4,2.0),26,1.0,(58,0,20),(.60,.72,1)); smokelayer(F,(-3.2,3.8,-.5,1.5),lambda t:1.72,HC,90,2,(.25,.48),(.25,0),smokemesh((.13,.125,.13),.55)); g_=farrow(GC(1.1),.6) if SHOT=='c' else None; H.bed.location=(3.05,.55,0)
    def frame(t,f):
        k=t/T
        if SHOT=='b': a=62*ss((t-.75)/1.5); swing(H.door,f,180+a); hx,hy=.89*0+.825*sin(rad(a)),.445-.825*cos(rad(a)); kp=(hx+.10*cos(rad(a)),hy+.10*sin(rad(a))-.0,1.0); go(st_(t,.95+.28*k,-.55,-78,ra=(kp[0]+.05,kp[1]-.03,1.02),tor=(16,0,8),look=(4,0,-6),dz=.40,curl=.6),f); expr(f,mouth_open=.10,eyebrows_left_inner_up=.5,eyebrows_right_inner_up=.5,eye_left_closure=blink(t,.5),eye_right_closure=blink(t,.5)); eyes(f,.0,0); camera(f,(1.75-.15*k,-1.35,1.45),(.25,-.05,1.02),27,-3+4*k,.9,5)
        else: u=ss(t/1.1); x=.62-1.55*u; a=78*(1-ss((t-1.05)/.55)); swing(H.door,f,180+a); z_=ss((t-1.05)/.4); go(crawl(min(t,1.1)+.06*z_,x,-.12,-90,1.1,low=.4-.2*z_,look=(-30+10*z_,0,-40*z_)),f); expr(f,mouth_open=.12); eyes(f,0,0); aim_arrow(g_,f,(-1.0-.1*k,-.45,.95),(-1,0,0),.75*ss((t-.35)/.2)); camera(f,(-.10-.60*k,-3.35+.15*k,1.25),(-.30-.35*k,0,1.02),27,2-3*k,.9,8)
elif SHOT=='e':        # tonight
    nightworld((.02,.03,.06)); H=house(char=0,front=-1.7,wallc=((.24,.30,.36),(.29,.36,.43))); H.bed.location=(2.95,.55,0); lamp((-1.2,.0,2.2),46,1.0,(0,0,0),(1,.80,.58)); lamp((2.0,.9,1.1),20,.25,(0,0,0),(1,.74,.45),kind='POINT'); moon(36); lamp((1.4,-1.5,1.9),16,1.0,(60,0,25),(1,.86,.72))
    def frame(t,f): k=t/T; a=70*(1-.92*ss((t-.55)/1.35)); swing(H.door,f,180+a); r_=rad(a); kx,ky=.825*sin(r_),.445-.825*cos(r_); go(st_(t,kx+.62,ky-.10,-84,ra=(kx+.10,ky,1.02),tor=(6,0,6),look=(6,0,-4),curl=.6),f); expr(f,mouth_corner_puller=.45,eye_left_closure=blink(t,.6,1.7),eye_right_closure=blink(t,.6,1.7)); eyes(f,0,-.1); camera(f,(2.25-.25*k,-1.50+.1*k,1.50),(.42,-.02,1.16),28,-3+4*k,.7,5)
s.cycles.transparent_max_bounces=12
for f in range(-1,F+2): frame(f/FPS,f)
after(); render(F,per)
