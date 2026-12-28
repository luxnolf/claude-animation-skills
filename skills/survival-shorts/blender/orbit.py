"""Orbit stage: Earth with weather and a thin blue edge, stars, a space station with an airlock, helmets, a steel test chamber. Used by no_spacesuit.py."""
exec(open(os.path.join(HERE,'shaft.py')).read()); _c=open(os.path.join(HERE,'carstage.py')).read()
exec(cutout(_c,'def glass(','class Car: pass')); exec(cutout(_c,'def guest(name)','def recolor(')); go=lambda pm,f:put(pm[0],f,pm[1])
SUN=(58,0,-52)
def space(sun=SUN,e=5.2,amb=.012,fillk=.9,frot=(100,0,20)):   # hard sunlight, blue light coming back up from the Earth
    world_col((.35,.5,.8),amb); bpy.ops.object.light_add(type='SUN',rotation=[rad(a) for a in sun]); l=bpy.context.object.data; l.energy=e; l.angle=.01; l.color=(1,.97,.92); fill(fillk,frot,(.45,.68,1))
def stars(n=1500,D=5000,seed=2,k=1):
    R=np.random.default_rng(seed); d=R.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; v=[];q=[]
    for i,a in enumerate(d):
        u=np.cross(a,(.3,.2,1)); u/=np.linalg.norm(u); w_=np.cross(a,u); z=D*(.0007+.0018*R.random()**6); v+=[a*D+z*(u*cos(x)+w_*sin(x)) for x in(0,2.09,4.19)]; q.append((3*i,3*i+1,3*i+2))
    o=mesh('stars',v,q,flat('star',(1,1,1),1,em=2.6*k)); o.visible_diffuse=False; o.visible_glossy=False; o.visible_shadow=False; return o
