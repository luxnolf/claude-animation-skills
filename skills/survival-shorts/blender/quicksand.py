"""Shots E..V of the quicksand short (A..D, the opening, are in the test file).
python quicksand.py <shot> <frame | f1,f2 | all> <outdir> [width] [samples] [threads]"""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'stage.py')).read())
FRAMES=dict(E=44,F=108,G=72,H=38,I=99,J=79,K=83,L=66,M=65,N=60,O=40,P=65,Q=81,R=110,S=101,U=48,V=91)
F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; sin,cos,pi,exp=math.sin,math.cos,math.pi,math.exp
hero=rig; LASTS={hero.name:LAST}; LEGS={}; HERO=[hero]+list(hero.children)
for n in('clothes','skin'):     # mud line that travels with the clothes needs the rest height of every point
    o=bpy.data.objects.get('clothes' if n=='clothes' else 'body'); me=o.data; z=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',z); a=me.attributes.new('rz','FLOAT','POINT'); a.data.foreach_set('value',z[2::3].astype('f'))
def tuck(ob):   # pull the skin in a little under the shirt so it never pokes through
    me=ob.data; n=len(me.vertices); nr=np.zeros(n*3); me.vertices.foreach_get('normal',nr); c=np.zeros(n*3); me.vertices.foreach_get('co',c); C=c.reshape(-1,3); w=((np.abs(C[:,0])<.30)&(C[:,2]>.8)&(C[:,2]<1.44)).astype(float); off=(nr.reshape(-1,3)*(-.014*w)[:,None]).ravel(); me.vertices.foreach_set('co',c+off)
    for kb in me.shape_keys.key_blocks: q=np.zeros(n*3); kb.data.foreach_get('co',q); kb.data.foreach_set('co',q+off)
tuck(bpy.data.objects['body'])
def mudlevel(clothes,skin=-9,k=1):
    for n,l in(('clothes',clothes),('skin',skin)): t=bpy.data.materials[n].node_tree.nodes; t['LEVEL'].outputs[0].default_value=l; t['MUDK'].inputs[1].default_value=k
def use(r):
    global rig,LAST,bones; rig=r; bones=r.data.bones; LAST=LASTS.setdefault(r.name,{})
def hide(obs,h=True):
    for o in obs: o.hide_render=h
# ---------- whole-body pose: pelvis and torso turns, hand and foot targets, all in rig space
def body(pel,tor,look,la,ra,ll,rl,flat=0,curl=.5,kn=None,el=None,toes=None,sh=0):
    P=Pose(); P.turn('pelvis',*pel)
    for n,k in(('spine_01',.3),('spine_02',.4),('spine_03',.3)): P.turn(n,*[x*k for x in tor])
    P.turn('neck_01',*[x*.4 for x in look]); P.turn('head',*[x*.6 for x in look])
    for sd,k,h,ft in(('l',1,la,ll),('r',-1,ra,rl)):
        P.turn('clavicle_'+sd,0,-k*(6+sh),0); e=el[0 if k>0 else 1] if el else (k*.9,.5,h[2]-.5)
        P.limb('upperarm_'+sd,'lowerarm_'+sd,'hand_'+sd,h,e); fa=P.m['lowerarm_'+sd].to_quaternion()@V((0,1,0)); P.aim('hand_'+sd,fa.lerp(V((k*.5,-.8,.05)),.85*flat))
        for fn in SPL:
            for i in '123':
                b=fn+'_0'+i+'_'+sd
                if b in REST: P.set(b,P.par(b)@M.Rotation(math.radians((10 if fn=='thumb' else 55)*curl),4,'X'))
        kp=kn[0 if k>0 else 1] if kn else (k*.2,-2.5,.5); P.limb('thigh_'+sd,'calf_'+sd,'foot_'+sd,ft,kp)
        if toes: P.aim('foot_'+sd,toes[0 if k>0 else 1])
    return P
def put(P,f,m):
    m=m if isinstance(m,M) else M.Translation(m); q=m.to_quaternion(); l=m.to_translation(); bake(P,f,l,0); rig.rotation_mode='QUATERNION'; rig.rotation_quaternion=q; rig.keyframe_insert('rotation_quaternion',frame=f)
    if rig==hero: LEGS[f]={sd:[np.array(m@P.get(n+'_'+sd).to_translation()) for n in('thigh','calf','foot','ball')] for sd in 'lr'}
