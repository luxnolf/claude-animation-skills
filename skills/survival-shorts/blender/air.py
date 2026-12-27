"""Sky stage: the falling person, wind, clouds, the ground far below, planes, pines. Used by plane_fall.py."""
import os; HERE=os.path.dirname(os.path.abspath(__file__)); BLEND=globals().get('BLEND','hero2.blend')
_s=open(os.path.join(HERE,'stage.py')).read(); _q=open(os.path.join(HERE,'quicksand.py')).read()
cutout=lambda t,a,b:t[t.index(a):t.index(b)]
exec(_s[:_s.index('# ---------- place:')].replace('man2.blend',BLEND)); exec(cutout(_s,'def nodes(name)','def mud()')); exec(cutout(_s,'def grid(','pool=grid')); exec(_s[_s.index('def render(F,per)'):])
cd.clip_start=.03; cd.clip_end=3000000
sin,cos,pi,exp=math.sin,math.cos,math.pi,math.exp; hero=rig; LASTS={hero.name:LAST}; LEGS={}; HERO=[hero]+list(hero.children)
exec(cutout(_q,'def use(r)','# ---------- the tide')); exec(cutout(_q,'def glow(','brown(')); per=lambda t,f:None
rad=math.radians; PB=lambda m:m.node_tree.nodes['Principled BSDF']
def flat(name,col,ro=.6,me=0,em=0,emc=None,coat=0): m,t,n,p=nodes(name); p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=ro; p.inputs['Metallic'].default_value=me; p.inputs['Coat Weight'].default_value=coat; p.inputs['Emission Strength'].default_value=em; p.inputs['Emission Color'].default_value=(*(emc or col),1); return m
PB(bpy.data.materials['hair']).inputs['Roughness'].default_value=.7
# ---------- sky and sun
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; _t=w.node_tree; BG=_t.nodes['Background']; w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=256
def day(turn=0,sun=(50,0,-38),e=4.4):
    x=_t.nodes.new('ShaderNodeTexEnvironment'); x.image=bpy.data.images.load(B+'sky.hdr'); c=_t.nodes.new('ShaderNodeTexCoord'); m=_t.nodes.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(0,0,rad(turn)); _t.links.new(c.outputs['Generated'],m.inputs[0]); _t.links.new(m.outputs[0],x.inputs[0]); _t.links.new(x.outputs[0],BG.inputs[0]); BG.inputs[1].default_value=1
    bpy.ops.object.light_add(type='SUN',rotation=[rad(a) for a in sun]); l=bpy.context.object.data; l.energy=e; l.angle=.02; l.color=(1,.94,.85); return l
def night(top=(.006,.014,.045),low=(.05,.09,.17),moon=(48,0,35),e=.9):
    c=_t.nodes.new('ShaderNodeTexCoord'); q=_t.nodes.new('ShaderNodeSeparateXYZ'); _t.links.new(c.outputs['Generated'],q.inputs[0]); _t.links.new(ramp(_t,q.outputs[2],[(0,low),(.12,low),(.75,top)]),BG.inputs[0]); BG.inputs[1].default_value=1.5
    bpy.ops.object.light_add(type='SUN',rotation=[rad(a) for a in moon]); l=bpy.context.object.data; l.energy=e; l.angle=.03; l.color=(.62,.78,1); return l
def fill(e=1.4,rot=(75,0,0),col=(.85,.93,1)):   # soft light from the camera's side, no shadows
    l=bpy.data.lights.new('fill','SUN'); l.energy=e; l.color=col; l.use_shadow=False; l.angle=.5; o=bpy.data.objects.new('fill',l); o.rotation_euler=[rad(x) for x in rot]; s.collection.objects.link(o)
HAZE=(.40,.60,.90)
def haze(m,D,col=HAZE,e=.95):   # far things fade into the air
    t=m.node_tree; o=t.nodes['Material Output']; src=o.inputs[0].links[0].from_socket; c=t.nodes.new('ShaderNodeCameraData'); a=t.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY'; a.inputs[1].default_value=-1/D; t.links.new(c.outputs['View Distance'],a.inputs[0]); b=t.nodes.new('ShaderNodeMath'); b.operation='EXPONENT'; t.links.new(a.outputs[0],b.inputs[0]); k=t.nodes.new('ShaderNodeMath'); k.operation='SUBTRACT'; k.inputs[0].default_value=1; t.links.new(b.outputs[0],k.inputs[1]); em=t.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=e; x=t.nodes.new('ShaderNodeMixShader'); t.links.new(k.outputs[0],x.inputs[0]); t.links.new(src,x.inputs[1]); t.links.new(em.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],o.inputs[0]); return m
