"""Tropical beach with the sea pulled out: wet sand, stranded boats, palms, hotels, a coast road, a green hill, and a churning wave front. The sea is toward +Y, the land toward -Y, z=0 at the old waterline. Used by tsunami.py."""
AIRB=(.60,.77,.90)
def tropic(sun=(50,0,-34),e=4.6,f=1.0,low=(.66,.82,.92),mid=(.27,.55,.90),top=(.045,.19,.60),clouds=True):
    c=_t.nodes.new('ShaderNodeTexCoord'); q=_t.nodes.new('ShaderNodeSeparateXYZ'); _t.links.new(c.outputs['Generated'],q.inputs[0]); _t.links.new(ramp(_t,q.outputs[2],[(0,low),(.03,low),(.22,mid),(.7,top)]),BG.inputs[0]); BG.inputs[1].default_value=.95
    bpy.ops.object.light_add(type='SUN',rotation=[rad(a) for a in sun]); l=bpy.context.object; l.data.energy=e; l.data.angle=.012; l.data.color=(1,.95,.86); fill(f,(70,0,40),(.80,.90,1))
    if clouds:
        for i,(x,y,z,sz) in enumerate(((-900,2600,330,900),(250,3000,420,1200),(1400,2500,360,900),(-2100,2300,420,1100),(900,3300,700,1000),(-300,3400,760,900),(-1500,-2400,420,1100),(700,-2600,480,1200),(2400,400,430,1100),(-2500,-200,420,1100))): o=cloud(i,sz,(1,1,1),1.15,.95); o.location=(x,y,z)
    return l
_FN=None
def ftex(u,v):   # smooth fractal noise from one tiling picture, fast enough for every vertex of a wave; about -1..1
    global _FN
    if _FN is None:
        r=np.random.default_rng(3); n=512; k=np.hypot(*np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(n)*n)); a=np.fft.ifft2(np.fft.fft2(r.standard_normal((n,n)))*np.where((k>2)&(k<90),1/np.maximum(k,1)**1.45,0)).real; _FN=a/a.std()/1.6
    n=512; u=(np.asarray(u)*n)%n; v=(np.asarray(v)*n)%n; i,j=u.astype(int)%n,v.astype(int)%n; a,b=u-np.floor(u),v-np.floor(v); i1,j1=(i+1)%n,(j+1)%n; return (_FN[j,i]*(1-a)+_FN[j,i1]*a)*(1-b)+(_FN[j1,i]*(1-a)+_FN[j1,i1]*a)*b
# ---------- the ground
def hb(x,y): return float(HB_(np.array(x,float),np.array(y,float)))
def HB_(x,y):
    r=.05*np.sin(x*.7+1.3*np.sin(y*.21))*np.sin(y*.43+.6*np.sin(x*.3)); out=-.034*np.maximum(y,0)+r*np.clip((y+3)/8,0,1)*2.2-.10*np.exp(-((y-14)/5)**2); up=1.35*np.clip(-y/17,0,1)**.85; return np.where(y>0,out,up+r*np.clip((-y)/3,0,1)*np.clip((18+y)/4,0,1))