def dangle(sk,t,a=.03,w=0,y=-.03): return [((k*(.15+w)+a*sin(t*2.3+k),y+a*1.4*cos(t*2.0+k*1.3),.10+a*sin(t*1.7+k*2))) for k in(1,-1)]
def expr(f,**k): face(0,{n.replace('_','-'):v for n,v in k.items()},f)
def look_(f,bl=0,**k): expr(f,**{**dict(eye_left_closure=bl,eye_right_closure=bl),**k})
def scared(f,k,op,bl=0): d=fear(k,op); d['eye-left-opened-up']*=1-bl; d['eye-right-opened-up']*=1-bl; d['eye-left-closure']=d['eye-right-closure']=bl; face(0,d,f)
def pain(f,k,op): face(0,{'eye-left-closure':.75*k,'eye-right-closure':.75*k,'eyebrows-left-down':k,'eyebrows-right-down':k,'mouth-retraction':.7*k,'mouth-open':op*.6,'mouth-depression-retraction':.6*k,'nose-compression':.9*k,'neck-platysma':k,'eye-left-opened-up':0,'eye-right-opened-up':0},f)
def smile(f,k,op=0,bl=0): face(0,{'mouth-corner-puller':k,'mouth-elevation':.2*k,'mouth-open':op*.5,'eye-left-closure':bl,'eye-right-closure':bl,'eye-left-slit':.35*k,'eye-right-slit':.35*k,'eyebrows-left-up':.4*k,'eyebrows-right-up':.4*k},f)
blink=lambda t,*ts:max([exp(-((t-x)/.045)**2) for x in ts]+[0])
# ---------- the tide: a foaming front that comes in from the sea
def foam_mat():
    m,t,n,p=nodes('tide'); a=n.new('ShaderNodeAttribute'); a.attribute_name='foam'; g=n.new('ShaderNodeNewGeometry').outputs['Position']; k=n.new('ShaderNodeMath'); k.operation='MULTIPLY_ADD'; t.links.new(nse(t,13,9,g,.76),k.inputs[0]); k.inputs[1].default_value=2.1; sb=n.new('ShaderNodeMath'); sb.operation='SUBTRACT'; t.links.new(a.outputs['Fac'],sb.inputs[0]); sb.inputs[1].default_value=1.0; t.links.new(sb.outputs[0],k.inputs[2])
    t.links.new(ramp(t,k.outputs[0],[(.30,(.07,.11,.11)),(.45,(.27,.31,.29)),(.62,(.60,.62,.60))]),p.inputs['Base Color']); t.links.new(ramp(t,k.outputs[0],[(.3,(.07,)*3),(.6,(.6,)*3)]),p.inputs['Roughness']); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.6; b.inputs['Distance'].default_value=.06; t.links.new(nse(t,6,6,g,.65),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); return m
tide=None
def make_tide(nx=150,ny=170,w=16):
    global tide,TX,TV; TX,TV=np.meshgrid(np.linspace(-1,1,nx),np.linspace(0,1,ny)); TX=np.sign(TX)*np.abs(TX)**1.4*w; TV=TV**2.6*60; tide=grid('tide',TX,TV,foam_mat()); tide.data.attributes.new('foam','FLOAT','POINT')
def fbm(X,Y,t,seed,n=5):
    z=0; r=np.random.default_rng(seed)
    for i in range(n): a=r.uniform(-1,1)+pi/2; q=r.uniform(.7,1.4)*1.55**i; z=z+np.sin((X*cos(a)*.8+Y*sin(a))*q+t*r.uniform(1.4,2.6)*q**.5+r.uniform(0,6))/1.35**i
    return z/2
def move_tide(t,Y,H):
    fy=Y+.45*np.sin(TX*.55+t*.9)+.22*np.sin(TX*1.7-t*1.6)+.09*np.sin(TX*4.7+t*3.1)+.05*np.sin(TX*9.1-t*4); d=TV; y=fy+d; lip=1-np.exp(-d/.10)
    z=H*lip*(.62+.55*np.exp(-((d-.35)/.35)**2))+H*lip*.34*fbm(TX,y-t*1.2,t*1.8,3)*np.clip(d/.5,.25,1)+H*lip*.16*fbm(TX*3.6,y*3.6-t*3,t*3,11)-.012*(d<=0); co=np.stack([TX,y,z],-1).ravel(); tide.data.vertices.foreach_set('co',co)
    fo=np.exp(-d/.5)*.56+.42*np.exp(-d/5)*np.clip(fbm(TX*1.3,y*1.9-t*2,t,8)+.35,0,1.4); fo=np.minimum(fo,.50+.10*fbm(TX*2.6,y*2.6,t*2,21)); tide.data.attributes['foam'].data.foreach_set('value',fo.ravel().astype('f')); tide.data.update()