def key(o,f,*p):
    for c in p or('location',): o.keyframe_insert(c,frame=f)
world=bpy.data.objects.new('world',None); s.collection.objects.link(world)   # everything on the ground hangs from this
def ground(D=6500,dark=1,col=HAZE,wave=.35):
    m,t,n,p=nodes('ground'); im=n.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(B+'pf/ground.png'); lk=n.new('ShaderNodeTexImage'); lk.image=bpy.data.images.load(B+'pf/lake.png'); lk.image.colorspace_settings.name='Non-Color'; h=n.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=1.32; h.inputs['Value'].default_value=1.35*dark; t.links.new(im.outputs[0],h.inputs['Color']); t.links.new(h.outputs[0],p.inputs['Base Color'])
    t.links.new(ramp(t,lk.outputs[0],[(.2,(.95,)*3),(.8,(.24,)*3)]),p.inputs['Roughness']); p.inputs['Specular IOR Level'].default_value=.4; g=n.new('ShaderNodeTexCoord').outputs['Object']; b=n.new('ShaderNodeBump'); b.inputs['Distance'].default_value=9; mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=wave; t.links.new(lk.outputs[0],mu.inputs[0]); t.links.new(mu.outputs[0],b.inputs['Strength']); t.links.new(nse(t,.05,9,g,.7),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); haze(m,D,col)
    im.extension=lk.extension='MIRROR'; a=20000; b_=1500000; me=bpy.data.meshes.new('gr'); me.from_pydata([(-a,-a,0),(a,-a,0),(a,a,0),(-a,a,0)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[i],'uv',c) for i,c in enumerate([(-2,-2),(3,-2),(3,3),(-2,3)])]; o=bpy.data.objects.new('gr',me); s.collection.objects.link(o); me.materials.append(m); o.parent=world
    q=haze(flat('far',(.0875*1.25*dark,.135*1.3*dark,.048*1.25*dark),1),D,col); me=bpy.data.meshes.new('fr'); me.from_pydata([(-b_,-b_,0),(b_,-b_,0),(b_,b_,0),(-b_,b_,0),(-a,-a,0),(a,-a,0),(a,a,0),(-a,a,0)],[],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); o=bpy.data.objects.new('fr',me); s.collection.objects.link(o); me.materials.append(q); o.parent=world
# ---------- clouds: pictures of a real cloud, always turned to the camera
_cm={}
def cloudmat(i,tint=(1,1,1),k=1.25,al=1):
    q=(i,tint,k,al)
    if q in _cm: return _cm[q]
    a=np.load(B+f'pf/cloud{i}.npy')[::-1].copy(); h,w_=a.shape[:2]; ex,ey=np.meshgrid(np.linspace(0,1,w_),np.linspace(0,1,h)); a*=(np.clip(np.minimum(np.minimum(ex,1-ex),np.minimum(ey,1-ey))/.07,0,1)**.7)[...,None]
    im=bpy.data.images.new(f'c{i}{len(_cm)}',w_,h,alpha=False,float_buffer=True); c=a.copy(); c[...,3]=1; im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(c.ravel()); im.pack(); al_=np.repeat(a[...,3:],4,2); al_[...,3]=1; ia=bpy.data.images.new(f'a{i}{len(_cm)}',w_,h,alpha=False,float_buffer=True); ia.colorspace_settings.name='Non-Color'; ia.pixels.foreach_set(al_.ravel()); ia.pack()
    m=bpy.data.materials.new('cloud'); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); o=n.new('ShaderNodeOutputMaterial'); x=n.new('ShaderNodeTexImage'); x.image=im; y=n.new('ShaderNodeTexImage'); y.image=ia; e=n.new('ShaderNodeEmission'); mm=n.new('ShaderNodeMix'); mm.data_type='RGBA'; mm.blend_type='MULTIPLY'; mm.inputs[0].default_value=1; t.links.new(x.outputs[0],mm.inputs[6]); mm.inputs[7].default_value=(*[c_*al for c_ in tint],1); t.links.new(mm.outputs[2],e.inputs[0]); e.inputs[1].default_value=k
    tr=n.new('ShaderNodeBsdfTransparent'); iv=n.new('ShaderNodeMath'); iv.operation='MULTIPLY_ADD'; iv.inputs[1].default_value=-al; iv.inputs[2].default_value=1; t.links.new(y.outputs[0],iv.inputs[0]); t.links.new(iv.outputs[0],tr.inputs[0]); ad=n.new('ShaderNodeAddShader'); t.links.new(e.outputs[0],ad.inputs[0]); t.links.new(tr.outputs[0],ad.inputs[1]); t.links.new(ad.outputs[0],o.inputs[0]); _cm[q]=m; return m