ROADY=(-26.5,-19.5)
def beach(D=1400,veg=True,road=True,hills=True,puddle=True):
    m,t,n,p=nodes('bsand'); g=n.new('ShaderNodeNewGeometry').outputs['Position']; sp=n.new('ShaderNodeSeparateXYZ'); t.links.new(g,sp.inputs[0]); Mt=_math(t); w0=Mt('MULTIPLY_ADD',sp.outputs[1],.22,.55); wn=Mt('ADD',w0,Mt('MULTIPLY',Mt('SUBTRACT',nse(t,.35,6,g,.6),.5),1.2)); wet=n.new('ShaderNodeClamp'); t.links.new(wn,wet.inputs[0])
    fine=nse(t,3.2,8,g,.7); dry=ramp(t,fine,[(.3,(.50,.39,.25)),(.7,(.74,.61,.42))]); wt=ramp(t,fine,[(.3,(.145,.112,.070)),(.7,(.27,.215,.14))]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(wet.outputs[0],mx.inputs[0]); t.links.new(dry,mx.inputs[6]); t.links.new(wt,mx.inputs[7])
    pud=ramp(t,nse(t,.16,5,g,.55),[(.50,(0,)*3),(.545,(1,)*3)]) if puddle else None
    if puddle:
        k=Mt('MULTIPLY',pud,ramp(t,Mt('MULTIPLY',sp.outputs[1],.05),[(.10,(0,)*3),(.25,(1,)*3)])); m2=n.new('ShaderNodeMix'); m2.data_type='RGBA'; t.links.new(k,m2.inputs[0]); t.links.new(mx.outputs[2],m2.inputs[6]); m2.inputs[7].default_value=(.045,.105,.115,1); t.links.new(m2.outputs[2],p.inputs['Base Color']); ro=Mt('SUBTRACT',Mt('SUBTRACT',.95,Mt('MULTIPLY',wet.outputs[0],.50)),Mt('MULTIPLY',k,.38)); t.links.new(ro,p.inputs['Roughness'])
    else: t.links.new(mx.outputs[2],p.inputs['Base Color']); t.links.new(Mt('SUBTRACT',.95,Mt('MULTIPLY',wet.outputs[0],.5)),p.inputs['Roughness'])
    wv=n.new('ShaderNodeTexWave'); wv.bands_direction='Y'; wv.inputs['Scale'].default_value=1.15; wv.inputs['Distortion'].default_value=5; wv.inputs['Detail'].default_value=3; wv.inputs['Detail Scale'].default_value=.8; t.links.new(g,wv.inputs['Vector']); hgt_=Mt('ADD',Mt('MULTIPLY',wv.outputs['Fac'],Mt('MULTIPLY',wet.outputs[0],.55)),Mt('MULTIPLY',nse(t,6,6,g,.7),.8)); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.75; b.inputs['Distance'].default_value=.06; t.links.new(hgt_,b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); haze(m,D,AIRB,.95)
    xs=np.unique(np.r_[np.linspace(-160,-24,40),np.linspace(-24,24,120),np.linspace(24,160,40)]); ys=np.unique(np.r_[np.linspace(-40,-18,14),np.linspace(-18,34,120),np.linspace(34,200,60)]); X,Y=np.meshgrid(xs,ys); o=grid('bsand',X,Y,m); o.data.vertices.foreach_set('co',np.stack([X,Y,HB_(X,Y)-.02],-1).ravel()); o.data.update()
    gr=haze(rough('lawn',(.035,.085,.016),(.10,.17,.045),1.2,.95,.7),D,AIRB,.95); c=9000; mesh('land',[(-c,-28,1.30),(c,-28,1.30),(c,-c,1.30),(-c,-c,1.30)],[(0,3,2,1)],gr); mesh('sside',[(160,-40,1.3),(c,-40,1.3),(c,200,-6.8),(160,200,-6.8),(-c,-40,1.3),(-160,-40,1.3),(-160,200,-6.8),(-c,200,-6.8)],[(0,1,2,3),(4,5,6,7)],m)
    if road:
        r=haze(rough('broad',(.060,.060,.064),(.125,.122,.118),1.4,.88,.4),D,AIRB,.95); wl=haze(flat('bwl',(.68,.68,.66),.6),D,AIRB,.95); y0,y1=ROADY; box((0,(y0+y1)/2,1.32),(1200,y1-y0,.08),r); [box((-120+5*i,(y0+y1)/2,1.365),(2.2,.12,.006),wl) for i in range(48)]; [box((0,q,1.365),(1200,.12,.006),wl) for q in(y0+.35,y1-.35)]; con=haze(rough('kerb',(.36,.35,.33),(.52,.50,.47),2,.9,.3),D,AIRB,.95); box((0,y1+.9,1.36),(1200,1.8,.16),con); box((0,y0-.7,1.36),(1200,1.4,.16),con)
    if hills: hill_()
    if veg:
        P_=palms(); R=random.Random(4)
        for i in range(34):
            x=-105+6.3*i+R.uniform(-2,2); y=R.uniform(-15.8,-11.0)
            if abs(x)<4.5: continue
            palm_at(P_[i%3],x,y,R.uniform(.85,1.2),R.uniform(0,6))
        for i in range(26): palm_at(P_[i%3],-150+12*i+R.uniform(-3,3),R.uniform(-34,-29),R.uniform(.9,1.25),R.uniform(0,6))
    return m
def hill_z(x,y): d=np.maximum(-(np.asarray(y,float))-46,0); return 1.30+38*(1-np.exp(-(d/52)**1.35))*(.80+.20*np.cos(np.asarray(x)*.018))+(1.6*np.sin(np.asarray(x)*.11)*np.sin(np.asarray(y)*.09))*np.clip(d/15,0,1)
def hill_():
    g=haze(rough('hillg',(.030,.070,.014),(.085,.140,.036),.35,1,.8),1500,AIRB,.95); X,Y=np.meshgrid(np.linspace(-420,420,130),np.linspace(-300,-44,90)); o=grid('hill',X,Y,g); o.data.vertices.foreach_set('co',np.stack([X,Y,hill_z(X,Y)-.15],-1).ravel()); o.data.update()
    lf,t,n,p=nodes('canopy'); r=n.new('ShaderNodeObjectInfo').outputs['Random']; gg=n.new('ShaderNodeTexCoord').outputs['Object']; mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[0].default_value=.5; t.links.new(ramp(t,r,[(0,(.020,.055,.012)),(.5,(.045,.105,.022)),(1,(.10,.16,.035))]),mx.inputs[6]); t.links.new(ramp(t,nse(t,3.5,6,gg,.7),[(.35,(.012,.035,.008)),(.65,(.11,.19,.045))]),mx.inputs[7]); t.links.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.85; haze(lf,1500,AIRB,.95)
    S=[]
    for k in range(4):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1); o=bpy.context.object; o.hide_render=True; me=o.data; me.materials.append(lf); nv=len(me.vertices); co=np.zeros(nv*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); d=np.array([noise.noise((c[0]*2.4+k*9,c[1]*2.4,c[2]*2.4))*.40+noise.noise((c[0]*7+k,c[1]*7,c[2]*7))*.24+noise.noise((c[0]*17,c[1]*17+k,c[2]*17))*.13 for c in co]); co*=(1+d)[:,None]; co[:,2]*=.75; me.vertices.foreach_set('co',co.ravel()); me.polygons.foreach_set('use_smooth',[False]*len(me.polygons)); S.append(me)
    R=random.Random(9)
    for i in range(620):
        x,y=R.uniform(-230,230),R.uniform(-215,-47)
        if abs(x-PATHX(y))<5.2 or (abs(x)<26 and -112<y<-88): continue
        o=bpy.data.objects.new('can',R.choice(S)); s.collection.objects.link(o); q=R.uniform(2.2,5.2); o.location=(x,y,float(hill_z(x,y))+q*.35); o.scale=(q,q,q*R.uniform(.8,1.2)); o.rotation_euler=(0,0,R.uniform(0,6))