# ---------- the cutaway: a clean slice through the sand, his legs showing in it
def make_cut():
    global wall,WX,WZ,WL,grains,GH,GS_,GV,tipz
    hide([pool,bpy.data.objects['flat']]); mudlevel(-9,-9,0)
    a=np.r_[-40,-12,-5,np.linspace(-2.4,2.4,130),5,12,40]; b=np.r_[np.linspace(.04,4,60),7,14,30,60]; X,Y=np.meshgrid(a,b); top=grid('top',X,Y,MUD); z=.018*np.array([[noise.fractal((x*2.2,y*2.2,1.),1,2,4) for x in a] for y in b])+.03*np.exp(-((np.hypot(X/.34,Y/.24)-1)/.3)**2); co=np.stack([X,Y,z],-1); top.data.vertices.foreach_set('co',co.ravel()); tipz=np.interp(np.linspace(-2.4,2.4,190),a,z[0])
    m,t,n,p=nodes('section'); g=n.new('ShaderNodeNewGeometry').outputs['Position']; sp=n.new('ShaderNodeSeparateXYZ'); t.links.new(g,sp.inputs[0]); cb=n.new('ShaderNodeCombineXYZ')
    for i,(o_,kx,ad) in enumerate(((0,1/4.8,.5),(2,1/2.4,1.0))): q=n.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; t.links.new(sp.outputs[o_],q.inputs[0]); q.inputs[1].default_value=kx; q.inputs[2].default_value=ad; t.links.new(q.outputs[0],cb.inputs[i])
    def im(f,d): x=n.new('ShaderNodeTexImage'); x.image=bpy.data.images.load(B+f); x.image.colorspace_settings.name='Non-Color' if d else 'sRGB'; t.links.new(cb.outputs[0],x.inputs[0]); return x.outputs[0]
    at=n.new('ShaderNodeAttribute'); at.attribute_name='wk'; sc=n.new('ShaderNodeSeparateColor'); t.links.new(at.outputs['Color'],sc.inputs[0])
    def mix(f,a_,b_): q=n.new('ShaderNodeMix'); q.data_type='RGBA'; t.links.new(f,q.inputs[0]); t.links.new(a_,q.inputs[6]) ; q.inputs[7].default_value=(*b_,1); return q
    k1=mix(sc.outputs[1],im('sec_c.png',0),(.10,.062,.035)); k1.inputs[0].default_value=0; k2=mix(sc.outputs[0],k1.outputs[2],(.03,.24,.38)); t.links.new(k2.outputs[2],p.inputs['Base Color'])
    rr=n.new('ShaderNodeMix'); t.links.new(sc.outputs[0],rr.inputs[0]); rr.inputs[2].default_value=.78; rr.inputs[3].default_value=.08; t.links.new(rr.outputs[0],p.inputs['Roughness']); p.inputs['Emission Color'].default_value=(.03,.36,.60,1); es=n.new('ShaderNodeMath'); es.operation='MULTIPLY'; t.links.new(sc.outputs[0],es.inputs[0]); es.inputs[1].default_value=.16; t.links.new(es.outputs[0],p.inputs['Emission Strength']); nm=n.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=1.2; t.links.new(im('sec_n.png',1),nm.inputs[1]); t.links.new(nm.outputs[0],p.inputs['Normal'])
    WX,WZ=np.meshgrid(np.linspace(-2.4,2.4,190),-np.linspace(0,1,150)**1.15*2.4); wall=grid('wall',WX,WZ,m); wall.data.uv_layers.new(); wall.data.attributes.new('wk','FLOAT_COLOR','POINT'); WL=np.array([[noise.fractal((x*7,z*7,2.),1,2,3) for x in WX[0]] for z in WZ[:,0]])
    for q in(1,-1):
        me=bpy.data.meshes.new('side'); me.from_pydata([(q*2.4,.04,0),(q*40,.04,0),(q*40,.04,-12),(q*2.4,.04,-12)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); ob=bpy.data.objects.new('side',me); s.collection.objects.link(ob); me.materials.append(m)
    # loose grains, one mesh moved by hand
    r=np.random.default_rng(2); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); b0=bpy.context.object; iv=np.array([v_.co[:] for v_ in b0.data.vertices]); ifc=[list(q.vertices) for q in b0.data.polygons]; bpy.data.objects.remove(b0)
    n_=900; GH=np.stack([r.normal(0,.34,n_),r.uniform(-.035,.03,n_),-r.uniform(.04,1.25,n_)],1); GS_=.0045+.011*r.random(n_)**2.5; GV=iv[None]*GS_[:,None,None]*r.uniform(.75,1.25,(n_,len(iv),1)); L_=len(iv)
    me=bpy.data.meshes.new('grains'); me.from_pydata((GV+GH[:,None]).reshape(-1,3).tolist(),[],[[i*L_+q for q in fa] for i in range(n_) for fa in ifc]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); grains=bpy.data.objects.new('grains',me); s.collection.objects.link(grains)
    m2,t,n,p=nodes('grain'); at=n.new('ShaderNodeAttribute'); at.attribute_name='c'; t.links.new(at.outputs['Color'],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.55; me.materials.append(m2); a=me.attributes.new('c','FLOAT_COLOR','POINT'); pal=np.array([(.42,.27,.14),(.30,.19,.10),(.50,.36,.21),(.18,.14,.11),(.24,.12,.06)]); c=pal[r.integers(0,5,n_)]*r.uniform(.8,1.2,(n_,1)); a.data.foreach_set('color',np.repeat(np.c_[c,np.ones(n_)],L_,0).ravel().astype('f'))
def seg(px,pz,a,b): ax,az,bx,bz=a[0],a[2],b[0],b[2]; dx,dz=bx-ax,bz-az; u=np.clip(((px-ax)*dx+(pz-az)*dz)/(dx*dx+dz*dz+1e-9),0,1); return np.hypot(px-ax-u*dx,pz-az-u*dz)
def legd(px,pz,L,sd=None):   # distance to the skin of a leg
    out=9
    for q in(sd or 'lr'): h,k,a,b=L[q]; out=np.minimum(out,np.minimum(np.minimum(seg(px,pz,h,k)-.092,seg(px,pz,k,a)-.066),seg(px,pz,a,b)-.06))
    return out
def cut(f,water=None,pack=0,gap=.045,flow=0,drift=None):
    """water: (leg, depth reached); pack: 0..1 how hard the sand squeezes; drift: function moving the grains"""
    L=LEGS[f]; d=legd(WX,WZ,L); w=np.zeros_like(WX)
    if water:
        sd,dep=water; dl=legd(WX,WZ,L,sd); wd=gap*(1+.5*WL); edge=np.clip((WZ+dep+.05*WL)/.05,0,1); w=np.clip((wd-dl)/.012,0,1)*edge
        w=np.maximum(w,np.clip((.10-np.abs(WX-L[sd[0]][0][0])+.03*WL+WZ*1.2)/.02,0,1)*np.clip(1+WZ/.09,0,1)*edge)
    k=np.exp(-np.maximum(d,0)/.07)*(.35+.65*pack)*(1-w); y=.04-.030*pack*np.exp(-np.maximum(d-.02,0)/.06)*(1+.8*WL)+.05*w-.006*WL
    co=np.stack([WX,y,WZ],-1); co[0,:,2]=tipz; wall.data.vertices.foreach_set('co',co.ravel()); wall.data.attributes['wk'].data.foreach_set('color',np.stack([w,np.clip(k,0,1)*.8,0*w,1+0*w],-1).ravel().astype('f')); wall.data.update()
    g=GH.copy(); g=drift(g,L) if drift else g; dd=legd(g[:,0],g[:,2],L); out=np.clip(.012-dd,0,None); cx=(L['l'][0][0]+L['r'][0][0])/2; side=np.where(g[:,0]>0,1,-1); inn=(np.abs(g[:,0])<.1); g[:,0]+=side*out*np.where(inn,-.3,1); g[:,1]-=.02*np.exp(-np.maximum(dd,0)/.05); g[:,2]=np.minimum(g[:,2],-.012); grains.data.vertices.foreach_set('co',(GV+g[:,None]).ravel()); grains.data.update()
def glow(name,col,e=3):
    m,t,n,p=nodes(name); p.inputs['Base Color'].default_value=(*col,1); p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=e; p.inputs['Roughness'].default_value=.4; return m
def arrow(mat,l=.26):
    bpy.ops.mesh.primitive_cylinder_add(radius=.018,depth=l*.6,location=(0,0,l*.3),vertices=20); a=bpy.context.object; bpy.ops.mesh.primitive_cone_add(radius1=.05,depth=l*.4,location=(0,0,l*.8),vertices=28); b=bpy.context.object; a.select_set(True); b.select_set(True); bpy.context.view_layer.objects.active=b; bpy.ops.object.join(); b.data.materials.clear(); b.data.materials.append(mat); bpy.ops.object.shade_smooth_by_angle(); s.cursor.location=(0,0,0); bpy.ops.object.origin_set(type='ORIGIN_CURSOR'); b.rotation_mode='QUATERNION'; return b
def aim_arrow(o,f,p,d,k): o.location=p; o.rotation_quaternion=V(d).to_track_quat('Z','Y'); o.scale=(max(k,1e-4),)*3; [o.keyframe_insert(c,frame=f) for c in('location','rotation_quaternion','scale')]
brown(bpy.data.materials['hair'])
per=lambda t,f:None
def ext(sink_hits=(),amp=lambda t:.15,rad=(.185,.13),cx=(0,0)): return lambda t,f:surface(t,amp(t),sink_hits,rad,cx)
def hands(S0,x=.6,y=-.2,dz=.05): return (x,y,S0+dz),(-x,y,S0+dz)

def friend():
    with bpy.data.libraries.load(B+'friend.blend') as (a,b): b.objects=a.objects
    for o in b.objects: s.collection.objects.link(o)
    r=[o for o in b.objects if o.type=='ARMATURE'][0]; r.rotation_mode='QUATERNION'
    for o in b.objects:
        for q in(o.data.materials if o.type=='MESH' else []):
            if q.name.startswith('hair'): q.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.7
    return r
def paint(car):   # keep the toy's rubber and chrome, repaint its printed body plain red
    me=car.data; old=me.materials[0].node_tree; p=[q for q in old.nodes if q.type=='BSDF_PRINCIPLED'][0]; q=p.inputs['Base Color'].links[0].from_node
    while q.type!='TEX_IMAGE': q=[l.from_node for i_ in q.inputs for l in i_.links][0]
    im=q.image; w_,h_=im.size; px=np.array(im.pixels[:],'f').reshape(h_,w_,4)[...,:3]; uv=np.zeros(len(me.loops)*2,'f'); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2)%1
    lc=px[(uv[:,1]*(h_-1)).astype(int),(uv[:,0]*(w_-1)).astype(int)]; st=np.zeros(len(me.polygons),int); me.polygons.foreach_get('loop_start',st); c=lc[st]; ce=np.zeros(len(st)*3); me.polygons.foreach_get('center',ce); z=ce.reshape(-1,3)[:,2]; hi=z.max(); mx_,mn_=c.max(1),c.min(1); grey=(mx_-mn_)<.16
    k=np.where(grey&(mx_<.22),1,np.where(grey&(mx_>.45)&(z<hi*.62),2,0)); me.materials.clear()
    for nm_,col,ro,me_ in(('paint',(.40,.010,.010),.25,.1),('rubber',(.012,.012,.013),.6,0),('chrome',(.72,.72,.74),.14,1)): m,t,n,b=nodes(nm_); b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=ro; b.inputs['Metallic'].default_value=me_; b.inputs['Coat Weight'].default_value=1 if nm_=='paint' else 0; me.materials.append(m)
    me.polygons.foreach_set('material_index',k); print('car faces',np.bincount(k),flush=True)