def cloud(i,size,tint=(1,1,1),k=1.25,al=1,mat=None):
    me=bpy.data.meshes.new('cl'); a,b=size/2,size*.656/2; me.from_pydata([(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[j],'uv',c) for j,c in enumerate([(0,0),(1,0),(1,1),(0,1)])]; o=bpy.data.objects.new('cl',me); s.collection.objects.link(o); me.materials.append(mat or cloudmat(i%4,tint,k,al)); o.visible_shadow=False; o.visible_diffuse=False; c=o.constraints.new('TRACK_TO'); c.target=cam; c.track_axis='TRACK_Z'; c.up_axis='UP_Y'; return o
def rush(lst,F,v):   # clouds streaming past: (i,size,x,y,z0)
    for i,sz,x,y,z in lst:
        o=cloud(i,sz)
        for f in(-1,F+1): o.location=(x,y,z+v*f/FPS); key(o,f)
        for c in curves(o): [setattr(k,'interpolation','LINEAR') for k in c.keyframe_points]
def curves(o):
    a=o.animation_data.action
    try: return list(a.fcurves)
    except AttributeError: return [c for l in a.layers for st in l.strips for b in st.channelbags for c in b.fcurves]
def streaks(F,n=60,v=54,box=(2.6,2.6,5),off=(0,0,0),r=.0035,L=.16,seed=1,al=.55):   # fine lines of wind
    m=bpy.data.materials.new('st'); m.use_nodes=True; t=m.node_tree; q=t.nodes; q.clear(); o=q.new('ShaderNodeOutputMaterial'); e=q.new('ShaderNodeEmission'); e.inputs[1].default_value=1.1; tr=q.new('ShaderNodeBsdfTransparent'); x=q.new('ShaderNodeMixShader'); x.inputs[0].default_value=al; t.links.new(tr.outputs[0],x.inputs[1]); t.links.new(e.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],o.inputs[0])
    R=random.Random(seed); bpy.ops.mesh.primitive_cylinder_add(radius=1,depth=1,vertices=6); src=bpy.context.object; src.data.materials.append(m); src.hide_render=True; H=box[2]*2
    for i in range(n):
        a=bpy.data.objects.new('s',src.data); s.collection.objects.link(a); a.parent=None; a.scale=(r,r,L*R.uniform(.5,1.6)); a.visible_shadow=False; x,y=R.uniform(-1,1)*box[0],R.uniform(-1,1)*box[1]
        if math.hypot(x,y)<.75: x+=.9*(1 if x>0 else -1)
        z0=R.uniform(0,H)
        for f in range(-1,F+2):
            u=(z0+v*f/FPS); a.location=(x+off[0],y+off[1],(u%H)-H/2+off[2]); key(a,f)
        for c in curves(a):
            K=c.keyframe_points
            for k0,k1 in zip(K,list(K)[1:]): k0.interpolation='CONSTANT' if abs(k1.co.y-k0.co.y)>H*.5 else 'LINEAR'
