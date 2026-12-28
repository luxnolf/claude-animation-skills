"""In space without a suit, 28 shots.  python no_spacesuit.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
ST=dict(A=0,B=1.5,C=3.19,D=5.0,E=6.74,F=8.9,G=11.03,H=12.7,I=14.74,J=16.6,K=18.85,L=21.35,M=23.79,N=26.5,O=29.34,P=31.64,Q=33.5,R=34.86,S=37.4,T=39.4,U=41.43,V=43.3,W=45.78,X=47.1,Y=48.41,Z=50.5,a=52.75,b=54.55,end=56.5)
_k=list(ST); FRAMES={k:round(ST[_k[i+1]]*30)-round(ST[k]*30) for i,k in enumerate(_k[:-1])}
SHOT=sys.argv[1]; BLEND='airman.blend' if SHOT in 'MNORSTUVWX' else 'astro.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'air.py')).read()); exec(open(os.path.join(HERE,'orbit.py')).read()); F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; BLUE=(.030,.085,.30)
if BLEND=='astro.blend': dress(BLUE,BLUE)
def hold_breath(f,k=1,bl=0): face(0,{'mouth-compression':.9*k,'mouth-retraction':0,'eye-left-opened-up':.8*k*(1-bl),'eye-right-opened-up':.8*k*(1-bl),'eye-left-closure':bl,'eye-right-closure':bl,'eyebrows-left-inner-up':k,'eyebrows-right-inner-up':k,'eyebrows-left-up':.5*k,'eyebrows-right-up':.5*k,'mouth-open':0,'mouth-parling':.35*k},f)
def scream(f,k=1,t=0): face(0,{**fear(.6*k,1.35*k),'mouth-open':min(1,.95*k+.08*nz(t,14,2)),'eye-left-slit':.4*k,'eye-right-slit':.4*k,'eyebrows-left-down':.3*k,'eyebrows-right-down':.3*k},f)
def junk(F,p,seed=3,n=9,v=(0,-2.6,0)):   # loose things blown out with him
    R=random.Random(seed); ms=[flat('j%d'%i,c,.45) for i,c in enumerate(((.65,.66,.68),(.55,.09,.04),(.70,.50,.06),(.08,.18,.42)))]
    for i in range(n):
        o=box((0,0,0),(R.uniform(.05,.17),R.uniform(.04,.12),R.uniform(.02,.09)),R.choice(ms),None,.008); d=V((R.gauss(0,.65),R.uniform(-.5,.5),R.gauss(0,.65))); a=[R.uniform(-5,5) for _ in range(3)]; s0=V((R.uniform(-.4,.4),R.uniform(0,1.1),R.uniform(-.4,.4)))
        for f in range(-1,F+2): t=f/FPS; o.location=V(p)+s0+(V(v)*R_v(i)+d)*t; o.rotation_euler=[x*t for x in a]; key(o,f,'location','rotation_euler')
# ---------- the shots
if SHOT=='A':      # the hatch flies open and he goes with the air
    space((50,0,-28),5.0); stars(); earth((.10,.55,-1),48,turn=(20,30,0),F=F); S=station(); puffs(0,F,(0,-.3,0),14,1.5,(0,-4.6,0),1.9,al=.26); junk(F,(0,.1,0))
    for f in range(-1,F+2): t=f/FPS+.10; S.door.rotation_euler=(0,0,rad(-150*(1-exp(-t*6))-6*sin(t*9)*exp(-t*2))); key(S.door,f,'rotation_euler')
    def frame(t,f): k=t/T; u=t+.16; put(floaty(t,(-8,6*nz(t,3,1),10),1.3,0,(.72,-.40+.1*nz(t,4,3),1.70),(-.66,-.30,1.52+.1*nz(t,4,4))),f,spin((.05+.22*u,.55-2.5*u,-.02+.12*u),-14+46*u,10*u,-10+30*u)); scared(f,1,.8); eyes(f,0,0); camera(f,(.85-.2*k,-5.0-.5*k,.55),(.08,-.7,-.02),31,-8+9*k,2.4,6)
elif SHOT=='B':    # his face, the station falling away behind him
    space((62,0,-40),4.6); stars(); earth((-.5,.7,-1),40,turn=(60,0,20),F=F); S=station(door=False); S.in_.data.energy=160
    for f in(-1,F+1): S.e.location=(-.9,5.0+1.9*f/FPS,1.6); S.e.rotation_euler=(rad(-6),0,rad(10)); key(S.e,f,'location','rotation_euler')
    linear(S.e)
    def frame(t,f): k=t/T; put(floaty(t,(-4,8*nz(t,2,1),-14+20*k),1.0,4,(.46,-.44,1.55+.05*nz(t,5,3)),(-.40,-.46,1.38+.05*nz(t,5,4))),f,spin((0,0,1.0),4,-10+16*k,6)); scared(f,1,.55+.25*nz(t,6,2),blink(t,.75)); eyes(f,.25*sin(t*4),0); camera(f,(.35-.2*k,-1.22-.1*k,1.62),(.02,0,1.50),34,6-12*k,1.6,4)
elif SHOT=='C':    # tiny, between the station and the whole planet
    space((55,0,-60),5.0); stars(); earth((.0,1,-.62),60,turn=(100,20,0),F=F,spin=.6); S=station(door=False); S.e.location=(-3.0,5,2.6); S.e.rotation_euler=(rad(10),rad(-16),rad(-32))
    def frame(t,f): k=t/T; put(floaty(t,(-10,0,0),1.2,3),f,spin((1.15+.45*k,-1.0-.4*k,-1.75-.35*k),40+30*t,20,30*t)); scared(f,.9,.5); eyes(f,0,0); camera(f,(1.2,-13.5+.6*k,.4),(.2,0,-.35),24,-4+5*k,.6,8)
elif SHOT=='D':    # cheeks full, hand clapped over his mouth
    space((55,0,-50),4.6); stars(); earth((.7,1,-.75),55,turn=(140,40,0),F=F)
    def frame(t,f):
        k=t/T; q=ss((t-.25)/.35); H=TOP; put(body((0,0,0),(4,0,0),(-2+2*nz(t,5,1),3*nz(t,3,2),-6+12*k),(.36+.05*nz(t,3,3),-.34,1.20),(-.06-.36*(1-q),-.225-.12*(1-q),H-.055-.42*(1-q)),(.16,-.05,.25),(-.17,.1,.2),curl=.28,el=[(1,.2,1.0),(-1.1,-.15,H-.55)],toes=[(.1,-.6,-.8),(-.1,-.6,-.8)]),f,spin((0,0,1.0),0,-6+10*k,-10)); hold_breath(f,1,blink(t,.15)); eyes(f,.2*sin(t*3.5),.05); camera(f,(-.30+.42*k,-1.15+.06*k,1.60),(0,0,1.50),37,-5+9*k,1.5,4)
elif SHOT=='E':    # looking through him: the lungs blow up
    space((50,0,-40),2.6,fillk=1.3); stars(); earth((-.6,1,-.95),50,turn=(20,80,0),F=F); PB(bpy.data.materials['clothes']).inputs['Alpha'].default_value=.16; PB(bpy.data.materials['skin']).inputs['Alpha'].default_value=.55
    lm=flat('lung',(.95,.36,.34),.42,em=.75,emc=(1,.30,.28),coat=.4); L_=empty('lungs'); lob=[]; air_=flat('trach',(.75,.85,1),.4,em=.9)
    for sx in(-1,1):
        o=ball((0,0,0),1,lm,L_,seg=56)
        for v_ in o.data.vertices:
            x,y,z=v_.co; w_=(.78-.42*z) if z>0 else (.80+.16*z); v_.co=V((x*w_-.12*sx*(z<.1)*(1-abs(z))*.5,y*w_,z))*(1+.05*noise.noise(V((x*2,y*2,z*2+sx))))
        lob.append((o,sx))
    zc=(REST['spine_03'].to_translation().z+REST['neck_01'].to_translation().z)/2-.045; tube([(0,-.03,zc+.24),(0,-.03,zc+.10)],.013,air_,L_,8); [tube([(0,-.03,zc+.10),(sx*.035,-.03,zc+.06),(sx*.07,-.03,zc+.02)],.009,air_,L_,10) for sx in(-1,1)]; red=glow('red',(.85,.015,.01),.9); A_=[arrow(red,.20) for _ in range(6)]
    def frame(t,f):
        k=t/T; g=ss(t/1.7); sh=.010*sin(t*34)*ss((t-.9)/.6); P=body((0,0,0),(-4-6*g,0,0),(-4-8*g,0,0),(.42,-.10,1.0),(-.42,-.10,1.0),(.15,-.05,.12),(-.16,.05,.12),curl=.6+.3*g,toes=[(.1,-.6,-.8),(-.1,-.6,-.8)]); m=spin((0,0,1.0),0,2*nz(t,1,1),-10+16*k); put(P,f,m); hold_breath(f,1); eyes(f,0,0); stick(L_,P,m,'spine_03',f)
        for o,sx in lob: z=.70+.52*g+sh; o.location=(sx*(.066+.022*g),-.015,zc); o.scale=(.062*z*1.05,.068*z,.125*(.82+.30*g)); key(o,f,'location','scale')
        for i,o in enumerate(A_): sx=1 if i%2 else -1; h=(-.10,.0,.10)[i//2]; aim_arrow(o,f,m@V((sx*(.17+.05*g),-.14,zc+h*1.2)),m.to_quaternion()@V((sx,-.15,h*4)),.62*ss((t-.45-.08*(i//2))/.25)*(1+.08*sin(t*16)))
        camera(f,(.35-.45*k,-1.75+.25*k,1.42),(0,0,1.33),35,-3+5*k,1+1.4*g,5)
elif SHOT=='F':    # the same thing with a balloon
    space((52,0,-48),4.8); stars(); earth((.35,1,-.9),50,turn=(200,30,0),F=F); rb=flat('rubber',(.75,.03,.025),.22,coat=1); bn=ball((0,0,0),1,rb,None,seg=80); TE=1.72
    for v_ in bn.data.vertices:
        z=v_.co.z
        if z<-.2: q_=(-z-.2)/.8; v_.co.x*=1-.45*q_**2; v_.co.y*=1-.45*q_**2; v_.co.z=z-.16*q_**3
    kn_=lathe([(0,0,.05,.05),(.05,0,.02,.02),(.11,0,.055,.055)],rb,'kn',20); kn_.rotation_euler=(rad(-90),0,0); bits([(TE,(0,0,0),150,3.6,(0,0,-1.5),.24)],F,[rb],size=(.012,.06),g=0,stretch=.10); puffs(TE,F,(0,0,0),7,1.3,(0,0,0),2.2,al=.30,life=.6)
    def frame(t,f):
        k=t/T; put(stand(0)[0],f,(0,0,-90)); r=.20+.30*(clamp(t/TE)**1.6)+.004*sin(t*46)*ss((t-.9)/.6); w_=ss((TE-.02-t)/.001); bn.scale=(r*w_+1e-4,r*w_+1e-4,r*1.16*w_+1e-4); bn.rotation_euler=(rad(8*sin(t)),rad(-8+9*t),t*.6); key(bn,f,'scale','rotation_euler'); kn_.location=(0,0,-r*1.33); kn_.scale=(w_+1e-4,)*3; key(kn_,f,'location','scale'); camera(f,(.3-.4*k,-2.5+.1*k,.15),(0,0,-.02),33,-4+7*k,1+5*exp(-max(0,t-TE)*5)*(t>=TE),6)
elif SHOT=='G':    # let it out
    space((60,0,-46),4.8); stars(); earth((-.7,1,-.7),50,turn=(60,60,0),F=F); H=TOP
    puffs(.08,F,(0,-.17,1.60),16,.34,(.10,-1.1,-.10),.35,(.85,.93,1),.8,.34,1.0)
    def frame(t,f): k=t/T; q=ss((t-.02)/.18); put(floaty(t,(-14-4*q,3*nz(t,6,1),-22+8*k),1.0,2,(.55,-.05,1.05),(-.58,-.08,1.10)),f,spin((0,0,1.0),-4,-8+10*k,0)); scream(f,q,t); eyes(f,0,0); camera(f,(-.55+.2*k,-1.02,1.58),(-.02,-.03,1.52),37,7-11*k,2,4)
elif SHOT=='H':    # nobody hears it
    space((52,0,-60),5.0); stars(); earth((.25,1,-.28),70,turn=(150,10,0),F=F,spin=.6); puffs(-.3,F,(.05,-.05,.55),14,.7,(1.3,-.2,.5),.5,al=.3,life=1.5)
    def frame(t,f): k=t/T; put(body((0,0,0),(-16,0,0),(-26,0,0),(.62,.16,1.05+.04*nz(t,5,1)),(-.62,.16,1.05+.04*nz(t,5,2)),(.26,.05,.2),(-.22,.22,.28),curl=.8,toes=[(.1,-.4,-.9),(-.1,-.4,-.9)]),f,spin((-.1,0,0),8+8*k,8,62-14*k)); scream(f,1,t); eyes(f,0,0); camera(f,(.25,-3.4-1.3*k,.12),(.02,0,.0),28,-10+8*k,.8,8)
elif SHOT=='I':    # in one piece: he checks his hands
    space((55,0,-44),4.8); stars(); earth((.6,1,-.95),52,turn=(80,100,0),F=F)
    def frame(t,f): k=t/T; put(body((0,0,0),(10,0,0),(20-4*k,0,8-16*k),(.20+.02*nz(t,3,1),-.40,1.30),(-.20+.02*nz(t,3,2),-.40,1.32),(.17,-.16,.25),(-.17,.02,.18),curl=.18,toes=[(.1,-.6,-.8),(-.1,-.6,-.8)]),f,spin((0,0,1.0),0,-8+16*k,8-18*k)); expr(f,eyebrows_left_up=.8,eyebrows_right_up=.8,eye_left_opened_up=.5,eye_right_opened_up=.5,mouth_open=.25,eye_left_closure=blink(t,.5,.75),eye_right_closure=blink(t,.5,.75)); eyes(f,.15*sin(t*5),-.35); camera(f,(.75-.6*k,-2.35+.2*k,1.42),(0,-.05,1.28),31,-6+10*k,1,5)
elif SHOT=='J':    # the skin holds
    space((48,0,-36),4.6); stars(); earth((-.5,1,-.8),50,turn=(10,140,0),F=F); up=glow('up',(.02,.42,.85),1); A_=[arrow(up,.15) for _ in range(6)]
    def frame(t,f):
        k=t/T; P=body((0,0,0),(0,0,0),(0,0,10),(-.12,-.44,1.13),(-.46,-.05,1.0),(.15,-.05,.2),(-.15,.05,.2),curl=.14+.05*sin(t*4),el=[(.9,-.35,1.15),(-.9,.3,.9)]); m=spin((0,0,1.0),0,0,0); put(P,f,m); expr(f,eyebrows_left_up=.5,eyebrows_right_up=.5); eyes(f,.2,0); a=m@P.get('lowerarm_l').to_translation(); h=m@P.get('hand_l').to_translation(); d=(h-a).normalized(); s1=d.cross(V((0,0,1))).normalized(); s2=d.cross(s1).normalized()
        for i,o in enumerate(A_): u=(.15,.52,.90)[i//2]; q=(s2 if i%2 else -s2); z=ss((t-.35-.09*(i//2))/.22)*(1+.05*sin(t*9+i)); aim_arrow(o,f,a.lerp(h,u)+q*(.215*z+.045),-q,z*.98)
        c=a.lerp(h,.62); camera(f,(c.x+.30-.35*k,c.y-1.05,c.z+.10),(c.x-.02,c.y,c.z-.02),36,-8+10*k,1,4)
elif SHOT=='K':    # sunrise around the edge of the world: no ice on him
    space((84,0,176),5.0,fillk=.35); stars(); earth((0,.33,-1),46,turn=(40,200,0),F=F); sn=flat('sun',(1,.95,.85),1,em=60); so=ball((0,3000,0),62,sn); so.visible_diffuse=False; gl_=halo(); lamp((-1.6,-2.4,2.0),130,1.0,(60,0,-32),(.70,.82,1)); lamp((1.3,2.2,.8),260,.6,(90,0,150),(1,.80,.55))
    def frame(t,f): k=t/T; z=10+95*k; so.location=(420,3000,z); key(so,f); gl_.location=(405,2900,z); q=700+500*k; gl_.scale=(q*1.6,q*1.6,1); key(gl_,f,'location','scale'); put(floaty(t,(-12,0,30-10*k),.9,6),f,spin((-.15,0,.0),6*k,6,-24+18*k)); expr(f,mouth_open=.3,eyebrows_left_inner_up=.8,eyebrows_right_inner_up=.8,eye_left_opened_up=.4,eye_right_opened_up=.4,eye_left_closure=blink(t,.9,1.9),eye_right_closure=blink(t,.9,1.9)); eyes(f,.3,.1); camera(f,(.5-.4*k,-3.3+.2*k,.10),(.12,0,.12),29,3-5*k,.8,8)
elif SHOT=='L':    # his heat, leaving only as a glow
    space((55,0,-44),.5,fillk=.12); stars(); earth((.5,1,-1.05),50,turn=(120,60,0),F=F)
    for nm in('clothes','skin','shoes','hair'):
        mm=flat('th_'+nm,(.02,.004,.002),.8); t_=mm.node_tree; fc=t_.nodes.new('ShaderNodeLayerWeight'); fc.inputs[0].default_value=.45; b0=dict(clothes=.10,skin=0,shoes=.35,hair=.28)[nm]; ad=t_.nodes.new('ShaderNodeMath'); ad.inputs[1].default_value=b0; t_.links.new(fc.outputs['Facing'],ad.inputs[0]); t_.links.new(ramp(t_,ad.outputs[0],[(0,(1,.62,.14)),(.25,(1,.26,.03)),(.55,(.62,.03,.06)),(.9,(.12,.01,.16))]),PB(mm).inputs['Emission Color']); PB(mm).inputs['Emission Strength'].default_value=1.0
        for o in HERO:
            if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name==nm: 
                if nm!='hair': o.data.materials[0]=mm
    hm=bpy.data.materials.new('wave'); hm.use_nodes=True; t_=hm.node_tree; n_=t_.nodes; n_.clear(); o_=n_.new('ShaderNodeOutputMaterial'); fc=n_.new('ShaderNodeLayerWeight'); fc.inputs[0].default_value=.5; em_=n_.new('ShaderNodeEmission'); t_.links.new(ramp(t_,fc.outputs['Facing'],[(.60,(0,0,0)),(.95,(.50,.08,.015)),(1,(.0,.0,.0))]),em_.inputs[0]); tr=n_.new('ShaderNodeBsdfTransparent'); ad=n_.new('ShaderNodeAddShader'); t_.links.new(em_.outputs[0],ad.inputs[0]); t_.links.new(tr.outputs[0],ad.inputs[1]); t_.links.new(ad.outputs[0],o_.inputs[0]); wv=[ball((0,0,0),1,hm,seg=64) for _ in range(4)]
    def frame(t,f):
        k=t/T; put(floaty(t,(-10,0,-10),.9,8),f,spin((0,0,0),4,-5+8*k,16-20*k)); expr(f,mouth_open=.2,eye_left_closure=blink(t,.7),eye_right_closure=blink(t,.7)); eyes(f,0,0)
        for i,o in enumerate(wv): u=(t*.28+i/4)%1; z=.55+1.7*u; w_=min(1,u*6)*(1-u); o.location=(0,.5,0); o.scale=(z*.62,z*.2,z*1.02) if w_>.03 else (1e-4,)*3; key(o,f,'location','scale')
        camera(f,(-.5+.6*k,-4.0+.3*k,.1),(0,0,.02),29,-4+6*k,.7,8)
elif SHOT in 'MNO':  # 1960: an open basket under a balloon, nineteen miles up
    space((56,0,-46),4.8,amb=.03,fillk=1.2); stars(k=.5); earth((0,.42,-1) if SHOT=='M' else (.3,1,-1.15),16,turn=(70,20,0),k=1.25,F=F,spin=.05)
    gd=empty('gond'); al_=brushed('gal',(.46,.47,.48),.42); ol=flat('oliv',(.11,.13,.055),.8); w_=flat('gwh',(.62,.62,.60),.6); box((0,.1,-.07),(1.5,1.5,.12),al_,gd,.02)
    for x in(-.7,.7):
        for y in(-.6,.8): cyl((x,y,0),(x,y,2.35),.030,al_,gd)
    [cyl((x,-.6,z),(x,.8,z),.022,al_,gd) for x in(-.7,.7) for z in(.55,1.05,2.33)]; [cyl((-.7,.8,z),(.7,.8,z),.022,al_,gd) for z in(.55,1.05,2.33)]; [cyl((-.7,-.6,z),(.7,-.6,z),.022,al_,gd) for z in(2.33,)]; [box((x*.55,.55,.35),(.34,.4,.66),w_ if x>0 else al_,gd,.03) for x in(-1,1)]; [box((.71*x,.1,.30),(.02,1.35,.5),w_,gd,.004) for x in(-1,1)]
    hl,pk=suit(None,'gold',(.105,.125,.055),.016); bl=empty('bal')
    if SHOT=='M':
        bm_=flat('film',(.80,.83,.86),.35); lb=lathe([(0,0,.05,.05),(5,0,1.6,1.6),(12,0,5.0,5.0),(19,0,8.0,8.0),(25,0,8.6,8.6),(30,0,6.8,6.8),(33,0,3.4,3.4),(34,0,.3,.3)],bm_,'ball',64); lb.rotation_euler=(pi/2,0,0); lb.location=(0,.1,5.2); lb.parent=gd; [tube([(x,y,2.35),(x*.2,.1,5.3)],.012,al_,gd,6) for x in(-.7,.7) for y in(-.6,.8)]
        def frame(t,f): k=t/T; P,m=stand(t,.02,(.52,-.16,1.12),(-.52,-.16,1.10),(8,0,20-30*k),(4,0,0),x=0,y=-.05); put(P,f,m); stick(hl,P,m,'head',f); stick(pk,P,m,'spine_03',f); gd.rotation_euler=(rad(1.5*sin(t*.9)),rad(2*sin(t*.7)),rad(6*k)); key(gd,f,'rotation_euler'); camera(f,(3.6-1.6*k,-7.6+1.8*k,4.4-1.4*k),(0,0,3.0-1.1*k),22,-3+4*k,.8,8)
    else:
        def frame(t,f):
            k=t/T; q=ss((t-.15)/1.5) if SHOT=='O' else 0; j=.006*nz(t,9,1); P,m=stand(t,.0,(.40,-.12,.95),(-.13+j,-.50,1.36+j),(16,0,-10),(4,0,0),x=0,y=-.05,curl=.30-.16*q+.06*sin(t*3)*(SHOT=='N'),el=[(1,.4,.6),(-1.2,.1,.7)]); put(P,f,m); stick(hl,P,m,'head',f); stick(pk,P,m,'spine_03',f)
            if SHOT=='O':
                z=1+.42*q+.012*sin(t*11)*q; b=hero.pose.bones['hand_r']; b.scale=(z*1.06,z*.96,z*1.12); b.keyframe_insert('scale',frame=f)
            h=m@P.get('hand_r').to_translation(); camera(f,(h.x-.75+.35*k,h.y-1.25+.30*k,h.z+.22),(h.x+.03,h.y+.02,h.z+.06+.10*(SHOT=='N')),30 if SHOT=='N' else 36,5-8*k,.9,4)
elif SHOT=='P':    # his tongue, bubbling
    space((66,0,-20),4.4,fillk=1.6); stars(); earth((.8,1,-.6),50,turn=(30,30,30),F=F); tg=empty('tongue'); zm=TOP-.050; tm=flat('tng',(.52,.13,.12),.18,coat=1); PB(tm).inputs['Subsurface Weight'].default_value=0; to=ball((0,-.085,zm-.012),1,tm,tg,seg=40); to.scale=(.0225,.036,.0100); to.location.y=-.098; to.location.z=zm+.006; to.rotation_euler=(rad(9),0,0); wet=flat('spit',(.93,.86,.88),.03,em=.06,coat=1); PB(wet).inputs['Alpha'].default_value=.34; R=random.Random(5); BB=[]
    for i in range(70): o=ball((0,0,0),1,wet,tg,seg=20); a=R.uniform(-.80,.80); b=R.uniform(-.93,-.48); a*=math.sqrt(1-b*b); c=math.sqrt(max(0,1-a*a-b*b)); q=type(REST["head"]).Rotation(rad(9),3,"X")@V((.0225*a,.036*b,.0100*c)); BB.append((o,q.x,-.098+q.y,zm+.006+q.z,R.uniform(.0008,.0025),R.random(),R.uniform(1.4,2.8)))   # each sits on the tongue's own surface
    def frame(t,f):
        k=t/T; P=floaty(t,(-10,0,-8+6*k),.8,3); m=spin((0,0,1.0),0,0,0); put(P,f,m); face(0,{'mouth-open':.80,'eyebrows-left-inner-up':1,'eyebrows-right-inner-up':1,'eye-left-opened-up':.6,'eye-right-opened-up':.6,'mouth-retraction':.1},f); eyes(f,0,-.35); stick(tg,P,m,'head',f)
        for o,x,y,zs,r,p0,sp_ in BB: u=(t*sp_+p0)%1; z=r*(u**.6)*(1 if u<.92 else (1-u)/.08); o.location=(x,y,zs+z*.25); o.scale=(z+1e-5,)*3; key(o,f,'location','scale')
        hd=m@P.get('head')@REST['head'].inverted()@V((0,-.10,zm)); camera(f,(hd.x+.05-.04*k,hd.y-.40+.05*k,hd.z+.07),(hd.x,hd.y,hd.z+.004),74,-4+7*k,.35,7)
elif SHOT=='Q':    # a drop of water boils with no heat at all
    space((40,0,-60),4.0,fillk=1.2); stars(); e_=earth((-.4,1,-.85),50,turn=(160,120,0),F=F); wt=flat('drop',(.42,.68,.90),.04,em=.30,emc=(.30,.62,.95),coat=1); PB(wt).inputs['Alpha'].default_value=.62; dr=ball((0,0,0),.30,wt,seg=96); tx=bpy.data.textures.new('dr','CLOUDS'); tx.noise_scale=.55; te=empty('dt'); d=dr.modifiers.new('d','DISPLACE'); d.texture=tx; d.texture_coords='OBJECT'; d.texture_coords_object=te; d.strength=.55; d.mid_level=.5; bub=flat('bb',(.80,.92,1),.06,em=.25,coat=1); PB(bub).inputs['Alpha'].default_value=.5; R=random.Random(3); BB=[]
    for i in range(60): v_=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(); BB.append((ball((0,0,0),1,bub,seg=20),v_,R.uniform(.02,.085),R.random(),R.uniform(1.0,2.0)))
    bits([(.12*i,(0,0,0),12,1.2,(0,0,0),.20) for i in range(13)],F,[wt],size=(.006,.024),g=0,stretch=.05)
    def frame(t,f):
        k=t/T; put(stand(0)[0],f,(0,0,-90)); te.location=(t*.9,t*.6,-t*.8); key(te,f); dr.rotation_euler=(t*.5,t*.4,0); key(dr,f,'rotation_euler')
        for o,v_,r,p0,sp_ in BB: u=(t*sp_+p0)%1; z=r*u**.7*(1 if u<.93 else (1-u)/.07); o.location=v_*(.12+.20*u); o.scale=(z+1e-4,)*3; key(o,f,'location','scale')
        camera(f,(.2-.3*k,-1.75+.15*k,.12),(0,0,0),36,-5+8*k,.7,6)
elif SHOT in 'RSTUVWX':  # 1966: the test chamber
    chamber(); hl,pk=suit(None,'clear',(.60,.61,.62),.020); hm=flat('hose',(.62,.24,.05),.5); HS=Cable(.026,hm,80,10); cn=brushed('conn',(.6,.6,.62),.25); co=cyl((0,0,0),(0,0,.07),.036,cn); co.rotation_mode='QUATERNION'; TE=.62 if SHOT=='S' else -1
    PRT=V((.105,-.205,1.30)); WALL=V((2.1,.6,1.2))
    def hose(P,m,t,f,on):
        a=(m@P.get('spine_03')@REST['spine_03'].inverted())@PRT
        if on: b=a+V((.10,-.20,-.10))
        else: u=t-TE; w_=min(1,u*5); a=a+V((.28*w_+.10*sin(u*14)*exp(-u*1.2),-.34*w_-.06*sin(u*17)*exp(-u),-.10-.62*min(1.3,u*1.3)+.10*sin(u*12)*exp(-u))); b=a+V((.18,-.10+.12*sin(u*9)*exp(-u),-.10))
        p=[a,b,V((.75,-.55,.45)),V((1.5,-.2,.35)),WALL]; U=np.linspace(0,1,60); P_=np.array([[float(x) for x in keys(u_*4,[(i,tuple(q)) for i,q in enumerate(p)])] for u_ in U]); HS.set(P_); d=(V(P_[1])-V(P_[0])).normalized(); co.location=a-d*.03; co.rotation_quaternion=d.to_track_quat('Z','Y'); return a,d
    HP={}
    if SHOT=='S': puffs(TE,F,(.14,-.30,1.24),12,.55,(.5,-1.6,.1),.5,(.92,.95,1),.95,.5,.7); jm=flat('jt',(.8,.86,.92),.3,em=.3); bits([(TE+.02*i,(.13,-.26,1.27),5,.5,(.8,-3.0,.3),.012) for i in range(24)],F,[jm],size=(.002,.007),g=0,stretch=1.2,drag=2)
    if SHOT=='W': [puffs(.05+.12*i,F,(x,-1.2+.8*(i%3),z),9,1.7,(-1.9*(1 if x>0 else -1),-.2,-.5),.9,(.95,.97,1),.95,.5,1.4) for i,(x,z) in enumerate(((2.1,2.6),(-2.1,2.6),(2.1,.7),(-2.1,.7)))]
    def fallen(t): return body((0,0,0),(-2+1.0*sin(t*5),0,0),(-6,0,26),(.62,.02,1.02),(-.58,.06,.86),(.20,-.05,.10),(-.17,.04,.08),curl=.3,el=[(.9,.2,1.1),(-.9,.2,1.0)],toes=[(.4,-.8,-.4),(-.4,-.8,-.4)]),M.Translation((0,.2,.20))@M.Rotation(rad(8),4,'Z')@M.Rotation(rad(-90),4,'X')@M.Translation((0,0,-.95))
    def frame(t,f):
        k=t/T; go_=lambda P,m:(put(P,f,m),stick(hl,P,m,'head',f),stick(pk,P,m,'spine_03',f),HP.__setitem__(f,(P,m)))
        if SHOT=='R': go_(*stand(t,.02,(.38,-.16+.05*nz(t,2,1),1.02+.1*ss((t-.9)/.5)),(-.40,-.20,1.05),(4,0,-14+22*k),(3,3*nz(t,1.5,3),0),w=.17)); expr(f,eye_left_closure=blink(t,.6,1.9),eye_right_closure=blink(t,.6,1.9)); eyes(f,.1*sin(t*2),0); camera(f,(-1.4+1.0*k,-4.3+.8*k,1.15+.1*k),(.05,.1,1.05),27,-4+5*k,.8,6)
        elif SHOT=='S': q=ss((t-TE)/.2); go_(*stand(t,.02+.03*q,(.40-.16*q,-.20-.16*q,1.02+.22*q),(-.40+.2*q,-.20-.14*q,1.02+.2*q),(6+18*q,0,10*q),(2-8*q,0,0),w=.17)); scared(f,q,.5*q); eyes(f,0,-.3*q); camera(f,(.62-.25*k,-1.55+.1*k,1.36),(.06,-.05,1.30),32,-4+7*k,1+2*q*exp(-max(0,t-TE)*3),4)
        elif SHOT=='T': q=ss(t/.5); st_=.16*sin(t*7)*q; go_(*stand(t,.05+.10*q,(.55,-.40+.1*nz(t,4,1),1.30),(-.50,-.42+.1*nz(t,4,2),1.22),(-6,8*nz(t,3,3),14*sin(t*3)),(-12*q,7*sin(t*3.4),0),w=.20,y=.0+.35*t,x=.10*sin(t*2.6),kn=[(.3,-2.5,.6),(-.3,-2.5,.6)])); scared(f,1,.55); eyes(f,.2*sin(t*5),0); camera(f,(.9-1.0*k,-3.2+.7*k,1.0),(0,.2,1.08),29,-7+13*k,2.2,5)
        elif SHOT=='U': go_(*stand(t,.10,(.50,-.35,1.2),(-.5,-.35,1.2),(-10+4*nz(t,3,1),6*nz(t,2,2),8*sin(t*2)),(-6,4*sin(t*3),0),w=.2)); b=.45*ss((t-.7)/.9); face(0,{'mouth-open':.62+.05*nz(t,10,3),'eyebrows-left-inner-up':1,'eyebrows-right-inner-up':1,'eye-left-closure':max(b,blink(t,.5)),'eye-right-closure':max(b,blink(t,.5)),'eye-left-opened-up':.4*(1-b),'eye-right-opened-up':.4*(1-b)},f); eyes(f,0,.25*ss((t-.7)/.9)); camera(f,(-.32+.3*k,-1.05+.12*k,1.55),(0,0,1.48),38,5-10*k,1.6,4)
        elif SHOT=='V':
            a=clamp((t-.15)/.95)**2.0*90; b=ss((t-.0)/.4); la=(.55+.1*b,-.30+.25*b,1.40); P=body((0,0,0),(-8*b,0,0),(-12*b,0,10*b),la,(-.58,-.10,1.25),(.18,-.02,ANK),(-.17,.05,ANK),curl=.3,el=[(.9,.2,1.1),(-.9,.2,1.0)],kn=[(.2,-2.5,.5),(-.2,-2.5,.5)]); u=max(0,t-1.10); bo=.05*exp(-u*6)*abs(sin(u*14)) if t>1.1 else 0; m=M.Translation((0,.4,.10*(a/90)+bo))@M.Rotation(rad(-a),4,'X'); go_(P,m); b_=min(.97,.5+ss(t/.5)); face(0,{'mouth-open':.3,'eye-left-closure':b_,'eye-right-closure':b_},f); eyes(f,0,.3); camera(f,(1.75-.5*k,-2.3+.3*k,.70),(.05-.25*ss((t-.3)/.8),.75-.15*k,.95-.70*ss((t-.3)/.8)),30,-6+9*k,1.2+6*exp(-u*5)*(t>1.1),5)
        elif SHOT=='W': go_(*fallen(t)); face(0,{'mouth-open':.25,'eye-left-closure':.97,'eye-right-closure':.97},f); eyes(f,0,0); camera(f,(1.3-.4*k,-2.6+.2*k,1.75),(0,.35,.45),25,6-9*k,1.6,6)
        else: q=ss((t-.35)/.14); P,m=fallen(t); go_(P,m); b=(1-q)*.97+q*blink(t,.72,.86); face(0,{'mouth-open':.25+.35*q,'eye-left-closure':b,'eye-right-closure':b,'eye-left-opened-up':.8*q*(1-b),'eye-right-opened-up':.8*q*(1-b),'eyebrows-left-up':.8*q,'eyebrows-right-up':.8*q},f); eyes(f,.25*sin(max(0,t-.5)*7),0); hd=m@P.get('head').to_translation(); camera(f,(hd.x+.30-.2*k,hd.y-.42,hd.z+.88-.08*k),(hd.x+.01,hd.y+.07,hd.z+.05),38,24-10*k,1.2,4)
    if SHOT=='V': hide([HS.o,co])
    def per(t,f): P,m=HP[f]; hose(P,m,t if SHOT=='S' else t+2,f,SHOT=='R' or (SHOT=='S' and t<TE))
elif SHOT=='Y':    # someone in a suit gets hold of his wrist
    space((55,0,-44),4.8); stars(); earth((-.3,1,-.85),50,turn=(210,60,0),F=F); S=station(door=False); S.e.location=(3.4,7.5,1.5); S.e.rotation_euler=(0,rad(8),rad(28)); G_=guest('friend.blend'); who(G_); hl,pk=suit(G_); who(hero); wire_=flat('teth',(.75,.76,.78),.5); TT=Cable(.010,wire_,60,8); Mg={}
    def frame(t,f):
        k=t/T; q=ss((t-.10)/.7); H_=V((.06,-.30,.34)); who(hero); m=spin((-.44,0,-.16),6,-14-5*q,-14); hd=m.inverted()@V(H_); P=body((0,0,0),(-4,0,0),(-14,10,-10),tuple(hd.lerp(V((.60,-.30,1.25)),1-min(1,q*1.0+.35))),(-.50,-.22,1.0+.03*nz(t,2,1)),(.16,-.10,.25),(-.17,.12,.18),curl=.3,toes=[(.1,-.6,-.8),(-.1,-.6,-.8)]); put(P,f,m); b=.9 if t<1.3 else .9-.2*sin(t*8); face(0,{'mouth-open':.35,'eye-left-closure':b,'eye-right-closure':b},f); eyes(f,0,.2)
        who(G_); mg=spin((.56+.55*(1-q),.02,.02+.12*(1-q)),12,14,26); hg=mg.inverted()@V(H_); Pg=body((0,0,0),(8,0,0),(10,0,14),(.5,-.3,1.30),tuple(hg.lerp(V((-.55,-.45,1.35)),1-min(1,q+.25))),(.18,.10,.18),(-.16,-.1,.28),curl=.55,toes=[(.1,-.6,-.8),(-.1,-.6,-.8)]); put(Pg,f,mg); stick(hl,Pg,mg,'head',f); stick(pk,Pg,mg,'spine_03',f); Mg[f]=mg; who(hero); camera(f,(.5-.4*k,-4.7+.7*k,.25),(.10,0,.0),27,-6+9*k,1,6)
    def per(t,f): a=Mg[f]@V((0,.30,1.0)); b=V((3.1,6.2,1.5)); TT.set([tuple(a.lerp(b,u)+V((.25*sin(u*7+t),0,-.55*sin(pi*u)+.12*sin(u*11+t*2)))) for u in np.linspace(0,1,24)])
elif SHOT in 'Zb':  # inside the airlock
    world_col((.4,.55,.9),.05); stars(); wl=tiles('awl',(.50,.51,.52),(.45,.46,.47),.55,.5,(.20,.20,.21),.5,.5,.012,'w'); gr=brushed('agr',(.42,.43,.45),.36); n=64; e=empty('al'); v=[(1.25*cos(2*pi*i/n),y,1.1+1.25*sin(2*pi*i/n)) for y in(-3.2,1.6) for i in range(n)]; mesh('w',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],wl,e,True)
    bk=[]; v=[(r*cos(2*pi*i/n),1.6,1.1+r*sin(2*pi*i/n)) for r in(1.27,.74) for i in range(n)]; mesh('bw',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],wl,e); ring((0,1.57,1.1),.76,.05,gr); yl=flat('hr',(.70,.48,.05),.4); [tube([(x*1.18,y0,1.1),(x*1.06,y0+.05,1.1),(x*1.06,y0+.95,1.1),(x*1.18,y0+1.0,1.1)],.02,yl,e) for x in(-1,1) for y0 in(-1.6,.2)]; [ring((0,y,1.1),1.24,.035,gr) for y in(-2,-.9,.3,1.3)]; [box((.0,y,2.28),(.5,.30,.06),flat('lt',(1,.96,.9),.5,em=5 if SHOT=='Z' else .4),e,.01) for y in(-1.4,.6)]; [box((sx*.95,.9,z),(.3,.7,.35),flat('bag',(.62,.60,.55),.9),e,.06) for sx in(-1,1) for z in(.55,1.75)]
    earth((.2,1,-.35),55,turn=(30,10,0),F=F); D_=empty('d'); D_.location=(-.82,1.66,1.1); g=lathe([(-.05,0,.70,.70),(-.03,0,.76,.76),(.05,0,.76,.76),(.08,0,.6,.6)],wl,'dr',56); g.location=(.82,0,0); g.parent=D_; ring((.82,-.06,0),.32,.022,yl,D_); [box((.82,-.07,0),d,yl,D_) for d in((.62,.02,.04),(.04,.02,.62))]
    if SHOT=='Z':
        lamp((0,-1.4,2.2),45,.5,(0,0,0)); lamp((0,.5,2.2),35,.5,(0,0,0)); lamp((-.3,-2.6,1.4),16,.7,(80,0,-10),(.8,.9,1)); [puffs(.62,F,(x,.2,1.9),8,.9,(-x*1.2,-.6,-.5),.7,(.95,.97,1),.9,.42,1.3) for x in(-1.0,1.0)]
        def frame(t,f):
            k=t/T; D_.rotation_euler=(0,0,rad(112*(1-ss(t/.62)))); key(D_,f,'rotation_euler'); q=ss((t-1.15)/.16); P=body((0,0,0),(8-18*q,0,0),(12-34*q,0,-10),(.42,-.20,1.05+.25*q),(-.42,-.24,1.0+.22*q),(.18,-.20,.32),(-.16,.05,.24),curl=.35,toes=[(.1,-.6,-.8),(-.1,-.6,-.8)]); put(P,f,spin((0,-.15-.2*k,1.05),-8+10*k,12-8*k,14)); b=.95*(1-q)+blink(t,1.55); face(0,{**fear(.5*q,1.0*q),'mouth-open':.25+.65*q,'eye-left-closure':min(1,b),'eye-right-closure':min(1,b),'eye-left-opened-up':.9*q,'eye-right-opened-up':.9*q},f); eyes(f,0,0); camera(f,(.35-.3*k,-2.75+.35*k,1.35),(0,0,1.25),25,-6+9*k,1.2+3*exp(-abs(t-.62)*8),5)
    else:   # the hatch, a second before it goes: back to the start
        rd_=flat('alarm',(1,.05,.02),.4,em=1); box((0,1.45,2.12),(.22,.10,.08),rd_,None,.02); al=lamp((0,1.1,2.0),1,.3,(30,0,0),(1,.10,.05)); lamp((.2,-2.6,1.7),13,.6,(78,0,6),(.7,.85,1)); lamp((0,-1.4,2.2),9,.5,(0,0,0),(1,.9,.8)); lk=glow('leak',(.75,.88,1),4); st_=ring((0,1.60,1.1),.75,.012,lk)
        def frame(t,f):
            k=t/T; p=.5+.5*sin(t*11); al.data.energy=60*p+4; al.data.keyframe_insert('energy',frame=f); q_=PB(rd_).inputs['Emission Strength']; q_.default_value=12*p+.3; q_.keyframe_insert('default_value',frame=f); j=ss((t-.5)/1.2); D_.rotation_euler=(rad(.5*sin(t*60)*j),0,rad(.8*j+.5*sin(t*47)*j)); key(D_,f,'rotation_euler'); q=ss((t-.35)/.3)
            put(body((0,0,0),(6,0,0),(2-4*q,0,-16+176*q*.0),(.50,-.10,1.25),(-.62,.30,1.10),(.17,-.10,.22),(-.17,.06,.2),curl=.6),f,spin((.10,-.55,1.08),0,0,150-40*q)); scared(f,.9*q,.3*q,blink(t,.3)); eyes(f,.2*q,0); camera(f,(-.30+.2*k,-2.35+.5*k,1.42),(.02,.6,1.15),25,4-6*k,1+3*j,5)
elif SHOT=='a':    # so what did you do with your breath?
    space((56,0,-46),4.8); stars(); earth((.1,1,-.72),50,turn=(250,20,0),F=F)
    def frame(t,f): k=t/T; q=ss((t-.9)/.25); put(floaty(t,(-4,0,4*sin(t*2)),.7,5,(.44,-.20,1.15),(-.44,-.20,1.12)),f,spin((0,0,1.0),0,-3+6*k,0)); (hold_breath(f,1,blink(t,.35)) if t<.9 else face(0,{'mouth-compression':.9*(1-q),'mouth-open':.55*q,'eyebrows-left-up':.8,'eyebrows-right-up':.8,'eye-left-opened-up':.6,'eye-right-opened-up':.6,'eye-left-closure':blink(t,1.45),'eye-right-closure':blink(t,1.45)},f)); eyes(f,0,0); camera(f,(.05,-1.55+.42*k,1.56),(0,0,1.50),36,-2+4*k,.7,4)
s.cycles.transparent_max_bounces=40
for f in range(-1,F+2): frame(f/FPS,f)
render(F,per)