if SHOT=='E':      # drops the last inch, then nothing: he freezes, amazed
    per=ext([(.0,1.0)],lambda t:.6*exp(-t*3)); throw([(-.12,0,0,40,2.0)],F)
    def frame(t,f):
        sk=-.965-.02*exp(-t*5)*cos(t*16); S0=-sk; q=ss(t/.35); la=np.array((.66,-.05,S0+.42))*(1-q)+np.array((.56,-.3,S0+.09))*q; ra=la*np.array((-1,1,1)); lk=keys(t,[(0,(-6,0,0)),(.35,(20,0,8)),(.85,(18,0,-10)),(1.15,(-2,0,0)),(1.6,(-3,2,2))])
        put(body((0,0,0),(8*exp(-t*3)+3,2*sin(t*2),0),lk,la,ra,*dangle(sk,t,.02),flat=.3,curl=.15),f,(0,0,sk)); scared(f,.9-.3*q,.7-.35*q,blink(t,.95,1.12)); eyes(f,.05*sin(t*5),-.2*ss((.9-t)/.2)); k=ss(t/T); camera(f,(.55-.15*k,-2.25+.25*k,.85),(0,0,.40),46,-3,1.2)
elif SHOT=='F':    # cutaway: he hangs in it like a cork
    make_cut(); up=glow('up',(.02,.42,.85),.9); AR=[arrow(up) for _ in range(4)]
    def frame(t,f):
        b=keys(t,[(0,-1.16),(.45,-1.19),(1.1,-.90),(1.7,-1.02),(2.3,-.94),(2.9,-.985),(3.7,-.955)]); S0=-b; r_=.07*sin(t*3)
        put(body((0,3*sin(t*2.1),0),(2,-3*sin(t*2.1),0),keys(t,[(0,(12,0,0)),(1.0,(-8,0,0)),(1.8,(22,0,12)),(2.6,(16,0,-14)),(3.6,(0,0,0))]),(.62,.14,S0+.09+r_*.5),(-.62,.14,S0+.09-r_*.5),*dangle(b,t,.06,.02),flat=.6,curl=.1),f,(0,-.03,b)); scared(f,.75,.35+.1*sin(t*8),blink(t,.7,1.6,2.9)); eyes(f,.12*sin(t*2),-.1)
        for i,o in enumerate(AR):
            u=((t-2.45)*1.1+i*.23)%1; on=ss((t-2.4)/.25); aim_arrow(o,f,(-.42+.28*i,-.08,-1.12+.55*u),(0,0,1),on*sin(pi*u)**.6*.95)
        k=ss(t/T); camera(f,(.55-.5*k,-4.3+.5*k,.05),(0,0,-.16),47,2*(1-k),.7,6)
    def per(t,f):
        v=keys(t,[(0,-.3),(.8,.5),(1.5,.0),(3.6,0)]); cut(f,None,0,drift=lambda g,L:g+np.stack([.012*np.sin(g[:,2]*9+t*2),0*g[:,0],.02*np.sin(t*2.2+g[:,0]*7)*np.exp(-np.abs(g[:,0])*3)],1))