def PATHX(y): return 6*sin(y*.055)
def trail():   # a dirt path with log steps up the hill
    d=haze(rough('trail',(.20,.125,.070),(.36,.245,.15),2.4,1,.8),1500,AIRB,.95); lg=haze(rough('log',(.10,.065,.040),(.21,.145,.09),6,.9,.6),1500,AIRB,.95); Y=np.linspace(-29,-108,150); v=[(PATHX(y)+dx,y,float(hill_z(PATHX(y)+dx*.4,y))+.10-.10*abs(dx)/1.3) for y in Y for dx in(-1.5,-.6,.6,1.5)]; mesh('trail',v,[(4*i+j,4*i+j+1,4*i+j+5,4*i+j+4) for i in range(149) for j in range(3)],d,None,True)
    for i in range(72): y=-47-.85*i; x=PATHX(y); z=float(hill_z(x,y)); cyl((x-1.15,y,z+.13),(x+1.15,y,z+.13),.085,lg,None,10)
    fr=ferns(); R=random.Random(2)
    for i in range(420): y=R.uniform(-106,-29); sg=R.choice((-1,1)); x=PATHX(y)+sg*R.uniform(1.7,4.8); o=bpy.data.objects.new('fern',R.choice(fr)); s.collection.objects.link(o); q=R.uniform(.6,1.5); o.scale=(q,)*3; o.location=(x,y,float(hill_z(x,y))); o.rotation_euler=(0,0,R.uniform(0,6))
def frond(P,q,base,a,L,droop,up,nl,wd,ln):   # one palm leaf: a bent rib with leaflets on both sides
    d=np.array((cos(a),sin(a),0)); side=np.array((-sin(a),cos(a),0)); pt=lambda u:np.array(base)+d*L*u*(1-.18*u)+np.array((0,0,L*(up*u-droop*u*u)))
    for i in range(12):
        b=len(P); u0,u1=i/12,(i+1)/12; w_=.022*(1-.8*u0); A,B_=pt(u0),pt(u1); P+=[tuple(A-side*w_),tuple(A+side*w_),tuple(B_+side*w_*.9),tuple(B_-side*w_*.9)]; q.append((b,b+1,b+2,b+3))
    for i in range(nl):
        u=.10+.90*i/nl; o=pt(u); l=ln*(sin(pi*min(1,.12+u*.88))**.7+.12)
        for sg in(-1,1):
            e=o+side*sg*l*.80+d*l*.50+np.array((0,0,-l*.42)); m_=o+side*sg*l*.42+d*l*.20+np.array((0,0,l*.02)); b=len(P); wv=d*wd; P+=[tuple(o-wv*.5),tuple(o+wv*.5),tuple(m_+wv*.9),tuple(m_-wv*.6),tuple(e)]; q+=[(b,b+1,b+2,b+3),(b+3,b+2,b+4)]
