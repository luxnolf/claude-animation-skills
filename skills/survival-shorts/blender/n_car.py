"""New widescreen car scenes: the wet bend, floating, the dark, dialling, the one at home, the car on the hook."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'n_pre.py')).read()); BLEND='driver.blend'
exec(rd('air.py')); exec(rd('carstage.py')); exec(cutout(rd('sinking_car.py'),'def river(','if SHOT==')); after=lambda:None; dress((.55,.42,.06))
def rain(F,n=420,box_=(7,9,6),c=(0,0,2),v=11,slant=(.8,0)):
    m=flat('rain',(.65,.75,.85),.2,em=.35); PB(m).inputs['Alpha'].default_value=.38; R=random.Random(3); bpy.ops.mesh.primitive_cylinder_add(radius=.0028,depth=.34,vertices=5); d=bpy.context.object; d.data.materials.append(m); d.hide_render=True; L=box_[2]
    for i in range(n):
        o=bpy.data.objects.new('rn',d.data); s.collection.objects.link(o); x,y,z=[R.uniform(-1,1)*b for b in box_]; o.rotation_euler=(0,-math.atan2(slant[0],v),0)
        for f in range(-1,F+2): z_=(z-v*f/FPS)%(2*L)-L; o.location=(c[0]+x+slant[0]*(-z_)/v,c[1]+y,c[2]+z_); key(o,f)
        for q in curves(o): [setattr(k_,'interpolation','CONSTANT') for k_ in q.keyframe_points]
def handset(par,big=False):
    ph=empty('ph'); ph.rotation_mode='QUATERNION'; soft_((0,0,0),(.074,.009,.152),flat('phb',(.02,.02,.022),.3),ph,.004); box((0,-.0052,0),(.066,.001,.140),flat('scr2',(.03,.10,.16),.1,em=1.4),ph); wh=glow('up',(.9,.95,1),1.5); gr=glow('green',(.05,.75,.20),2.0); bpy.ops.mesh.primitive_cylinder_add(radius=.012,depth=.002,location=(0,-.0062,-.052),rotation=(pi/2,0,0),vertices=32); o=bpy.context.object; o.data.materials.append(gr); o.parent=ph
    for i in range(12): bpy.ops.mesh.primitive_cylinder_add(radius=.0068,depth=.002,location=(-.019+.019*(i%3),-.0062,.030-.019*(i//3)),rotation=(pi/2,0,0),vertices=20); o=bpy.context.object; o.data.materials.append(flat('key',(.20,.30,.38),.4,em=.9)); o.parent=ph
    for i in range(3): text('911'[i],(-.012+.012*i,-.0066,.052),.020,wh,ext=.0004,par=ph)
    ph.parent=par; return ph
if SHOT in('road','road2'):
    world_c=(.36,.41,.46); world_col(world_c,.85); fill(.5,(35,0,20),(.85,.92,1)); water((.060,.052,.030),wave=.6); shore(150,13,120,0,170,60,3,.6,.2); hills(300,1200,90,(.05,.07,.055),700,world_c,1)
    asp=rough('wet',(.012,.013,.015),(.030,.031,.034),5,.16,.35); vg=rough('verge',(.035,.055,.02),(.07,.09,.035),2.2,.95,.7); wl=flat('wl',(.60,.60,.56),.35); yl=flat('yl',(.62,.42,.03),.35); Rm=30.0; ZR=1.6
    def ang(y): return y/Rm      # the road runs along -Y, then bends away to +X
    def pt(u,o_):    # u metres along the road from the bend start, o_ metres to the outside (its -Y/-X side)
        if u<0: return (-o_*1.0,-u,ZR)
        a=min(u/Rm,1.35); r=Rm+o_; return (Rm-r*cos(a),-r*sin(a),ZR)
    us=list(np.linspace(-70,0,24))+list(np.linspace(1,40,44))
    def strip(o0,o1,m,dz=0): v=[]; [v.extend([(*pt(u,o0)[:2],ZR+dz),(*pt(u,o1)[:2],ZR+dz)]) for u in us]; return mesh('st',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(us)-1)],m)
    strip(-3.8,3.8,asp); strip(3.35,3.50,wl,.006); strip(-3.50,-3.35,wl,.006); [strip(o_-.06,o_+.06,yl,.006) for o_ in(-.13,.13)]; strip(-40,-3.8,vg,-.03); strip(3.8,5.4,vg,-.02)
    v=[]; [v.extend([(*pt(u,5.4)[:2],ZR-.02),(*pt(u,9.5)[:2],-1.2)]) for u in us]; mesh('bank',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(us)-1)],vg)
    P_=[pine(12,i+3,0,.6,'rd%d'%i) for i in range(3)]; R=random.Random(4); plant(P_,[(pt(u,-R.uniform(9,30))[0],pt(u,-R.uniform(9,30))[1],ZR-.3) for u in np.linspace(-66,30,60)],4,(.7,1.2)); [cyl((*pt(u,4.4)[:2],ZR-.1),(*pt(u,4.4)[:2],ZR+.75),.05,wl) for u in range(-64,34,6)]
    sg=empty('sign'); x,y,_=pt(9,4.7); sg.location=(x,y,ZR); cyl((0,.03,0),(0,.03,2.0),.03,flat('post',(.4,.4,.42),.4,.8),sg); box((0,0,1.85),(1.5,.03,.5),yl,sg,.02)
    for i in(-1,0,1): text('>',(-.45*i,.025,1.86),.50,flat('blkk',(.01,.01,.01),.5),(90,0,180),par=sg)
    box((0,-.02,1.85),(1.48,.012,.48),bpy.data.materials['post'],sg,.02)
    C=car(inside=False); hide(HERO); PB(C.tl).inputs['Emission Strength'].default_value=5; rain(F,520,(6,9,4),(0,0,3)) if SHOT=='road' else rain(F,420,(5,8,4),(-1,-4,3))
    hlp=[lamp((x,-2.35,.62),260,.10,(82,0,0),(1,.95,.82),C.e,kind='AREA') for x in(-.62,.62)]
    W2=flat('spw',(.7,.76,.8),.25,em=.1); v0=17.0; y0=26 if SHOT=='road' else 9.5
    bits([(i/60.,(sx*.79,y0-v0*i/60.+1.6,ZR+.05),3,1.2,(sx*.4,3.5,1.6),.25) for i in range(int(F/FPS*60)) for sx in(-1,1)],F,[W2],size=(.006,.03),stretch=.3)
    def frame(t,f):
        k=t/T; y=y0-v0*t; put(stand(0)[0],f,(0,0,-60)); pose(C,f,(0,y,ZR),(1.5 if SHOT=='road2' and y>-1 else 0)+5*ss((-y-6)/4),1.2*sin(t*5),keys(t,[(0,0),(.5,2),(1.5,-5 if SHOT=='road2' else 1)]))
        for w in C.wheels: w.rotation_euler=(-(v0*t)/.33,0,rad(-10*ss(t/.4)) if SHOT=='road2' and w.location.y<0 else 0); key(w,f,'rotation_euler')
        if SHOT=='road': camera(f,(1.9-.2*k,y+7.4,ZR+2.5),(1.4+.5*k,y-9,ZR+.35),26,-1.5+2*k,2.2,8)
        else: camera(f,(-3.6+.6*k,-13.5,ZR+.55),(-.3,y-.6,ZR+.62),28,4-7*k,3,6)
    per=lambda t,f:hit(t,99)
elif SHOT in('floating','floating2'):
    river(); C=car(); inrig(C); lamps(.9); rn=None
    def frame(t,f):
        k=t/T; p=float_(t+1.2,.04+.02*t,1.25); pose(C,f,*p); q=ss((t-.7)/.4); go(sit(t,look=(-4,0,-24*(1-q)+26*q)),f); scared(f,.55,.18,blink(t,.65,1.7)); eyes(f,-.15+.3*q,0)
        if SHOT=='floating': camera(f,(8.0-1.0*k,-7.6+.7*k,3.1-.35*k),(0,0,.12),30,-2+3*k,.9,8)
        else: camera(f,(3.3-.25*k,-3.4+.35*k,.42+.05*k),(.2,-.1,.30),29,3-5*k,1.3,5)
    per=lambda t,f:hit(t,99)
elif SHOT=='dark': # under water, no light but the dash, and which way is up?
    fin=deep(6,(.0035,.028,.034),2.6,-3.4,F); C=car(); inrig(C); after=fin; motes(F,220,(1.6,1.6,1.0),(1.2,-.9,.7))
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.data.type=='SUN': o.data.energy*=.22
        if o.name.startswith('top'): o.hide_render=True
    lamp((.30,-.80,.93),14,.22,(70,0,10),(.45,1,.80),C.e); lamp((-.3,.1,1.36),9,.4,(0,0,0),(.45,.80,.95),C.e); fl=[]; bubbles([(.05*i,(.38,-.32,1.12),2,.25,(.25*sin(i),-.1,-.9),.12) for i in range(int(F/FPS/.05))],F,(.003,.014))
    def frame(t,f):
        k=t/T; r=ss((t-1.7)/1.3); an=12+150*r; pose(C,f,(-.65*sin(rad(an)),0,.65-.65*cos(rad(an))-.10*k),18*(1-r)+5*sin(t),an,0); w=.05*sin(t*3)
        go(sit(t,la=(.60,-.30+w,1.16),ra=(.13+w,-.42,1.14-.04*sin(t*2.4)),tor=(-4,3*sin(t*2),0),look=(-12,0,28*sin(t*2.0)),curl=.15,z=.56),f); face(0,{'mouth-compression':.8,'cheek-balloon':.7,'cheeks-left-balloon':.7,'eye-left-opened-up':.9,'eye-right-opened-up':.9,'eyebrows-left-inner-up':1,'eyebrows-right-inner-up':1},f); eyes(f,.2*sin(t*3),0)
        camera(f,(2.35-.25*k,-1.75+.3*k,1.05-.05*k),(.15,-.10,.85-.25*r),27,-4+10*r,1.4,4)
elif SHOT=='phoneout':
    river(); C=car(); C.ws.hide_render=True; inrig(C); lamps(1.5); ph=handset(C.e); lamp((.30,-.08,1.12),.30,.05,(0,0,0),(.6,.85,1),C.e,kind='POINT')
    def frame(t,f):
        k=t/T; p=float_(t,.06+.03*t,.8); pose(C,f,*p); q=ss(t/.7); w=.004*nz(t,5,1); tp=max(0,sin((t-.8)*9))*(t>.8); go(sit(t,la=(.46-.02*q,-.31+.02*tp,.96+.10*q),ra=(.29,-.33,.86+.17*q),tor=(8*q,0,0),look=(24*q,0,3),curl=.55),f); face(0,{**fear(.6,.16),'eye-left-closure':max(.15,blink(t,1.4)),'eye-right-closure':max(.15,blink(t,1.4))},f); eyes(f,0,.3)
        ph.location=(.335,-.385+.0*q,.92+.17*q+w); ph.rotation_quaternion=Q((0,0,1),rad(186))@Q((1,0,0),rad(38)); key(ph,f,'location','rotation_quaternion'); mw=M.Translation(p[0]); camera(f,mw@V((-.06+.05*k,.16-.06*k,1.34)),mw@V((.42,-.46,1.03)),27,3-5*k,.8,3.4)
    per=lambda t,f:hit(t,99)
elif SHOT=='nightcar':   # tonight, at home
    night((.006,.014,.045),(.045,.075,.14),(46,0,35),1.6); dr=rough('drive',(.06,.062,.066),(.11,.11,.115),1.4,.6,.3); box((0,0,-.05),(60,60,.1),dr); gr=rough('lawn',(.015,.035,.012),(.03,.06,.02),4,1,.6); [box((x*10,-3,.0),(12,40,.12),gr) for x in(-1,1)]
    sd=rough('siding',(.24,.26,.30),(.30,.32,.36),.8,.8,.1); wt=flat('trimw',(.62,.62,.60),.5); HY=5.2; box((0,HY+2,1.6),(13,4,3.2),sd)
    for z in np.arange(.2,3.2,.22): box((0,HY-.01,z),(13,.03,.012),flat('gap',(.06,.07,.08),.9))
    box((0,HY-.04,1.10),(4.7,.06,2.2),wt); [box((0,HY-.08,.28+.52*i),(4.4,.04,.49),rough('gdoor',(.42,.42,.41),(.50,.50,.48),.6,.5,.05),None,.01) for i in range(4)]; box((4.4,HY-.05,1.7),(1.5,.06,1.2),wt); box((4.4,HY-.09,1.7),(1.34,.02,1.04),flat('wwin',(1,.62,.25),.5,em=3.2)); box((4.4,HY-.11,1.7),(.05,.02,1.04),wt); box((4.4,HY-.11,1.7),(1.34,.02,.05),wt)
    rf=mesh('roof',[(-7,HY-.5,3.1),(7,HY-.5,3.1),(7,HY+3,5.0),(-7,HY+3,5.0)],[(0,1,2,3)],rough('shingle',(.03,.03,.035),(.06,.06,.065),3,.9,.5),None,False,.12)
    for x in(-2.75,2.75): box((x,HY-.16,2.05),(.14,.14,.26),flat('lan',(1,.70,.36),.4,em=9)); lamp((x,HY-.35,2.0),42,.12,(20,0,0),(1,.72,.42),kind='POINT')
    lamp((3.6,-3.4,3.8),260,1.6,(48,0,46),(.55,.70,1)); C=car((.03,.10,.24)); hide(HERO); pose(C,0,(0,1.0,0),0,0,24); gr_=glow('green',(.10,.60,.95),2.4); wo=tube([(gx(z)+.012,y,z) for y,z in((-.88,.975),(.20,.975),(.225,1.435),(-.265,1.425),(-.88,.975))],.011,gr_,C.e,200)
    def frame(t,f):
        k=t/T; put(stand(0)[0],f,(0,0,-60)); pose(C,f,(0,1.0,0),0,0,24)
        wo.hide_render=t<1.35; wo.keyframe_insert('hide_render',frame=f); camera(f,(5.0-1.7*k,-3.4+1.5*k,1.55-.15*k),(.25+.5*k,1.1,.85+.12*k),33,-1+2*k,.7,5.6)
elif SHOT=='carlift':    # the same pull would take a car off the ground
    day(70,(48,0,30),3.6); asp=rough('asph',(.10,.10,.10),(.17,.165,.155),1.3,.92,.5); box((0,0,-.05),(300,300,.1),asp); gs=rough('grass',(.05,.10,.025),(.09,.15,.04),4,1,.5); box((0,32,.02),(300,50,.1),gs); shore(26,7,60,0,60,24,5,.6); C=car((.42,.012,.012)); hide(HERO); yl=flat('jib',(.72,.40,.02),.45,.2); hk=[Cable(.018,flat('wr',(.16,.16,.17),.4,.8),4,8) for _ in range(5)]; TOPS=[(x,y,.35) for x in(-.86,.86) for y in(-1.0,1.0)]; box((0,0,2.85),(.30,.16,.34),yl,C.e,.03); cyl((0,-.10,2.85),(0,.10,2.85),.13,flat('blkk',(.02,.02,.02),.5),C.e,28); up=glow('up',(.02,.42,.85),1.0); A_=[arrow(up,.42) for _ in range(2)]
    U=lambda t:keys(t,[(0,0),(.55,0),(.95,.05),(1.4,.30),(2.2,.72),(3.8,1.10)])
    def frame(t,f):
        k=t/T; u=U(t); sw=ss((t-.8)/.6); put(stand(0)[0],f,(0,0,-60)); pose(C,f,(0,0,u),-2.2*exp(-((t-.75)/.22)**2)+1.2*sin(t*2.2)*sw,1.5*sin(t*2.7)*sw,22+5*sw*sin(t*.8))
        for i,o in enumerate(A_): aim_arrow(o,f,((-1.9,1.9)[i],-1.0,.20+.6*u+.05*sin(t*5)),(0,0,1),3.0*ss((t-1.0)/.25))
        camera(f,(4.6-.9*k,-6.6+.5*k,.55+.1*k),(0,0,1.15+.30*k),36,-3+4*k,1.1,7)
    def per(t,f):
        bpy.context.view_layer.update(); mw=C.e.matrix_world; hp=mw@V((0,0,2.70)); hp2=mw@V((0,0,3.0))
        for c,p in zip(hk,TOPS): b=mw@V((p[0]*1.06,p[1],1.05)); c.set([tuple(hp),tuple(b),tuple(mw@V(p))])
        hk[4].set([tuple(hp2),(0,0,16)])
if SHOT not in('road','road2'): setattr(window,'x',1)
for f in range(-1,F+2): frame(f/FPS,f)
after(); render(F,per)