# ---------- clothes: solid colours, and cloth that whips in the wind
def islands(me):
    p=list(range(len(me.vertices)))
    def fd(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    for e in me.edges: a,b=fd(e.vertices[0]),fd(e.vertices[1]); p[a]=b
    return np.array([fd(i) for i in range(len(p))])
def dress(top,legs=None,sat=.12,o=None):
    o=o or bpy.data.objects['clothes']; me=o.data; I=islands(me); n=len(me.vertices); z=np.zeros(n*3); me.vertices.foreach_get('co',z); z=z[2::3]; up=np.zeros(n,'f')
    for i in set(I): q=I==i; up[q]=1 if z[q].max()>min(1.15,.68*z.max()) else 0
    a=me.attributes.new('up','FLOAT','POINT'); a.data.foreach_set('value',up); m=me.materials[0]; t=m.node_tree; p=PB(m); src=p.inputs['Base Color'].links[0].from_socket; hs=t.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat; hs.inputs['Value'].default_value=3; t.links.new(src,hs.inputs['Color'])
    at=t.nodes.new('ShaderNodeAttribute'); at.attribute_name='up'; x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; t.links.new(at.outputs['Fac'],x.inputs[0]); x.inputs[7].default_value=(*top,1); t.links.new(src,x.inputs[6])
    if legs: x.inputs[6].default_value=(*legs,1); t.links.remove(x.inputs[6].links[0])
    t.links.new(x.outputs[2],p.inputs['Base Color'])
def flutter(F,k=.03,names=('clothes','hair'),v=9,scale=.16):
    e=bpy.data.objects.new('fl',None); s.collection.objects.link(e); e.parent=hero
    for f in range(-1,F+2): e.location=(0,-v*f/FPS*.6,-v*f/FPS); key(e,f)
    tx=bpy.data.textures.new('fl','CLOUDS'); tx.noise_scale=scale; tx.noise_depth=1; tx.contrast=2.0
    for nm in names:
        o=bpy.data.objects[nm]; m=o.modifiers.new('fl','DISPLACE'); m.texture=tx; m.texture_coords='OBJECT'; m.texture_coords_object=e; m.strength=k*(.55 if nm=='hair' else 1); m.mid_level=.32 if nm=='hair' else .08; bpy.context.view_layer.objects.active=o
        while o.modifiers.find('fl')>0: bpy.ops.object.modifier_move_up(modifier='fl')
# ---------- the fall
def flip(p,yaw=0,pitch=0,roll=0): return M.Translation(p)@M.Rotation(rad(yaw),4,'Z')@M.Rotation(rad(roll),4,'Y')@M.Rotation(rad(90+pitch),4,'X')@M.Translation((0,0,-.98))
def arch(t,look=(-34,0,0),spread=1,jit=1,la=(0,0,0),ra=(0,0,0),pel=(0,0,0),tor=(-14,0,0),legs=1,curl=.25):
    j=lambda a,f=6:jit*.045*nz(t,f,a); q=spread
    L=(.30+.40*q+j(1)+la[0],.20+.12*q+j(2)+la[1],1.20+.46*q+j(3)+la[2]); R_=(-(.30+.40*q)+j(4)+ra[0],.20+.12*q+j(5)+ra[1],1.20+.46*q+j(6)+ra[2])
    ll=(.16+.22*legs+j(7),.42*legs+.1+j(8),.30+.03*legs+j(9)); rl=(-.16-.22*legs+j(10),.42*legs+.1+j(11),.30+.03*legs+j(12))
    return body(pel,tuple(np.array(tor)+(0,jit*2*nz(t,3,13),jit*2*nz(t,3,14))),tuple(np.array(look)+jit*2.0*np.array((nz(t,5,15),nz(t,5,16),nz(t,5,17)))),L,R_,ll,rl,curl=curl,el=[(1.4,-.5,1.1),(-1.4,-.5,1.1)],kn=[(.6,-2.5,.2),(-.6,-2.5,.2)],toes=[(.1,.7,-.7),(-.1,.7,-.7)])
# ---------- planes, built from rings
def lathe(rings,mat,name='hull',n=40):   # rings: (y,z,half-width,half-height)
    v=[(w_*cos(2*pi*i/n),y,z+h*sin(2*pi*i/n)) for y,z,w_,h in rings for i in range(n)]; q=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for a in range(len(rings)-1) for i in range(n)]+[tuple(range(n)),tuple(range((len(rings)-1)*n,len(rings)*n))]; me=bpy.data.meshes.new(name); me.from_pydata(v,[],q); me.polygons.foreach_set('use_smooth',[True]*len(q)); me.materials.append(mat); o=bpy.data.objects.new(name,me); s.collection.objects.link(o); return o
def wing(sec,mat,n=18):   # sections: (x,y leading edge,z,chord,thickness,upright?)
    v=[]
    for x,y,z,c,th,up in sec:
        for i in range(n):
            a=2*pi*i/n; u=(1+cos(a))/2; h=th*sin(a)*(.35+1.0*(1-u)**.5*u**.35 if 0<u<1 else .3); v.append((x+(h if up else 0),y+c*(u),z+(0 if up else h)))
    m=len(sec); q=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for a in range(m-1) for i in range(n)]+[tuple(range(n)),tuple(range((m-1)*n,m*n))]; me=bpy.data.meshes.new('wing'); me.from_pydata(v,[],q); me.polygons.foreach_set('use_smooth',[True]*len(q)); me.materials.append(mat); o=bpy.data.objects.new('wing',me); s.collection.objects.link(o); return o