elif SHOT=='G':    # pats the mud, shakes his head: it won't take him
    per=ext([(.75,.5),(1.05,.5)],lambda t:.12)
    def frame(t,f):
        sk=-.955+.008*sin(t*3); S0=-sk; pat=.22*max(0,sin((t-.45)*2*pi/.62))*(1 if .45<t<1.3 else 0); lk=keys(t,[(0,(10,0,10)),(.5,(16,0,14)),(1.1,(10,0,8)),(1.4,(-2,0,-10)),(1.65,(-2,0,12)),(1.9,(-2,0,-9)),(2.4,(-3,3,2))])
        put(body((0,0,0),(5,3*sin(t*1.5),4*sin(t*1.8)),lk,(.46,-.42,S0+.05+pat),(-.52,-.28,S0+.05),*dangle(sk,t,.02),flat=.7,curl=.15),f,(0,0,sk)); q=ss((t-1.3)/.3); expr(f,**{'mouth-corner-puller':.55*q,'mouth-open':.25*(1-q),'eyebrows-left-up':.7,'eyebrows-right-up':.5,'eyebrows-left-inner-up':.6*(1-q),'eyebrows-right-inner-up':.6*(1-q),'eye-left-closure':blink(t,.4,1.42),'eye-right-closure':blink(t,.4,1.42),'eye-left-opened-up':.4,'eye-right-opened-up':.4}); eyes(f,.1*(1-q),-.25*(1-q)); k=ss(t/T); camera(f,(-.62+.2*k,-1.75+.12*k,.95),(0,-.05,.55),48,2,1)