def earth(dirn=(0,.25,-1),alt=60,R_=637,turn=(0,0,0),k=1,F=0,spin=.35):   # dirn: which way the planet lies
    d=V(dirn).normalized(); c=d*(R_+alt); m,t,n,p=nodes('earth'); o_=objtex(t); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/R_,)*3; t.links.new(o_,mp.inputs[0]); q=mp.outputs[0]
    land=nse(t,2.3,12,q,.62); col=ramp(t,nse(t,5,8,q,.6),[(.35,(.055,.095,.030)),(.5,(.16,.15,.06)),(.62,(.34,.25,.13))]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(ramp(t,land,[(.525,(0,)*3),(.54,(1,)*3)]),mx.inputs[0]); mx.inputs[6].default_value=(.006,.030,.095,1); t.links.new(col,mx.inputs[7])
    w1=n.new('ShaderNodeTexNoise'); w1.inputs['Scale'].default_value=3.2; w1.inputs['Detail'].default_value=3; t.links.new(q,w1.inputs['Vector']); va=n.new('ShaderNodeVectorMath'); va.operation='MULTIPLY_ADD'; t.links.new(w1.outputs[1],va.inputs[0]); va.inputs[1].default_value=(.42,.42,.42); t.links.new(q,va.inputs[2]); mp2=n.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(1,1,2.1); t.links.new(va.outputs[0],mp2.inputs[0]); cl=ramp(t,nse(t,4.5,14,mp2.outputs[0],.66),[(.47,(0,)*3),(.60,(.72,)*3),(.72,(1,)*3)])
    m2=n.new('ShaderNodeMix'); m2.data_type='RGBA'; t.links.new(cl,m2.inputs[0]); t.links.new(mx.outputs[2],m2.inputs[6]); m2.inputs[7].default_value=(.82,.84,.88,1); t.links.new(m2.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.62; p.inputs['Specular IOR Level'].default_value=.25
    bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=128,radius=R_,location=c); e=bpy.context.object; e.data.materials.append(m); bpy.ops.object.shade_smooth(); e.rotation_euler=[rad(a) for a in turn]
    if F:
        for f in(-1,F+1): e.rotation_euler=[rad(a) for a in(turn[0]+spin*f/FPS,turn[1],turn[2])]; key(e,f,'rotation_euler')
        linear(e)
    ks=1.022; ca=math.sqrt(1-1/ks**2); a=bpy.data.materials.new('air'); a.use_nodes=True; t=a.node_tree; n=t.nodes; n.clear(); o=n.new('ShaderNodeOutputMaterial'); g=n.new('ShaderNodeNewGeometry'); dt=n.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; t.links.new(g.outputs['Incoming'],dt.inputs[0]); t.links.new(g.outputs['Normal'],dt.inputs[1]); ab=n.new('ShaderNodeMath'); ab.operation='ABSOLUTE'; t.links.new(dt.outputs['Value'],ab.inputs[0])
    sd=n.new('ShaderNodeVectorMath'); sd.operation='DOT_PRODUCT'; t.links.new(g.outputs['Normal'],sd.inputs[0]); L=[o_ for o_ in bpy.data.objects if o_.type=='LIGHT' and o_.data.type=='SUN' and o_.data.use_shadow]; bpy.context.view_layer.update(); sv=(L[0].matrix_world.to_quaternion()@V((0,0,1))) if L else V((0,0,1)); sd.inputs[1].default_value=sv; lt=ramp(t,sd.outputs['Value'],[(0,(.10,)*3),(.25,(1,)*3)])
    e_=n.new('ShaderNodeEmission'); r=ramp(t,ab.outputs[0],[(0,(0,0,0)),(ca*.45,(.02,.09,.34)),(ca*.95,(.24,.52,1.0)),(ca*1.6,(.07,.20,.52)),(.75,(.006,.02,.06))]); mu=n.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; t.links.new(r,mu.inputs[6]); t.links.new(lt,mu.inputs[7]); t.links.new(mu.outputs[2],e_.inputs[0]); e_.inputs[1].default_value=1.35*k
    tr=n.new('ShaderNodeBsdfTransparent'); ad=n.new('ShaderNodeAddShader'); t.links.new(tr.outputs[0],ad.inputs[0]); t.links.new(e_.outputs[0],ad.inputs[1]); mi=n.new('ShaderNodeMixShader'); t.links.new(g.outputs['Backfacing'],mi.inputs[0]); t.links.new(ad.outputs[0],mi.inputs[1]); tr2=n.new('ShaderNodeBsdfTransparent'); t.links.new(tr2.outputs[0],mi.inputs[2]); t.links.new(mi.outputs[0],o.inputs[0])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=128,radius=R_*ks,location=c); h=bpy.context.object; h.data.materials.append(a); bpy.ops.object.shade_smooth(); h.visible_shadow=h.visible_diffuse=h.visible_glossy=False; return e