def disc(p,r,mat):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=.01,location=p,rotation=(pi/2,0,0),vertices=48); o=bpy.context.object; o.data.materials.append(mat); return o
def prop_mat(k=.16):
    m=bpy.data.materials.new('prop'); m.use_nodes=True; t=m.node_tree; n=t.nodes; p=n['Principled BSDF']; p.inputs['Base Color'].default_value=(.05,.05,.05,1); p.inputs['Alpha'].default_value=k; return m
def group(obs):
    e=bpy.data.objects.new('plane',None); s.collection.objects.link(e)
    for o in obs: o.parent=e
    return e
def smallplane():   # flies toward -Y; 12 m long, door open on its left side (+X)
    wh=flat('white',(.78,.80,.82),.25,coat=1); rd=flat('stripe',(.62,.03,.02),.3,coat=1); gl=flat('glass',(.015,.02,.03),.08,coat=1); bk=flat('dark',(.01,.01,.012),.8); mt=flat('metal',(.6,.6,.62),.25,1); O=[]
    O+= [lathe([(-6.2,0,.05,.05),(-6.0,.02,.34,.32),(-5.3,.05,.62,.60),(-4.3,.12,.80,.86),(-3.2,.18,.88,1.0),(1.4,.18,.88,1.0),(3.0,.30,.66,.78),(5.0,.50,.30,.42),(6.3,.62,.08,.16)],wh)]
    O+= [lathe([(-6.05,-.10,.30,.10),(-5.3,-.10,.635,.10),(-4.3,-.10,.815,.10),(-3.2,-.10,.895,.10),(1.4,-.10,.895,.10),(3.0,.10,.675,.08),(5.0,.44,.31,.05)],rd)]
    O+= [wing([(-8.6,-1.0,1.35,1.1,.10,0),(-3,-1.5,1.22,1.8,.17,0),(3,-1.5,1.22,1.8,.17,0),(8.6,-1.0,1.35,1.1,.10,0)],wh),wing([(-3.0,5.0,.75,.8,.06,0),(0,4.7,.75,1.3,.09,0),(3.0,5.0,.75,.8,.06,0)],wh),wing([(0,3.7,.7,2.3,.10,1),(0,5.3,2.9,1.1,.06,1)],rd)]
    for x in(-2.6,2.6): O+=[lathe([(-3.3,1.0,.10,.10),(-3.0,1.0,.36,.36),(-1.8,1.02,.42,.42),(.4,1.10,.16,.2)],wh),disc((x,-3.28,1.0),1.15,prop_mat())]; O[-2].location.x=x
    for sx in(-1,1):
        for i in range(5):
            if sx==1 and i>=3: continue
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(sx*.83,-2.9+i*.85,.42),segments=20,ring_count=12); o=bpy.context.object; o.scale=(.075,.22,.20); o.data.materials.append(gl); O.append(o)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(0,-4.6,.62),segments=32,ring_count=20); o=bpy.context.object; o.scale=(.60,.75,.42); o.data.materials.append(gl); bpy.ops.object.shade_smooth(); O.append(o)
    bpy.ops.mesh.primitive_cube_add(size=1,location=(.72,.35,.12)); o=bpy.context.object; o.scale=(.40,1.05,1.35); o.data.materials.append(bk); b=o.modifiers.new('b','BEVEL'); b.width=.08; b.segments=4; O.append(o)
    return group(O)