elif SHOT in 'HI': # sand locks round the legs
    make_cut(); red=glow('red',(.85,.015,.01),.55); AR=[arrow(red,.22) for _ in range(6)]
    def frame(t,f):
        b=-.955; S0=-b; pk=ss(t/1.1) if SHOT=='I' else 0; tug=(1-.75*pk)*(1 if SHOT=='I' else 1.1); ll,rl=dangle(b,t*1.8,.07*tug,.0); j=.012*sin(t*31)*pk; ll=(ll[0]+j,ll[1],ll[2]+.04*tug*max(0,sin(t*5)))
        put(body((4,3*sin(t*3.4),0),(10,-6*sin(t*3.4),6*sin(t*2.6)),(18,0,8*sin(t*3)),(.55,.1,S0+.09),(-.55,.1,S0+.09),ll,rl,flat=.7,curl=.2),f,(0,-.03,b)); scared(f,.9,.4+.2*sin(t*9)); k=ss(t/T)
        for i,o in enumerate(AR):
            sd=1 if i%2 else -1; z=-.22-.27*(i//2); on=ss((t-.35-.12*(i//2))/.3) if SHOT=='I' else 0; q=.30-.05*abs(sin(t*3.2-i)); aim_arrow(o,f,(sd*(q+.20),-.07,z),(-sd,0,0),on)
        if SHOT=='H': camera(f,(.9-.5*k,-3.0+.5*k,.1),(0,0,-.30),50,-4,1.3,6)
        else: camera(f,(-.45+.3*k,-2.1+.25*k,-.45),(0,0,-.45),50,3,.8,6)
    def per(t,f):
        pk=ss(t/1.1) if SHOT=='I' else .1*ss(t); cut(f,None,pk,drift=lambda g,L:pull(g,L,pk,t))
    def pull(g,L,pk,t):
        d=legd(g[:,0],g[:,2],L); c=np.where(g[:,0]>0,L['l'][1][0],L['r'][1][0]); far=np.maximum(d-.012,0); g[:,0]+=np.sign(c-g[:,0])*np.minimum(far,np.abs(c-g[:,0]))*.72*pk; g[:,2]-=.05*pk*(1+np.sin(g[:,0]*40)); g[:,:1]+=.004*np.sin(t*30+g[:,2:3]*50)*(1-pk); return g
elif SHOT=='J':    # heaves with everything he has; it gives an inch and takes it back
    per=ext([(.35,.7),(1.35,.8),(2.2,.8)],lambda t:.35)
    def frame(t,f):
        u=keys(t,[(0,0),(.25,-.1),(.8,1),(1.05,.9),(1.25,-.15),(1.8,1.1),(2.05,1.0),(2.2,-.2),(2.7,.1)]); sk=-.955+.07*u; S0=-sk; q=clamp(u); tr=.6*q*sin(t*55)
        put(body((10*q,0,0),(18-26*q+tr,4*sin(t*2),6*sin(t*2.4)),(14-30*q+tr,5*sin(t*2),0),(.42,-.30,S0+.06),(-.42,-.30,S0+.06),*dangle(sk,t,.01),flat=.9,curl=.1,sh=8*q,el=[(1.1,.5,1.6),(-1.1,.5,1.6)]),f,(0,0,sk)); pain(f,.35+.65*q,.25+.55*q); eyes(f,0,-.1); k=ss(t/T); camera(f,(-.9+.35*k,-1.95+.2*k,.42),(0,-.05,.52),44,-6+3*k,1.5+1.2*q)
elif SHOT=='K':    # the same force: a car coming off the ground
    hide(HERO); bpy.ops.import_scene.gltf(filepath=B+'car/toy.glb'); car=bpy.data.objects['ToyCar']; gl=bpy.data.objects['Glass']; hide([bpy.data.objects['Fabric']]); s.camera=cam
    for o in(car,gl): o.data.transform(M.Rotation(pi/2,4,'X'))
    co=np.zeros(len(car.data.vertices)*3); car.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); print('car',co.min(0),co.max(0),flush=True); K_=4.5/(co.max(0)-co.min(0)).max(); e=bpy.data.objects.new('carrig',None); s.collection.objects.link(e); mid=(co.max(0)+co.min(0))/2; lo=co.min(0)
    for o in(car,gl): o.parent=None; o.matrix_world=M.Identity(4); o.rotation_mode='XYZ'; o.data.transform(M.Translation((-mid[0],-mid[1],-lo[2]))); o.parent=e; o.matrix_parent_inverse=M.Identity(4); o.location=(0,0,0); o.rotation_euler=(0,0,0); o.scale=(K_,)*3
    paint(car); cb=glow('cable',(.05,.05,.055),0); hk=[]; top_=1.42*4.5/4.4
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.09,location=(0,0,2.55)); o=bpy.context.object; o.data.materials.append(cb); o.parent=e
    for x,y in((.75,1.1),(-.75,1.1),(.75,-1.1),(-.75,-1.1),None and 0 or (0,0)):
        a,b=V((x,y,.62)),V((0,0,2.55)); 
        if x==0: a,b=V((0,0,2.55)),V((0,0,14))
        bpy.ops.mesh.primitive_cylinder_add(radius=.022 if x else .035,depth=(b-a).length,location=(a+b)/2); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(b-a).to_track_quat('Z','Y'); o.data.materials.append(cb); o.parent=e
    e.rotation_mode='XYZ'; per=ext([(.75,2.2)],lambda t:.1,(.95,1.9),(.1,1.6)); throw([(.7,-.8,.3,40,1.7),(.8,.9,.4,40,1.7),(1.15,.1,.2,30,.6),(1.6,.3,.4,24,.4)],F)
    def frame(t,f):
        u=keys(t,[(0,0),(.35,.0),(.72,.05),(1.0,.36),(1.35,.50),(1.9,.72),(2.8,1.02)]); sw=ss((t-.7)/.6); e.location=(.1,1.6,-.10+u); e.rotation_euler=(math.radians(2.6*sin(t*2.3)*sw+(3*exp(-(t-.8)**2/.05))),math.radians(1.6*sin(t*2.9)*sw),math.radians(34+5*sw*sin(t*.9))); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_euler',frame=f); k=ss(t/T); camera(f,(-1.9+.7*k,-7.6+.5*k,.60),(.15,1.4,1.30+.25*k),43,-3,1.4,5)
elif SHOT in 'LM': # a friend hauls on his arms
    fr_=friend(); per=ext([(.3,.7),(1.2,.7),(2.0,.7)],lambda t:.3,(.14,.19)); R90=M.Rotation(pi/2,4,'Z')
    def frame(t,f):
        u=.5-.5*cos(t*2*pi/.95+(0 if SHOT=='L' else 2)); u=u**.7; sk=-.955+.075*u; m1=M.Translation((0,0,sk))@R90; m2=M.Translation((.96+.06*u,0,.0))@M.Rotation(-pi/2,4,'Z'); G=V((.56+.07*u,0,.69+.03*u+.003*sin(t*60)*u)); i1,i2=m1.inverted(),m2.inverted(); tr=.7*u*sin(t*50)
        use(hero); H=[i1@(G+V((0,y,0))) for y in(.10,-.10)]; put(body((6+4*u,0,0),(9+8*u+tr,0,0),((-6 if SHOT=='L' else -26)-12*u,6*sin(t*3),6*sin(t*2)-(34 if SHOT=='M' else 8)),H[0],H[1],*dangle(sk,t,.008,0,-.02),curl=.9,sh=14*u,el=[(.9,.3,1.1),(-.9,.3,1.1)]),f,m1); pain(f,.6+.4*u,.35+.6*u); eyes(f,0,.05)
        use(fr_); H=[i2@(G+V((-.07,y,.015))) for y in(-.10,.10)]; dn=-.36-.04*u; m2b=m2@M.Translation((0,0,dn)); i2=m2b.inverted(); H=[i2@(G+V((.095,y,.03))) for y in(-.10,.10)]; ft=[i2@V((x,y,.10)) for x,y in((.70,-.17),(1.22,.17))]
        P=body((-14-9*u,0,0),(6-8*u+tr,0,0),(4+10*u,0,4*sin(t*2.6)),H[0],H[1],ft[0],ft[1],curl=1.0,kn=[(.3,-2.5,.4),(-.3,-2.5,.4)],toes=[(.15,-1,-.25),(-.25,-1,-.25)]); put(P,f,m2b); pain(f,.2+.3*u,.2+.3*u); use(hero); k=ss(t/T)
        if SHOT=='L': camera(f,(.35+.3*k,-3.75+.3*k,.80),(.66,0,.66),44,2,1.3,4)
        else: camera(f,(.86-.05*k,-1.10+.1*k,1.12),(.27,-.02,.66),44,-6+2*k,1.4+u,2.8)