def leafmat():
    m=bpy.data.materials.get('pleaf')
    if m: return m
    m,t,n,p=nodes('pleaf'); g=n.new('ShaderNodeObjectInfo').outputs['Random']; t.links.new(ramp(t,g,[(0,(.055,.12,.018)),(1,(.14,.20,.035))]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=.45; return haze(m,1500,AIRB,.95)
_pl=[]
def palms():
    if _pl: return _pl
    tr=haze(rough('ptrunk',(.17,.125,.085),(.36,.29,.21),7,.95,.8),1500,AIRB,.95)
    for k in range(3):
        R=random.Random(k+5); H=8.2+.8*k; bx=1.0+.5*k; v=[];q=[]; n,na=46,12
        for i in range(n+1):
            u=i/n; r=.165-.065*u+.10*max(0,.08-u)/.08+.012*(i%2); c=(bx*u*u,.3*sin(u*2.5),H*u)
            for j in range(na): a=2*pi*j/na; v.append((c[0]+r*cos(a),c[1]+r*sin(a),c[2]))
        q=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(n) for j in range(na)]; nt=len(q); top=(bx,.3*sin(2.5),H)
        for i in range(17): frond(v,q,top,i*2.4+R.uniform(-.2,.2),R.uniform(3.0,3.7),R.uniform(.45,.95) if i<9 else R.uniform(.25,.5),R.uniform(.15,.4) if i<9 else R.uniform(.5,.9),34,.075,.85)
        me=bpy.data.meshes.new('palm'); me.from_pydata([tuple(map(float,a)) for a in v],[],q); me.materials.append(tr); me.materials.append(leafmat()); me.polygons.foreach_set('material_index',[0]*nt+[1]*(len(q)-nt)); _pl.append(me)
    return _pl
def palm_at(me,x,y,k=1,rz=0,z=None): o=bpy.data.objects.new('palm',me); s.collection.objects.link(o); o.location=(x,y,(hb(x,y) if y>-18 else 1.30) if z is None else z); o.scale=(k,)*3; o.rotation_euler=(0,0,rz); return o
_fr=[]
def ferns():
    if not _fr:
        for k in range(3):
            R=random.Random(k); v=[];q=[]; [frond(v,q,(0,0,0),i*2.4,R.uniform(.55,.9),R.uniform(.5,.9),R.uniform(.7,1.2),14,.045,.20) for i in range(11)]; me=bpy.data.meshes.new('fern'); me.from_pydata([tuple(map(float,a)) for a in v],[],q); me.materials.append(leafmat()); _fr.append(me)
    return _fr
# ---------- things on the beach
def boat(x,y,rz=0,roll=14,col=(.06,.24,.30),L=6.2):   # an open wooden boat, left lying on its side
    e=empty('boat'); e.location=(x,y,hb(x,y)+.18); e.rotation_euler=(rad(roll),rad(2),rad(rz)); c=rough('bt%.2f'%col[0],tuple(a*.65 for a in col),tuple(min(1,a*1.3) for a in col),3,.6,.3); wd=rough('bwood',(.20,.12,.06),(.36,.24,.13),5,.7,.4); tr=flat('btrim',(.70,.62,.44),.5); n,na=30,15; v=[]
    prof=lambda u:(.86*max(0,1-abs(2*u-1.05)**2.6)**.6+.03, .02+.62*max(0,(u-.5)*2)**3+.18*max(0,(.5-u)*2)**2)
    for i in range(n+1):
        u=i/n; w_,k=prof(u); h=.72+.55*max(0,(u-.45)/.55)**2+.14*max(0,(.5-u)*2)**2
        for j in range(na): a=pi*(j/(na-1)); v.append((L*(u-.5),-w_*cos(a)*(abs(cos(a))**-.35 if abs(cos(a))>.05 else 1),k+(h-k)*(1-sin(a)**.8)))
    hull=mesh('bhull',v,[(i*na+j,i*na+j+1,(i+1)*na+j+1,(i+1)*na+j) for i in range(n) for j in range(na-1)],c,e,True,.05)
    for j in(0,na-1): tube([v[i*na+j] for i in range(n+1)],.035,tr,e,50)
    for u in(.25,.45,.65): w_,k=prof(u); box((L*(u-.5),0,.52),(.26,2*w_*.97,.04),wd,e)
    return e
def umbrella(x,y,z=None):
    z=hb(x,y) if z is None else z; wd=bpy.data.materials.get('uwood') or rough('uwood',(.24,.16,.09),(.40,.28,.17),6,.8,.4); th=bpy.data.materials.get('thatch') or haze(rough('thatch',(.24,.17,.08),(.55,.42,.22),16,1,1),1500,AIRB,.95); cyl((x,y,z),(x,y,z+2.35),.05,wd,None,14); R=random.Random(int(x*7+y)); v=[(x,y,z+2.75)];n=44
    for k,(r,h) in enumerate(((.55,2.52),(1.15,2.24),(1.55,1.98))): v+=[(x+r*(1+.05*R.uniform(-1,1))*cos(2*pi*i/n),y+r*sin(2*pi*i/n),z+h-(.10*R.random() if k==2 else 0)) for i in range(n)]
    mesh('um',v,[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+k*n+i,1+(k+1)*n+i,1+(k+1)*n+(i+1)%n,1+k*n+(i+1)%n) for k in range(2) for i in range(n)],th)