def ring(p,r,w_,mat,par=None,ax='y',n=56):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=w_,major_segments=n,minor_segments=12,location=p,rotation={'y':(pi/2,0,0),'x':(0,pi/2,0),'z':(0,0,0)}[ax]); o=bpy.context.object; o.data.materials.append(mat); bpy.ops.object.shade_smooth(); o.parent=par; return o
class Station: pass
def station(door=True,panels=True):   # airlock mouth at the origin, facing -Y; the rest lies behind it
    S=Station(); e=S.e=empty('station'); wh=S.wh=tiles('blanket',(.62,.63,.64),(.54,.555,.57),.62,.46,(.30,.31,.33),.62,.5,.010,'w'); gr=S.gr=brushed('frame',(.40,.41,.43),.38); dk=S.dk=flat('dkk',(.02,.02,.024),.6); go_=flat('gold',(.62,.40,.10),.30,.9); warm=flat('warm',(1,.86,.62),.5,em=2.2)
    def tub(y0,y1,r,mat,r1=None,n=64): o=lathe([(y0,0,r,r),(y1,0,r1 or r,r1 or r)],mat,'tub',n); o.parent=e; return o
    v=[];q=[];n=64   # the airlock tube, open at the end
    for y,r in((0,.74),(0,1.18),(.18,1.26),(2.6,1.26),(2.6,.92),(.10,.86),(0,.74)): v+=[(r*cos(2*pi*i/n),y,r*sin(2*pi*i/n)) for i in range(n)]
    for a in range(6): q+=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for i in range(n)]
    o=mesh('lock',v,q,wh,e,True); o.modifiers.new('e','EDGE_SPLIT').split_angle=rad(35); back=lathe([(2.55,0,.95,.95),(2.62,0,.95,.95)],flat('inn',(.42,.42,.40),.6),'back',48); back.parent=e
    ring((0,-.01,0),.80,.055,gr,e); ring((0,.2,0),1.27,.03,gr,e); ring((0,1.4,0),1.28,.03,gr,e); [box((1.02*cos(a),-.02,1.02*sin(a)),(.10,.06,.10),gr,e,.012) for a in np.linspace(0,2*pi,13)[:-1]]
    for x in(-1,1):   # hand rails, yellow
        yl=flat('hr',(.70,.48,.05),.4); tube([(x*.98,.02,-.42),(x*1.0,-.13,-.40),(x*1.0,-.13,.40),(x*.98,.02,.42)],.018,yl,e)
    S.in_=lamp((0,1.7,.5),60,.6,(-60,0,0),(1,.82,.58),e); box((0,2.45,.45),(.8,.05,.09),warm,e,.01); [box((x*.62,1.3,z),(.10,1.4,.18),gr,e,.02) for x in(-1,1) for z in(-.35,.35)]
    main=lathe([(-7,0,1.4,1.4),(-6.4,0,2.15,2.15),(6.4,0,2.15,2.15),(7,0,1.4,1.4)],wh,'main',72); main.rotation_euler=(0,0,pi/2); main.location=(0,4.6,0); main.parent=e
    for x in(-6.4,-3.2,3.2,6.4): ring((x,4.6,0),2.17,.05,gr,e,'x',72)
    for i,x in enumerate((-5,-1.8,1.8,5)):
        w=lathe([(0,0,.34,.34),(.10,0,.30,.30)],gr,'port',32); w.location=(x,2.46,.45); w.parent=e; w=lathe([(0,0,.24,.24),(.02,0,.24,.24)],warm if i in(1,2) else flat('pg',(.02,.03,.05),.05,coat=1),'pg',32); w.location=(x,2.44,.45); w.parent=e
    box((0,4.6,2.5),(15,.8,.7),gr,e,.03); [box((x,4.6,2.95),(.7,1.1,.5),go_,e,.04) for x in(-4,0,4.4)]
    if panels:
        cells=tiles('cells',(.010,.020,.085),(.014,.030,.115),.55,.55,(.30,.32,.36),.18,0,.022); S.pan=[]
        for sx in(-1,1):
            for z in(-1,1): o=box((sx*(12.5),4.6,2.5+z*2.6),(9.5,.05,4.4),tiles('cells%d%d'%(sx,z),(.010,.020,.085),(.014,.030,.115),.55,.55,(.30,.32,.36),.18,0,.022,'w'),e); S.pan.append(o)
            cyl((sx*7,4.6,2.5),(sx*17.4,4.6,2.5),.09,gr,e)
    if door:
        S.door=empty('door'); S.door.parent=e; S.door.location=(-.84,-.05,0); g=lathe([(-.10,0,.60,.60),(-.07,0,.74,.74),(.03,0,.76,.76),(.05,0,.70,.70)],wh,'dr',56); g.location=(.84,0,0); g.parent=S.door; ring((.84,-.10,0),.30,.022,flat('hr2',(.70,.48,.05),.4),S.door); [box((.84+.15*cos(a),-.105,.15*sin(a)),(.28*abs(cos(a))+.03,.02,.28*abs(sin(a))+.03),bpy.data.materials['hr2'],S.door) for a in(0,pi/2)]; ring((.84,-.05,0),.70,.02,gr,S.door)
    return S
def stick(o,P,m,bone,f):   # a prop modelled around the resting body follows one bone
    m=m if isinstance(m,M) else M.Translation(m); w=m@P.get(bone)@REST[bone].inverted(); l,q,_=w.decompose(); o.rotation_mode='QUATERNION'; o.location=l
    if 'q' in o and Q(o['q']).dot(q)<0: q=-q
    o['q']=list(q); o.rotation_quaternion=q; key(o,f,'location','rotation_quaternion')