def bomber():   # a 1940s four-engine night bomber; flies toward -Y, 21 m long
    top=flat('camo',(.045,.05,.032),.65); m=top; t=m.node_tree; g=t.nodes.new('ShaderNodeTexCoord').outputs['Object']; t.links.new(ramp(t,nse(t,.35,2,g,.4),[(.47,(.040,.052,.030)),(.50,(.075,.055,.035))]),PB(m).inputs['Base Color']); bk=flat('under',(.012,.012,.014),.6); gl=flat('glass',(.02,.03,.045),.08,coat=1); O=[]
    O+=[lathe([(-10.4,.1,.25,.3),(-10.0,.1,.70,.75),(-9.0,.1,.95,1.1),(-6,.15,1.0,1.25),(1,.15,1.0,1.25),(6,.35,.72,.85),(9.6,.6,.42,.5),(10.4,.65,.42,.55),(10.9,.65,.15,.2)],top)]
    O+=[wing([(-15.5,-1.6,1.05,1.6,.12,0),(-5,-3.4,.25,4.4,.42,0),(0,-3.6,.0,4.9,.5,0),(5,-3.4,.25,4.4,.42,0),(15.5,-1.6,1.05,1.6,.12,0)],top),wing([(-5,8.6,.95,1.5,.09,0),(0,8.3,.95,2.1,.12,0),(5,8.6,.95,1.5,.09,0)],top)]
    for x in(-5,5): O+=[wing([(x,9.2,-.8,1.1,.08,1),(x,8.4,.3,2.1,.11,1),(x,8.5,1.6,2.0,.11,1),(x,9.1,2.7,1.0,.07,1)],top)]
    for x,z in((-8.6,.35),(-4.2,.05),(4.2,.05),(8.6,.35)): o=lathe([(-6.6,z,.12,.12),(-6.2,z,.42,.45),(-4.5,z-.05,.55,.62),(-1.5,z,.4,.45),(0.2,z+.1,.12,.15)],top); o.location.x=x; O+=[o,disc((x,-6.5,z),2.0,prop_mat(.13))]
    for p,sc in(((0,-7.6,1.15),(.5,1.5,.55)),((0,-9.9,.2),(.62,.75,.62)),((0,1.5,1.35),(.55,.6,.5)),((0,10.75,.7),(.42,.5,.5))): bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p,segments=24,ring_count=16); o=bpy.context.object; o.scale=sc; o.data.materials.append(gl); bpy.ops.object.shade_smooth(); O.append(o)
    return group(O)
# ---------- pines: every needle is there, and copies are free
def pine(H=13,seed=1,snow=0,dens=1.0,name='pine'):
    R=np.random.default_rng(seed); v=[]; q=[]; mt=[]; nv=0
    def tri(P,mi): nonlocal nv; k=len(P); v.append(P.reshape(-1,3)); q.append(np.arange(nv,nv+k*3).reshape(-1,3)); mt.append(np.full(k,mi)); nv+=k*3
    def stick(a,b,r0,r1,n=5):
        d=b-a; d=d/np.linalg.norm(d); u=np.cross(d,(0,0,1.)) if abs(d[2])<.9 else np.cross(d,(1.,0,0)); u/=np.linalg.norm(u); w_=np.cross(d,u); an=np.arange(n)*2*pi/n; c=np.cos(an)[:,None]*u+np.sin(an)[:,None]*w_; A=a+c*r0; B_=b+c*r1; tri(np.concatenate([np.stack([A,np.roll(A,-1,0),B_],1),np.stack([np.roll(A,-1,0),np.roll(B_,-1,0),B_],1)]),0)
    stick(np.zeros(3),np.array((0,0,H*.97)),H*.017,.01,9); W_=int(H*2.3)
    sn=[]
    for i in range(W_):
        z=H*(.13+.85*i/W_); Lb=(1-z/H)**.85*H*.25+.12; nb=int(6+3*(1-z/H))
        for b in range(nb):
            a=2*pi*(b+R.random()*.7)/nb+i*2.4; l=Lb*R.uniform(.75,1.12); d=np.array((cos(a),sin(a),0)); sag=(.30-.55*z/H)*l; m_=max(4,int(l/.12*dens)); p0=np.array((0,0,z)); pt=lambda u:p0+d*l*u+np.array((0,0,-sag*u*u+.10*l*u))
            stick(pt(0),pt(.55),.018*l+.004,.01*l+.003); stick(pt(.55),pt(1),.01*l+.003,.003)
            us=np.linspace(.12,1,m_); side=np.array((-d[1],d[0],0))
            for sg in(-1,1):
                for u in us:
                    tl=l*(.34*(1.08-u)+.05)*R.uniform(.7,1.2); o=pt(u); td=d*.75+side*sg*.95+np.array((0,0,R.uniform(-.25,.12))); td/=np.linalg.norm(td); nn=max(5,int(tl/.022*dens)); c=o+td*np.linspace(0,tl,nn)[:,None]; ln=R.uniform(.07,.12,nn)*(.8+.4*(1-u)); an=R.random(nn)*2*pi; e1=np.cross(td,(0,0,1.)); e1/=np.linalg.norm(e1); e2=np.cross(e1,td); rd=np.cos(an)[:,None]*e1+np.sin(an)[:,None]*e2*.7+td*.75; rd/=np.linalg.norm(rd,axis=1)[:,None]; wd=np.cross(rd,R.normal(size=(nn,3))); wd/=np.linalg.norm(wd,axis=1)[:,None]; tri(np.stack([c-wd*.011/dens**.7,c+wd*.011/dens**.7,c+rd*ln[:,None]*(1.25)],1),1)
            if snow:
                for u in np.arange(.22,1.02,.12): sn.append((*(pt(u)+np.array((0,0,.035))),l*(.15*(1.15-u)+.045)*R.uniform(.8,1.25),a))
    if sn:
        import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1); I=np.array([x.co[:] for x in bm.verts]); T=np.array([[x.index for x in fc.verts] for fc in bm.faces]); bm.free()
        for x,y,z,r,a in sn: J=I*(1+.22*np.sin(I[:,[1]]*4+x*9)+.16*np.sin(I[:,[0]]*5+y*7)); P=J*np.array((r*1.15,r*.75,r*.26)); P=np.stack([P[:,0]*cos(a)-P[:,1]*sin(a)+x,P[:,0]*sin(a)+P[:,1]*cos(a)+y,P[:,2]+z],1); v.append(P); q.append(T+nv); mt.append(np.full(len(T),2)); nv+=len(P)
    P=np.concatenate(v); Q_=np.concatenate(q); me=bpy.data.meshes.new(name); me.vertices.add(len(P)); me.vertices.foreach_set('co',P.ravel()); me.loops.add(Q_.size); me.loops.foreach_set('vertex_index',Q_.ravel()); me.polygons.add(len(Q_)); me.polygons.foreach_set('loop_start',np.arange(0,Q_.size,3)); me.update(calc_edges=True)
    for m in PM: me.materials.append(m)
    me.polygons.foreach_set('material_index',np.concatenate(mt)); me.polygons.foreach_set('use_smooth',np.concatenate(mt)==2); print(name,len(Q_),flush=True); return me