def lounger(x,y,rz=0,col=(.70,.10,.06)):
    e=empty('lg'); e.location=(x,y,hb(x,y)); e.rotation_euler=(0,0,rad(rz)); wd=bpy.data.materials.get('uwood') or rough('uwood',(.24,.16,.09),(.40,.28,.17),6,.8,.4); tw=flat('tw%.2f'%col[1],col,.95); box((0,.25,.32),(.66,1.35,.06),wd,e); q=box((0,-.62,.50),(.66,.66,.06),wd,e); q.rotation_euler=(rad(-38),0,0); box((0,.25,.36),(.58,1.3,.025),tw,e,.01); q=box((0,-.62,.54),(.58,.64,.025),tw,e,.01); q.rotation_euler=(rad(-38),0,0); [cyl((sx*.28,y_,0),(sx*.28,y_,.32),.025,wd,e,8) for sx in(-1,1) for y_ in(-.3,.8)]
def fishmat():
    m,t,n,p=nodes('fish'); q=n.new('ShaderNodeSeparateXYZ'); t.links.new(n.new('ShaderNodeTexCoord').outputs['Object'],q.inputs[0]); t.links.new(ramp(t,_math(t)('MULTIPLY_ADD',q.outputs[2],7,.5),[(.12,(.62,.60,.54)),(.42,(.50,.46,.30)),(.55,(.60,.36,.05)),(.64,(.05,.16,.20)),(.9,(.02,.06,.09))]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=.25; p.inputs['Metallic'].default_value=.25; return m
def fish(x,y,F,seed=1,k=1):   # left behind, flipping
    m=bpy.data.materials.get('fish') or fishmat(); dk=bpy.data.materials.get('fishd') or flat('fishd',(.10,.17,.22),.3,.3); e=empty('fish'); e.scale=(k,)*3; b=lathe([(-.17,0,.004,.004),(-.15,0,.018,.030),(-.08,0,.032,.062),(.02,0,.034,.066),(.12,0,.018,.034),(.17,0,.006,.014)],m,'fish',18); b.parent=e; mesh('ft',[(0,.165,0),(0,.25,.075),(0,.225,0),(0,.25,-.075)],[(0,1,2),(0,2,3)],dk,e,False,.004); mesh('fd',[(0,-.05,.055),(0,.06,.055),(0,.05,.10)],[(0,1,2)],dk,e,False,.004); bpy.ops.mesh.primitive_uv_sphere_add(radius=.010,location=(.022,-.125,.012),segments=12,ring_count=8); o=bpy.context.object; o.data.materials.append(dk); o.parent=e; R=random.Random(seed); ph=R.uniform(0,3); rz=R.uniform(0,6); w_=R.uniform(2.6,3.8)
    for f in range(-1,F+2): t=f/FPS*w_+ph; u=t%1; j=int(t); h=4*u*(1-u)*.17*(1 if (j+seed)%3 else .25)*k; e.location=(x+.05*sin(t),y,hb(x,y)+.035*k+h); e.rotation_euler=(rad(70*h/k*sin(t*6.28+j)),rad(66+22*sin(t*12.6)*(h>.02)),rz+.5*j+.5*u); key(e,f,'location','rotation_euler')
    return e
def rocks(pts,seed=1,col=((.055,.052,.045),(.16,.145,.12))):
    m=bpy.data.materials.get('brock') or rough('brock',col[0],col[1],3,.75,1); S=[]
    for k in range(3):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=bpy.context.object; o.hide_render=True; o.data.materials.append(m); [setattr(q,'co',q.co*(1+.5*noise.noise(q.co*1.6+V((k*5,0,seed)))+.2*noise.noise(q.co*5))) for q in o.data.vertices]; bpy.ops.object.shade_smooth(); S.append(o.data)
    R=random.Random(seed)
    for x,y,r in pts: o=bpy.data.objects.new('rk',R.choice(S)); s.collection.objects.link(o); o.location=(x,y,hb(x,y)+r*.10); o.scale=(r,r*R.uniform(.7,1),r*R.uniform(.45,.7)); o.rotation_euler=(R.uniform(-.2,.2),R.uniform(-.2,.2),R.uniform(0,6))
def hotel(x,y,w_=26,fl=5,col=(.66,.60,.50),z=1.3,dep=12,name='h',stair=False):
    c0=haze(rough(name+'w',tuple(a*.9 for a in col),col,.8,.85,.15),1500,AIRB,.95); gl=haze(flat(name+'g',(.03,.06,.075),.10,coat=1),1500,AIRB,.95); sl=haze(rough(name+'s',(.50,.49,.46),(.64,.62,.58),1.2,.9,.2),1500,AIRB,.95); rl=haze(flat(name+'r',(.72,.73,.72),.4,.3),1500,AIRB,.95); H=3.2; box((x,y,z+fl*H/2),(w_,dep,fl*H),c0); nb=int(w_/4.3); bw=w_/nb; fy=y+dep/2
    for k in range(fl+1): box((x,fy+.8,z+k*H+(0 if k else .06)),(w_+.3,1.7,.22),sl)
    for i in range(nb+1): box((x-w_/2+i*bw,fy+.75,z+fl*H/2),(.24,1.6,fl*H),c0)
    for k in range(fl):
        for i in range(nb):
            cx=x-w_/2+(i+.5)*bw; box((cx,fy+.03,z+k*H+1.35),(bw*.72,.08,2.3),gl); box((cx,fy+.09,z+k*H+1.35),(.07,.06,2.3),rl)
            if k: box((cx,fy+1.58,z+k*H+1.08),(bw-.24,.05,.06),rl); [box((cx-bw/2+.3+(bw-.6)*q/9,fy+1.58,z+k*H+.6),(.03,.03,.95),rl) for q in range(10)]
    box((x,y,z+fl*H+.5),(w_+.2,dep+.2,.9),c0); return H
_CI={}
def carinst(col,x,y,rz=0,z=1.36):   # many cars, one mesh each colour
    if col not in _CI:
        before=set(bpy.data.objects); C=car(col,False); c=bpy.data.collections.new('car%d'%len(_CI))
        for o in set(bpy.data.objects)-before: [q.objects.unlink(o) for q in list(o.users_collection)]; c.objects.link(o)
        _CI[col]=c
    o=bpy.data.objects.new('ci',None); s.collection.objects.link(o); o.instance_type='COLLECTION'; o.instance_collection=_CI[col]; o.location=(x,y,z); o.rotation_euler=(0,0,rad(rz)); return o
CARS=((.55,.05,.035),(.62,.63,.64),(.05,.13,.30),(.045,.05,.055),(.60,.42,.05),(.10,.28,.22))
# ---------- water
def watermat(name='tsu',c0=(.020,.060,.060),c1=(.075,.150,.135),em=.05):
    m,t,n,p=nodes(name); a=n.new('ShaderNodeAttribute'); a.attribute_name='q'; fo=n.new('ShaderNodeAttribute'); fo.attribute_name='foam'; Mt=_math(t); v=a.outputs['Vector']; f1=nse(t,.55,9,v,.70); f2=nse(t,2.6,7,v,.72); k=Mt('ADD',fo.outputs['Fac'],Mt('MULTIPLY',Mt('SUBTRACT',f2,.5),1.5)); k=Mt('ADD',k,Mt('MULTIPLY',Mt('SUBTRACT',f1,.5),.9)); col=ramp(t,f1,[(.3,c0),(.7,c1)]); wh=ramp(t,k,[(.42,(0,)*3),(.66,(1,)*3)]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(wh,mx.inputs[0]); t.links.new(col,mx.inputs[6]); fc=ramp(t,f2,[(.3,(.50,.58,.56)),(.62,(.90,.93,.92))]); t.links.new(fc,mx.inputs[7]); t.links.new(mx.outputs[2],p.inputs['Base Color']); t.links.new(Mt('MULTIPLY_ADD',wh,.75,.10),p.inputs['Roughness']); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.9; b.inputs['Distance'].default_value=.22; t.links.new(Mt('ADD',f2,Mt('MULTIPLY',f1,1.2)),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); t.links.new(mx.outputs[2],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=em; return m
class Wave: pass
def tsunami(F,yf,H=9,W=150,seed=0,churn=1.0,mist=26,D=1600,drops=0,floor=None,mk=1.0,X0=0):   # yf(t): where its foot is. A steep, tumbling front with the raised sea behind it
    w_=Wave(); m=haze(watermat('tsu%d'%seed),D,AIRB,.95); nx,nf,nb=260,86,90; xs=np.linspace(-1,1,nx); xs=X0+np.sign(xs)*np.abs(xs)**1.35*W; q=np.r_[np.linspace(0,1,nf),1+np.linspace(0,1,nb+1)[1:]]; X,Q_=np.meshgrid(xs,q); o=grid('tsu',X,Q_*10,m); at=o.data.attributes.new('foam','FLOAT','POINT'); av=o.data.attributes.new('q','FLOAT_VECTOR','POINT'); gf=floor or (lambda x,y:HB_(x,y)); w_.o=o
    face=np.clip(Q_,0,1); back=np.clip(Q_-1,0,1)
    def mv(t,f=0):
        y0=yf(t); bow=.6*np.sin(X*.05+seed)+1.5*ftex(X/140+seed*.3,t*.02+.1); Hx=H*(1+.22*ftex(X/120+.3*seed,t*.05)); base=gf(X,np.full_like(X,y0))-.35
        n1=ftex(X/150+seed*.17,face*H/150-t*.03+back*.6); n2=ftex(X/46+.4,face*H/60-t*.09+back*2+.3); n3=ftex(X/19,face*H/24-t*.20+.7); crest=np.exp(-((face-.95)/.16)**2)*np.exp(-back*9); foot=np.exp(-(face/.20)**2); lump=(n1*.10*H+n2*.050*H*(.35+.5*crest+foot)+n3*.022*H*(.15+.5*crest+1.2*foot))*churn
        y=y0+bow+H*(.62*np.sin(pi*.5*np.clip(face/.62,0,1))-.50*np.clip((face-.50)/.50,0,1)**1.7)-H*.10*crest*(1+.6*n2)-lump*(1-back)+back**2.4*900+back*6; z=base+(Hx)*(face**.82)+lump*.55*np.clip(face*3,0,1)*(1-back*.75)+.35*ftex(X/40,back*22+t*.05)*np.clip(back*6,0,1); z=np.where(back>0,np.maximum(z,base+Hx*.62),z); toe=np.clip(1-face*14,0,1)*(back==0); y-=toe*1.6*(1+.8*n2); fo=.20+.22*n1+.16*n2+1.05*crest*(1+.35*n2)+1.0*foot*(1+.3*n2)+back*(.12+.5*ftex(X/30,back*16-t*.03))*np.exp(-back*2.2)+toe*.5-.0
        o.data.vertices.foreach_set('co',np.stack([X,y,z],-1).ravel()); at.data.foreach_set('value',np.clip(fo,-.2,1.4).ravel().astype('f')); av.data.foreach_set('vector',np.stack([X*.8,back*160+face*H*.40-t*1.6,np.full_like(X,t*.35)],-1).ravel().astype('f')); o.data.update()
    w_.mv=mv; R=random.Random(seed+1)
    for i in range(mist):
        top=i%3!=0; c=cloud(i,1,(.93,.97,1.0),1.0,.50 if top else .42); x=X0+R.uniform(-1,1)*min(W,42+H*3); u0=R.random(); sz=H*R.uniform(.55,1.25)*mk; lf=R.uniform(.9,1.6)
        for f in range(-1,F+2): t=f/FPS; u=(u0+t/lf)%1; g=float(gf(np.array(x),np.array(yf(t)))); c.location=(x+1.2*sin(u*5+i),yf(t)+(H*.45 if top else -.6)-H*.45*u,g+(H*(.92+.32*u) if top else .3+H*.14*u)); k=sz*(.45+.8*u)*min(1,u*6)*min(1,(1-u)*3); c.scale=(k+1e-3,k*.85+1e-3,1); key(c,f,'location','scale')
        for cu in curves(c):
            K=cu.keyframe_points
            for a_,b_ in zip(K,list(K)[1:]): a_.interpolation='LINEAR'
    if drops: dr=flat('drop',(.80,.90,.92),.1,em=.30); bits([(R.uniform(-.8,F/FPS),(X0+R.uniform(-1,1)*(10+H),yf(max(0,1e-3))+0,H*.8+hb(0,0)),1,3.2,(0,-7,3.2),.8) for _ in range(drops)],F,[dr],seed+2,(.012,.06),stretch=1.0)
    return w_
def sea(y0=0,z=0,foam=.0,c0=(.012,.14,.17),c1=(.030,.30,.31),far=6000,edge=1.0,D=2600,name='sea',W=420):   # calm water from y0 outward
    m=haze(watermat(name,c0,c1,.06),D,AIRB,.95); xs=np.linspace(-W,W,150); ys=y0+np.linspace(0,1,170)**2.6*far; X,Y=np.meshgrid(xs,ys); o=grid('sea',X,Y,m); at=o.data.attributes.new('foam','FLOAT','POINT'); av=o.data.attributes.new('q','FLOAT_VECTOR','POINT')
    def mv(t,z_=None,y_=0,fm=None):
        zz=z if z_ is None else z_; d=Y-y0; w_=.10*np.sin(Y*.55+t*1.6+np.sin(X*.08)*1.5)*np.exp(-d/60)+.05*ftex(X/60,Y/60+t*.03); wob=(1.1*np.sin(X*.16+t*.5)+.8*ftex(X/70,.3+t*.02))*np.exp(-d/6); fo=(foam if fm is None else fm)+edge*np.exp(-np.abs(d)/.9)*.75+.45*np.exp(-((np.sin(Y*.55+t*1.6+np.sin(X*.08)*1.5)-1)/.35)**2)*np.exp(-d/26)*edge-.25; o.data.vertices.foreach_set('co',np.stack([X,Y+y_+wob,zz+w_*np.clip(d/2,0,1)],-1).ravel()); at.data.foreach_set('value',fo.ravel().astype('f')); av.data.foreach_set('vector',np.stack([X,Y-t*.6,np.full_like(X,t*.35)],-1).ravel().astype('f')); o.data.update()
    return mv
def flood(z0,name='fl',W=170,y0=-70,y1=60,foam=.25,cy=0):   # brown water over the land, floating things follow it
    m=haze(watermat(name,(.055,.060,.040),(.14,.135,.090),.03),1800,AIRB,.95); X,Y=np.meshgrid(np.linspace(-W,W,220),np.linspace(y0,y1,200)); o=grid('flood',X,Y,m); at=o.data.attributes.new('foam','FLOAT','POINT'); av=o.data.attributes.new('q','FLOAT_VECTOR','POINT')
    def mv(t,z=None,v=-5):
        zz=z0 if z is None else z; o.data.vertices.foreach_set('co',np.stack([X,Y,zz+.16*ftex(X/34,Y/34-t*v/60)+.07*ftex(X/9,Y/9-t*v/20)],-1).ravel()); at.data.foreach_set('value',(foam+.45*ftex(X/40,Y/40-t*v/40)).ravel().astype('f')); av.data.foreach_set('vector',np.stack([X,Y-t*v,np.full_like(X,t*.4)],-1).ravel().astype('f')); o.data.update()
    return mv
# ---------- people on this ground
def zb(x,y): return hb(x,y) if y>-18 else 1.40 if y>-28 else float(hill_z(x,y))+.12
def bstd(t,*a,z=None,**kw): P,m=stand(t,*a,**kw); return P,M.Translation((0,0,(zb(kw.get('x',0),kw.get('y',0)) if z is None else z)+.015))@m
def dash(t,x,y,h=0,v=1.75,lean=14,k=1,ph0=0,z=None): return run(t,x,y,(zb(x,y) if z is None else z)+.02,h,v,lean,k,ph0)
def folk(name,top,legs):
    g=guest(name); who(g); c=[o for o in g.children if o.name.split('.')[0]=='clothes'][0]; recolor(c,top,legs) if top else None; who(hero); return g