def ball(p,r,mat,par=None,sc=(1,1,1),seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p,segments=seg,ring_count=seg//2); o=bpy.context.object; o.scale=[r*x for x in sc]; o.data.materials.append(mat); bpy.ops.object.shade_smooth(); o.parent=par; return o
def suit(r=None,visor='gold',col=(.70,.71,.72),puff=.022):   # turns whoever is posed now into a suited astronaut; returns (helmet, pack), follow head and spine_03
    r=r or hero; wh=flat('suit',col,.75); gr=brushed('neck',(.5,.51,.53),.3); K={c.name.split('.')[0]:c for c in r.children}
    K['clothes'].data.materials[0]=wh; K['shoes'].data.materials[0]=wh
    for n in('clothes','shoes'):
        d=K[n].modifiers.new('puff','DISPLACE'); d.strength=puff; d.mid_level=0
    if visor=='gold': K['body'].data.materials[0]=flat('glv',(.52,.53,.55),.7)
    zc=TOP+.085; h=empty('helm')
    if visor=='gold': ball((0,.0,zc),.185,wh,h,(1,1.05,1.08)); ball((0,-.050,zc+.005),.160,flat('vis',(.85,.52,.12),.06,1),h,(1,1,.92)); 
    else:
        bo=K['body']; bo.data.materials.append(flat('glv',(.50,.51,.53),.7)); gi={g.index for g in bo.vertex_groups if g.name.startswith(('hand_','thumb','index','middle','ring','pinky'))}; hv={v.index for v in bo.data.vertices if sum(g.weight for g in v.groups if g.group in gi)>.5}
        for q in bo.data.polygons: q.material_index=1 if all(i in hv for i in q.vertices) else 0
        b=ball((0,-.01,zc),.185,glass('bub',(.94,.97,1),.05),h,(1,1.05,1.12)); b.visible_shadow=False; o=ball((0,.045,zc+.01),.188,wh,h,(1,.98,1.12)); me=o.data; me.transform(M.Rotation(pi/2,4,'X')); import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y<.15],context='VERTS'); bm.to_mesh(me); bm.free(); sl=o.modifiers.new('s','SOLIDIFY'); sl.thickness=.05
    ring((0,.0,zc-.175),.145,.026,gr,h,'z'); pk=empty('pack')
    box((0,.235,1.32),(.44,.20,.64),wh,pk,.05); box((0,-.165,1.22),(.26,.09,.18),wh,pk,.02); [box((x,-.215,1.25),(.035,.02,.035),flat('kn%d'%i,c,.4),pk,.006) for i,(x,c) in enumerate(((-.08,(.6,.05,.03)),(0,(.05,.2,.55)),(.08,(.7,.5,.05))))]
    return h,pk
def spin(p,x=0,y=0,z=0): return M.Translation(p)@M.Rotation(rad(z),4,'Z')@M.Rotation(rad(y),4,'Y')@M.Rotation(rad(x),4,'X')@M.Translation((0,0,-1.0))   # turn about the belly
def puffs(te,F,p,n=14,size=1.2,v=(0,-3.2,0),spread=1.0,col=(.85,.92,1),k=.9,al=.45,life=1.3):   # air rushing out and thinning to nothing
    R=random.Random(8)
    for i in range(n):
        o=cloud(i,1,col,k,al); d=V((R.gauss(0,.4),R.gauss(0,.2),R.gauss(0,.4)))*spread; t0=te+R.random()*.35
        for f in range(-1,F+2):
            u=max(0,f/FPS-t0); o.location=V(p)+(V(v)*R_v(i)+d)*u*1.2; q=size*(.15+1.4*u/life)*max(0,1-u/life)**.7 if u>0 else 0; o.scale=(q+1e-4,q*1.2+1e-4,1); key(o,f,'location','scale')