def pinemats(green=(.060,.150,.040),dark=1):
    global PM; bk=flat('bark',(.10*dark,.062*dark,.040*dark),.95); nd,t,n,p=nodes('needles'); g=n.new('ShaderNodeObjectInfo').outputs['Random']; c=green; t.links.new(ramp(t,g,[(0,tuple(x*.65 for x in c)),(.5,c),(1,(c[0]*1.6,c[1]*1.25,c[2]*1.1))]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=.55; PM=[bk,nd,flat('snow',(.80,.85,.93),.75)]; PB(PM[2]).inputs['Subsurface Weight'].default_value=0
def plant(mes,pts,seed=1,sc=(.75,1.25),parent=None):
    R=random.Random(seed); out=[]
    for x,y,z in pts: o=bpy.data.objects.new('tree',R.choice(mes)); s.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(R.uniform(-.03,.03),R.uniform(-.03,.03),R.uniform(0,6.28)); k=R.uniform(*sc); o.scale=(k,k,k*R.uniform(.92,1.12)); o.parent=parent; out.append(o)
    return out
def bits(events,F,mats,seed=5,size=(.01,.05),g=9.8,shape='ico',stretch=.25,drag=0):   # (time,(x,y,z),count,speed,(ux,uy,uz) push, spread)
    R=random.Random(seed); src=[]
    for m in mats:
        if shape=='ico': bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1)
        else: bpy.ops.mesh.primitive_cone_add(radius1=.12,depth=2,vertices=5)
        o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); o.hide_render=True; src.append(o.data)
        if shape=='ico':
            for q in o.data.vertices: q.co*=1+.45*noise.noise(q.co*1.7+V((seed,0,0)))
    for te,p,n_,sp,push,spr in events:
        for i in range(n_):
            d=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(); v0=(V((d.x,d.y,abs(d.z)))*sp*R.uniform(.25,1)+V(push)*R.uniform(.5,1.1)); p0=V(p)+V((R.gauss(0,spr),R.gauss(0,spr),R.gauss(0,spr*.5))); sz=size[0]+(size[1]-size[0])*R.random()**3; o=bpy.data.objects.new('bit',R.choice(src)); s.collection.objects.link(o); o.rotation_mode='QUATERNION'; ax=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(); wr=R.uniform(-14,14)
            for f in range(-1,F+2):
                t=f/FPS-te; tt=max(0,t); k=(1-exp(-drag*tt))/drag if drag else tt; o.location=p0+v0*k-V((0,0,(.5*g*tt*tt if not drag else g/drag*(tt-k)))); vel=v0*(exp(-drag*tt) if drag else 1)-V((0,0,g*tt)); st=1+min(2,vel.length*stretch*.3); o.rotation_quaternion=Q(ax,wr*tt) if shape!='ico' else vel.to_track_quat('Z','Y'); a=sz if t>=0 else 0; o.scale=(a/st**.5,a/st**.5,a*st); key(o,f,'location','rotation_quaternion','scale')