elif SHOT=='N':    # he hears it, and looks back
    make_tide(); s1=ext([],lambda t:.12); per=lambda t,f:(s1(t,f),move_tide(t,19-4.0*t,.42))
    def frame(t,f):
        sk=-.955; S0=-sk; z=keys(t,[(0,4),(.35,2),(.5,-6),(.78,62),(1.0,58),(1.45,60),(1.72,8),(2.1,2)]); k=ss(t/T)
        put(body((0,0,0),(4+2*sin(t*8),0,.42*z),(keys(t,[(0,12),(.45,4),(.8,-2),(1.5,-2),(1.8,-6),(2.1,-4)]),0,.72*z),(.5,-.3+.3*z/60,S0+.07),(-.5,-.3-.1*z/60,S0+.07),*dangle(sk,t,.02),flat=.7,curl=.2),f,(0,0,sk)); q=ss((t-.8)/.4); scared(f,.3+.7*q,.2+.7*q*(1 if t<1.5 else .9),blink(t,.42)); eyes(f,keys(t,[(0,0),(.42,.05),(.55,.4),(.9,.25),(1.5,.3),(1.72,.0),(2,0)]),0); camera(f,(.42-.1*k,-1.75+.2*k,.92),(.0,0,.70),42,-2+4*k,1.2+q,4.5)
elif SHOT=='O':    # what he sees
    hide(HERO); make_tide(); s1=ext([],lambda t:.1); per=lambda t,f:(s1(t,f),move_tide(t+3,8.2-5.2*t-.6*t*t,.62))
    def frame(t,f): put(body((0,0,0),(0,0,0),(0,0,0),(.5,0,1),(-.5,0,1),*dangle(0,0)),f,(0,0,-5)); k=t/T; camera(f,(.1*sin(t*3),-.1,.72+.02*sin(t*9)),(0,5,.55),30,3*sin(t*4),3.2,8)
elif SHOT=='P':    # leans back, arms wide, and the mud carries him
    make_tide(); s1=ext([(.55,.7)],lambda t:.3,(.24,.34),(0,.12)); per=lambda t,f:(s1(t,f),move_tide(t+4,9.5-.35*t,.20))
    def frame(t,f):
        u=keys(t,[(0,0),(.2,-.08),(.75,.86),(1.05,1.02),(1.4,.97),(2.3,1.0)]); sk=-.955+.10*u; S0=-sk; hz=.95+sk; a=max(0,u); w=lambda x,y,z:(x,y,z-sk); la=np.array(w(.52,-.3,.08))*(1-a)+np.array(w(.80,.40,.07))*a; la[2]+=.45*max(0,sin(pi*clamp(t/.8))); ra=la*np.array((-1,1,1)); ll,rl=dangle(sk,t,.02,0,-.10-.28*a)
        put(body((-50*u,0,0),(-16*u,0,0),(26*u-6,0,-10*sin(t*1.7)),la,ra,ll,rl,flat=0,curl=.1),f,(0,0,sk)); scared(f,.75-.35*a,.55-.3*a,blink(t,1.1)); eyes(f,0,.1); k=ss(t/T); camera(f,(-2.3+.3*k,-2.35+.2*k,1.35),(0,.22,.18),45,2,1.0,4)