R_v=lambda i:.55+.75*abs(sin(i*2.7))
def chamber():   # a 1960s steel vacuum chamber, seen from inside
    st=brushed('chst',(.36,.375,.39),.42,(1.5,30,30),.14); rb=flat('chrb',(.17,.18,.19),.5,.7); fl=tiles('chfl',(.13,.135,.14),(.16,.165,.17),.25,.25,(.03,.03,.03),.45,0,.02); e=empty('ch'); n=72; R_=2.6; v=[(R_*cos(2*pi*i/n),y,1.55+R_*sin(2*pi*i/n)) for y in(-6.5,3.4) for i in range(n)]; mesh('wall',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],st,e,True)
    for y in np.arange(-6,3.4,1.15): ring((0,y,1.55),R_-.02,.07,rb,e,'y',72)
    b=lathe([(3.35,0,2.6,2.6),(3.4,0,2.55,2.55),(3.55,0,2.55,2.55)],st,'bk',72); b.location=(0,0,1.55); box((0,-1.5,-.06),(4.2,10,.12),fl,e)
    dr=lathe([(3.22,0,1.02,1.02),(3.34,0,1.10,1.10)],rb,'dr',56); dr.location=(0,0,1.30); d2=lathe([(3.10,0,.84,.84),(3.22,0,.98,.98)],st,'dr2',56); d2.location=(0,0,1.30); [cyl((.92*cos(a),3.02,1.3+.92*sin(a)),(.92*cos(a),3.2,1.3+.92*sin(a)),.045,rb) for a in np.linspace(0,2*pi,17)[:-1]]
    g=lathe([(3.00,0,.24,.24),(3.10,0,.30,.30)],rb,'pt',40); g.location=(0,0,1.62); g=lathe([(2.98,0,.19,.19),(3.0,0,.19,.19)],flat('ptg',(1,.85,.55),.2,em=3.5),'ptg',40); g.location=(0,0,1.62)
    for x in(-1,1): [cyl((x*2.15,-6,z),(x*2.15,3.3,z),.06,flat('pipe%d'%i,c,.45,.3)) for i,(z,c) in enumerate(((2.45,(.42,.08,.04)),(2.65,(.40,.40,.38)),(.55,(.10,.20,.32))))]
    lamp((0,-1.0,3.75),150,.9,(0,0,0),(1,.92,.80)); lamp((-1.6,-3.4,2.6),70,.7,(58,0,-38),(.75,.86,1)); lamp((1.7,-3.0,1.6),30,.7,(80,0,42),(1,.85,.65)); box((0,-1.0,3.86),(.9,.9,.05),flat('chl',(1,.95,.85),.5,em=5),e,.02); world_col((.5,.6,.8),.05); return e
def halo(col=(1,.62,.30),k=1.6):   # soft round glow that always faces the lens
    me=bpy.data.meshes.new('halo'); me.from_pydata([(-.5,-.5,0),(.5,-.5,0),(.5,.5,0),(-.5,.5,0)],[],[(0,1,2,3)]); o=bpy.data.objects.new('halo',me); s.collection.objects.link(o); m=bpy.data.materials.new('halo'); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); q=n.new('ShaderNodeOutputMaterial'); l=n.new('ShaderNodeVectorMath'); l.operation='LENGTH'; t.links.new(objtex(t),l.inputs[0]); e=n.new('ShaderNodeEmission'); t.links.new(ramp(t,l.outputs['Value'],[(0,(1,.92,.75)),(.05,tuple(.55*c for c in col)),(.16,tuple(.16*c for c in col)),(.32,tuple(.04*c for c in col)),(.49,(0,0,0))]),e.inputs[0]); e.inputs[1].default_value=k; tr=n.new('ShaderNodeBsdfTransparent'); a=n.new('ShaderNodeAddShader'); t.links.new(e.outputs[0],a.inputs[0]); t.links.new(tr.outputs[0],a.inputs[1]); t.links.new(a.outputs[0],q.inputs[0]); me.materials.append(m); o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; c=o.constraints.new('TRACK_TO'); c.target=cam; c.track_axis='TRACK_Z'; c.up_axis='UP_Y'; return o