def jet(p,L,r,F,k=14,seed=0,v=11,par=None):   # one tongue of fire blowing back along +Y
    m=bpy.data.materials.new('jet'); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); o_=n.new('ShaderNodeOutputMaterial'); tc=n.new('ShaderNodeTexCoord').outputs['Object']; sp=n.new('ShaderNodeSeparateXYZ'); t.links.new(tc,sp.inputs[0]); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.5/r,.55/r,1.5/r); t.links.new(tc,mp.inputs[0])
    for f in range(-1,F+2): mp.inputs['Location'].default_value=(seed*3.1,-v*f/FPS*.55/r,seed); mp.inputs['Location'].keyframe_insert('default_value',frame=f)
    no=nse(t,1.0,5,mp.outputs[0],.62); u=n.new('ShaderNodeMath'); u.operation='MULTIPLY'; u.inputs[1].default_value=1/L; t.links.new(sp.outputs[1],u.inputs[0]); fc=n.new('ShaderNodeLayerWeight'); fc.inputs[0].default_value=.5
    x=n.new('ShaderNodeMath'); x.operation='MULTIPLY_ADD'; t.links.new(u.outputs[0],x.inputs[0]); x.inputs[1].default_value=-.62; t.links.new(no,x.inputs[2]); y=n.new('ShaderNodeMath'); y.operation='MULTIPLY_ADD'; t.links.new(fc.outputs['Facing'],y.inputs[0]); y.inputs[1].default_value=-.55; t.links.new(x.outputs[0],y.inputs[2])
    e=n.new('ShaderNodeEmission'); t.links.new(ramp(t,y.outputs[0],[(-0.0,(.9,.05,.004)),(.16,(1,.17,.015)),(.34,(1,.48,.08)),(.55,(1,.85,.45))]),e.inputs[0]); e.inputs[1].default_value=k; al=ramp(t,y.outputs[0],[(.02,(0,)*3),(.22,(1,)*3)]); tr=n.new('ShaderNodeBsdfTransparent'); mx=n.new('ShaderNodeMixShader'); t.links.new(al,mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(e.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o_.inputs[0])
    N_=26; o=lathe([(L*i/N_,.10*r*sin(i*.9+seed)*i/N_,r*(.35+1.0*sin(pi*min(1,(i/N_)**.55*.93)))*(1+.18*sin(i*1.7+seed)),r*(.35+1.0*sin(pi*min(1,(i/N_)**.55*.93)))*(1+.18*sin(i*1.3+seed*2))) for i in range(N_+1)],m,'jet',28); o.location=p; o.parent=par; o.visible_shadow=False
    tx=bpy.data.textures.new('jt','CLOUDS'); tx.noise_scale=.8*r; e_=bpy.data.objects.new('je',None); s.collection.objects.link(e_); e_.parent=o
    for f in range(-1,F+2): e_.location=(0,v*f/FPS,0); key(e_,f)
    d=o.modifiers.new('d','DISPLACE'); d.texture=tx; d.texture_coords='OBJECT'; d.texture_coords_object=e_; d.strength=1.1*r; return o
def smoke(p,F,n=16,v=15,life=1.5,size=(1.6,6.5),par=None,seed=2):
    R=random.Random(seed); S=[cloudmat(i,(.13,.105,.10),1.0,.8) for i in range(4)]
    for i in range(n):
        o=cloud(0,1,mat=S[i%4]); o.parent=par; a=R.uniform(.8,1.2); dx,dz=R.gauss(0,.5),R.uniform(0,1.3); pr=None
        for f in range(-1,F+2):
            u=((f/FPS+life*i/n)%life)/life; q=(size[0]+(size[1]-size[0])*u)*a*min(1,u*7)*min(1,(1-u)*3); o.location=(p[0]+dx*u,p[1]+4+v*u*life,p[2]+dz*u+.6*u); o.scale=(q+1e-4,q*1.25+1e-4,1); key(o,f,'location','scale')
        for c in curves(o):
            K=c.keyframe_points
            for k0,k1 in zip(K,list(K)[1:]): k0.interpolation='CONSTANT' if (c.data_path=='location' and c.array_index==1 and k1.co.y<k0.co.y) else 'LINEAR'