elif SHOT in 'QRV':# wiggling opens a gap, water runs down it
    make_cut()
    def frame(t,f):
        b=-.90; S0=-b; w=2*pi*1.55; am=ss(t/.4); y=-.05
        def foot(k,on,ph=0): c=k*.17; z=.10; return (c+k*.02+.085*on*sin(t*w+ph),y-.03+.04*on*cos(t*w+ph),z+.055*on*cos(t*w+ph))
        both=SHOT=='V'; ll=foot(1,am*(1 if SHOT!='R' else .75)); rl=foot(-1,am if both else 0,2.4); lift=.12*ss((t-2.2)/1.2) if SHOT=='R' else 0; ll=(ll[0],ll[1],ll[2]+lift)
        put(body((-20,2.5*sin(t*w)*am,3*sin(t*w)*am),(-16,-2*sin(t*w),0),(24,0,6*sin(t*1.3)),(.72,.34,S0+.08),(-.72,.34,S0+.08),ll,rl,flat=0,curl=.15,kn=[(.42+.1*sin(t*w),-2.5,.5),(-.35,-2.5,.5)]),f,(0,-.045,b)); k=ss(t/T)
        if both: q=ss((t-.4)/.4); smile(f,1.0*q,.2,blink(t,.3,1.9))
        else: expr(f,**{'mouth-compression':.5,'eyebrows-left-down':.4,'eyebrows-right-down':.4,'eye-left-closure':0,'eye-right-closure':0})
        eyes(f,0,-.1)
        if SHOT=='Q': camera(f,(.75-.35*k,-3.0+.45*k,-.12),(.03,0,-.30),50,-3+2*k,.9,6)
        elif SHOT=='R': camera(f,(.45-.2*k,-1.75-.1*k,-.38-.08*k),(.14,0,-.36-.12*k),52,4-3*k,.7,5)
        else: camera(f,(-.35+.35*k,-2.3-1.5*k,-.30+.35*k),(0,0,-.40+.22*k),47,3*(1-k),.8,6)
    def per(t,f):
        if SHOT=='Q': cut(f,('l',.04+.16*ss(t/2)),.5,.045,drift=lambda g,L:shake(g,t,.5))
        elif SHOT=='R': dep=keys(t,[(0,.10),(.6,.34),(1.2,.62),(1.8,.95),(2.3,1.12),(3.7,1.2)]); cut(f,('l',dep),.55-.4*ss((t-1.6)/1.5),.055+.035*ss((t-1.4)/1.4),drift=lambda g,L:loosen(g,L,t,dep))
        else: cut(f,('lr',1.25),.1,.075,drift=lambda g,L:shake(g,t,1))
    def shake(g,t,a): e=np.exp(-np.abs(g[:,0]-.17)*5) if SHOT!='V' else 1; g[:,0]+=.012*a*e*np.sin(t*9.7+g[:,2]*12); g[:,2]+=.010*a*e*np.cos(t*9.7+g[:,0]*20); return g
    def loosen(g,L,t,dep): d=legd(g[:,0],g[:,2],L,'l'); q=np.exp(-np.maximum(d,0)/.12)*np.clip((dep+g[:,2])/.2,0,1); g[:,2]-=.16*q*ss((t-1)/2.4)*(.4+.6*np.abs(np.sin(g[:,0]*90))); g[:,0]+=.05*q*np.sin(g[:,2]*33)*ss((t-1)/2); return shake(g,t,.8)
elif SHOT=='S':    # one leg, the other, and roll
    make_tide(); throw([(.12,.17,-.45,34,1.7),(.80,-.17,-.45,34,1.7)],F); s1=ext([(.12,.9),(.80,.9)],lambda t:.4*exp(-t),(.25,.36),(0,.1)); per=lambda t,f:(s1(t,f),move_tide(t+6,8.0-.35*t,.20)); mudlevel(1.03)
    def frame(t,f):
        sk=keys(t,[(0,-.855),(.7,-.83),(1.4,-.80),(1.7,-.79),(3.4,-.79)]); PZ=.95; a1,a2=ss((t-.0)/.62),ss((t-.68)/.62); w=lambda x,y,z:(x,y,z-sk); u=ss((t-1.55)/1.65); ang=2*pi*u
        def leg(k,a): lo=np.array((k*.16,-.36,-.68)); mi=np.array((k*.26,-.52,.34)); hi=np.array((k*.15,-.80,.12)); p=(1-a)**2*lo+2*a*(1-a)*mi*1.0+a*a*hi; return w(*p)
        tk=ss((t-1.35)/.35); arm=lambda k:tuple(np.array(w(k*.80,.42,.09))*(1-tk)+np.array(w(k*.16,.18,.38))*tk); lie=ss(t/1.5)
        P=body((-60-24*lie,0,0),(-14*(1-tk)+4*tk,0,0),(24*(1-lie)+8,0,0),arm(1),arm(-1),leg(1,a1),leg(-1,a2),curl=.35,kn=[(.5,-1.2,2.4),(-.5,-1.2,2.4)],toes=[(.1,-.5,.8) if a1>.5 else (.1,-.7,-.5),(-.1,-.5,.8) if a2>.5 else (-.1,-.7,-.5)])
        piv=V((0,0,PZ+sk+.0)); m=M.Translation((1.55*u,0,.05*sin(pi*u)))@M.Translation(piv)@M.Rotation(ang,4,'Y')@M.Translation(-piv)@M.Translation((0,0,sk)); put(P,f,m); pain(f,.35,.35) if t<1.6 else scared(f,.35,.3); k=ss((t-1.3)/1.8); camera(f,(-1.5+1.7*k,-3.0,2.75-.1*k),(.0+1.35*k,-.02,.10),44,3-4*k,1.0,5)
elif SHOT=='U':    # out, flat on his back, breathing
    per=ext([],lambda t:0,(.3,.8),(5,5)); mudlevel(1.03)
    def frame(t,f):
        sk=-.80; br=sin(t*6.6); P=body((-84,0,0),(3+1.2*br,0,0),keys(t,[(0,(6,0,22)),(.5,(8,0,14)),(.95,(10,0,-2)),(1.7,(10,0,-3))]),(.52,.62,.95),(-.30,.10,1.10+.012*br),(.2,-.8,.92),(-.2,-.8,.92),curl=.4,toes=[(.3,-.4,.8),(-.3,-.4,.8)]); put(P,f,(0,0,sk)); q=ss((t-.8)/.4); smile(f,.95*q,.55+.25*br-.2*q,max(blink(t,.88),1-ss((t+.1)/.45))); eyes(f,.05*(1-q),0); k=ss(t/T); camera(f,(.22-.1*k,.30,1.55-.12*k),(.0,.62,.14),46,4-3*k,1.0,3)
for f in range(-1,F+2): frame(f/FPS,f)
render(F,per)
