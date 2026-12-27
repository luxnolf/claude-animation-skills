"""Sinking car stage: a plain 4-door built from numbers, river, bridge, murky water, breaking glass. Used by sinking_car.py."""
_b=open(os.path.join(HERE,'shaft.py')).read(); exec(cutout(_b,'def world_col','WD,DP,HT=')); exec(cutout(_b,'class Cable:','def wire(')); exec(cutout(_b,'HIP=REST','def stand(')); exec(cutout(_b,'def stand(','def floaty('))
_p=open(os.path.join(HERE,'plane_fall.py')).read(); exec(cutout(_p,'def water(','def dummy()'))
go=lambda pm,f:put(pm[0],f,pm[1]); lin=lambda y,k:float(np.interp(y,[a for a,_ in k],[b for _,b in k]))
def smo(y,k): return keys(y,k)
KW=[(-2.28,.52),(-2.2,.70),(-2.0,.81),(-1.5,.885),(-.5,.905),(1.0,.905),(1.7,.87),(2.1,.79),(2.24,.70),(2.30,.55)]; KT=[(-2.28,.60),(-2.2,.68),(-2.0,.76),(-1.5,.87),(-.98,.945),(0,.965),(1.4,1.0),(1.75,1.03),(2.1,1.01),(2.24,.96),(2.30,.88)]; KB=[(-2.28,.42),(-2.2,.33),(-2.0,.25),(0,.22),(1.9,.26),(2.24,.38),(2.30,.50)]; NN=5.2
def hullx(y,z): w,t,b=smo(y,KW),smo(y,KT),smo(y,KB); c,h=(t+b)/2,(t-b)/2; return w*max(0,1-abs((z-c)/h)**NN)**(1/NN)
gx=lambda z:.848-(z-.965)*.44     # how far out the side glass leans at height z
def glass(name='glass',tint=(.80,.90,.90),k=.10):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); o=n.new('ShaderNodeOutputMaterial'); tr=n.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(*tint,1); g=n.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.03; f=n.new('ShaderNodeLayerWeight'); f.inputs[0].default_value=k*2; x=n.new('ShaderNodeMixShader'); t.links.new(f.outputs['Fresnel'],x.inputs[0]); t.links.new(tr.outputs[0],x.inputs[1]); t.links.new(g.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],o.inputs[0]); return m
def mesh(name,v,q,mat,par=None,smooth=False,sol=0):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,a)) for a in v],[],q); me.materials.append(mat); me.polygons.foreach_set('use_smooth',[smooth]*len(q)); o=bpy.data.objects.new(name,me); s.collection.objects.link(o); o.parent=par
    if sol: b=o.modifiers.new('s','SOLIDIFY'); b.thickness=sol; b.offset=0
    return o
def tube(P,r,mat,par,n=40): c=Cable(r,mat,n,8); c.set(P); c.o.parent=par; return c.o
def soft_(p,d,mat,par,bev,rot=(0,0,0)): o=box(p,d,mat,par,bev); o.modifiers['b'].segments=5; o.rotation_euler=[rad(a) for a in rot]; [setattr(q,'use_smooth',True) for q in o.data.polygons]; o.modifiers.new('w','WEIGHTED_NORMAL'); return o
class Car: pass
_hull=None
def hull_mesh():
    ys=np.r_[np.linspace(-2.28,-2.0,9),np.linspace(-1.95,1.95,70),np.linspace(2.0,2.30,9)]; na=72; v=[]
    for y in ys:
        w,t,b=smo(y,KW),smo(y,KT),smo(y,KB); c,h=(t+b)/2,(t-b)/2
        for i in range(na): a=2*pi*i/na; ca,sa=cos(a),sin(a); v.append((w*math.copysign(abs(ca)**(2/NN),ca),y,c+h*math.copysign(abs(sa)**(2/NN),sa)))
    m=len(ys); q=[(a*na+i,a*na+(i+1)%na,(a+1)*na+(i+1)%na,(a+1)*na+i) for a in range(m-1) for i in range(na)]+[tuple(range(na))[::-1],tuple(range((m-1)*na,m*na))]; return v,q
def car(col=(.42,.012,.012),inside=True):
    global _hull; C=Car(); e=C.e=empty('car'); C.paint=paint_=flat('paint',col,.28,.15,coat=1); blk=C.blk=flat('blk',(.012,.012,.013),.45); rub=flat('rub',(.014,.014,.015),.75); chrm=flat('chrome',(.70,.71,.73),.16,1); trim=C.trim=flat('plast',(.045,.047,.052),.6); fab=rough('fab',(.055,.06,.07),(.085,.09,.10),30,.95,.15); lgt=flat('lgt',(.24,.24,.25),.8)
    if _hull is None:
        v,q=hull_mesh(); o=mesh('hull',v,q,paint_,None,True); cut_=[]
        for y in(-1.38,1.42):
            for x in(-1,1): bpy.ops.mesh.primitive_cylinder_add(radius=.375,depth=.42,location=(x*.84,y,.33),rotation=(0,pi/2,0),vertices=56); cut_.append(bpy.context.object)
        cut_.append(box((0,.20,1.02),(1.53,2.36,1.36),blk)); 
        for c in cut_:
            b=o.modifiers.new('x','BOOLEAN'); b.operation='DIFFERENCE'; b.object=c; b.solver='EXACT'
        bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); _hull=me; [bpy.data.objects.remove(c) for c in cut_+[o]]
    me=_hull.copy(); me.materials.clear(); me.materials.append(paint_); C.hull=bpy.data.objects.new('hull',me); s.collection.objects.link(C.hull); C.hull.parent=e; bpy.context.view_layer.objects.active=C.hull; [ob.select_set(False) for ob in bpy.context.selected_objects]; C.hull.select_set(True); bpy.ops.object.shade_smooth_by_angle(angle=rad(38))
    # wheels
    C.wheels=[]
    for y in(-1.38,1.42):
        for x in(-1,1):
            w=empty('wheel'); w.parent=e; w.location=(x*.79,y,.33); bpy.ops.mesh.primitive_torus_add(major_radius=.255,minor_radius=.082,major_segments=56,minor_segments=18,rotation=(0,pi/2,0)); o=bpy.context.object; o.scale=(1,1,1.25); o.data.materials.append(rub); bpy.ops.object.shade_smooth(); o.parent=w
            cyl((x*.02,0,0),(x*.06,0,0),.205,blk,w,40); cyl((x*.05,0,0),(x*.10,0,0),.05,chrm,w,24); bpy.ops.mesh.primitive_torus_add(major_radius=.205,minor_radius=.016,major_segments=48,minor_segments=10,rotation=(0,pi/2,0)); o=bpy.context.object; o.location=(x*.085,0,0); o.data.materials.append(chrm); bpy.ops.object.shade_smooth(); o.parent=w
            for k in range(5): g=box((x*.08,0,.115),(.022,.055,.19),chrm,None,.006); g.parent=w; a=2*pi*k/5; g.location=(x*.08,.115*sin(a),.115*cos(a)); g.rotation_euler=(-a,0,0)
            C.wheels.append(w)
    # roof, pillars, glass
    ZT=1.46; G=C.gl=glass(); rx=lambda y:gx(ZT)+.012
    X,Y=np.meshgrid(np.linspace(-1,1,17),np.linspace(-.30,1.02,15)); v=[(x*rx(y),y,ZT+.055*(1-abs(x)**2.6)+.012*sin(pi*(y+.3)/1.32)) for x,y in zip(X.ravel(),Y.ravel())]; q=[(j*17+i,j*17+i+1,(j+1)*17+i+1,(j+1)*17+i) for j in range(14) for i in range(16)]; mesh('roof',v,q,paint_,e,True,.03)
    v=[(a,b,c-.03) for a,b,c in v]; mesh('liner',v,q,lgt,e,True)
    tube([(-.60,-.315,ZT+.012),(0,-.33,ZT+.05),(.60,-.315,ZT+.012)],.036,blk,e); tube([(-.60,1.03,ZT+.005),(0,1.03,ZT+.04),(.60,1.03,ZT+.005)],.030,blk,e)
    for x in(-1,1):
        tube([(x*(gx(.95)-.02),-1.02,.93),(x*(gx(1.2)),-.68,1.20),(x*rx(0),-.28,ZT)],.030,blk,e); tube([(x*rx(0),-.30,ZT),(x*(rx(0)+.004),.35,ZT+.014),(x*rx(0),1.02,ZT)],.026,blk,e); tube([(x*rx(0),1.0,ZT),(x*(gx(1.25)),1.36,1.27),(x*.80,1.72,1.00)],.045,paint_,e); tube([(x*(gx(.94)-.005),.235,.94),(x*(gx(ZT)-.0),.26,ZT)],.030,blk,e)
    for x in(-1,1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.040,location=(x*(rx(0)-.004),-.295,ZT+.004),segments=20,ring_count=12); o=bpy.context.object; o.data.materials.append(blk); bpy.ops.object.shade_smooth(); o.parent=e
    def pane(pts,mat,nm): return mesh(nm,pts,[tuple(range(len(pts)))],mat,e)
    C.win={}
    for sd,x in(('l',1),('r',-1)):
        A=[(-.90,.965),(.205,.965),(.23,1.445),(-.27,1.435)]; B_=[(.265,.965),(1.18,.975),(1.40,1.05),(1.00,1.435),(.29,1.445)]; C.win[sd]=pane([(x*gx(z),y,z) for y,z in A],G,'win'); C.win[sd+'r']=pane([(x*gx(z),y,z) for y,z in B_],G,'win')
        for S_ in(A,B_): S2=S_+[S_[0]]; tube([(x*(gx(z)+.003),y,z) for y,z in S2],.011,blk,e,120)
    n=14; v=[]; 
    for j in range(8):
        u=j/7
        for i in range(n): a=2*i/(n-1)-1; w=(gx(.95)-.03)*(1-u)+(rx(0)-.02)*u; v.append((a*w,-1.05+.77*u-.10*(1-a*a)*(1-.3*u),.945+(ZT-.945)*u+.03*u*(1-a*a)))
    q=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(7) for i in range(n-1)]; C.ws=mesh('ws',v,q,G,e,True); v=[(a*(.62+.14*(1-u)),1.74-.72*u,1.02+(ZT-1.02)*u+.03*(1-a*a)*u) for u in np.linspace(0,1,6) for a in np.linspace(-1,1,n)]; mesh('rw',v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(5) for i in range(n-1)],G,e,True)
    # seams, handles, lamps, bumpers, mirrors
    for x in(-1,1):
        for y in(-.96,.235,1.02): tube([(x*(hullx(y,z)+.0005),y+(.10*max(0,.62-z) if y>1 else 0),z) for z in np.linspace(.31,.945,24)],.0045,blk,e,40)
        tube([(x*(hullx(y,.31)+.001),y,.31) for y in np.linspace(-.96,1.02,30)],.0045,blk,e,60); tube([(x*(hullx(y,.60)+.004),y,.60) for y in np.linspace(-.93,1.0,30)],.012,blk,e,60)
        for y in(.09,.90): soft_((x*(hullx(y,.84)+.016),y,.84),(.028,.17,.030),chrm,e,.010)
        g=soft_((x*1.0,-.66,1.03),(.20,.10,.135),paint_,e,.045); box((x*1.0,-.608,1.03),(.16,.006,.10),chrm,e); tube([(x*.84,-.68,.96),(x*.94,-.66,1.0)],.018,blk,e)
        hl=flat('hl',(1,.97,.9),.1,em=7); tl=flat('tl',(.55,.006,.006),.2,em=2.6,emc=(1,.02,.01),coat=1); C.hl,C.tl=hl,tl
        o=soft_((x*.60,-2.135,.655),(.34,.16,.095),blk,e,.04,(0,0,x*16)); soft_((x*.60,-2.165,.655),(.27,.13,.055),hl,e,.025,(0,0,x*16)); soft_((x*.60,2.215,.86),(.36,.14,.12),tl,e,.035,(0,0,-x*14))
    soft_((0,-2.23,.47),(1.05,.12,.17),blk,e,.04); [box((0,-2.293,.42+.035*i),(.92,.012,.010),chrm,e) for i in range(4)]; soft_((0,2.26,.45),(1.2,.10,.16),blk,e,.04); box((0,2.318,.62),(.46,.012,.11),flat('plate',(.75,.76,.74),.5),e,.004)
    if inside:
        box((0,.2,.345),(1.52,2.34,.02),flat('carpet',(.02,.02,.022),1),e)
        for x in(-.38,.38): soft_((x,.10,.44),(.50,.54,.17),fab,e,.06,(6,0,0)); soft_((x,.42,.80),(.48,.15,.64),fab,e,.06,(-15,0,0)); soft_((x,.535,1.20),(.26,.10,.17),fab,e,.04,(-12,0,0)); tube([(x-.05,.50,1.08),(x-.05,.52,1.16)],.007,chrm,e,4); tube([(x+.05,.50,1.08),(x+.05,.52,1.16)],.007,chrm,e,4)
        soft_((0,1.04,.44),(1.40,.46,.17),fab,e,.06,(6,0,0)); soft_((0,1.30,.80),(1.40,.14,.60),fab,e,.06,(-16,0,0))
        soft_((0,-.84,.83),(1.52,.40,.26),trim,e,.07); soft_((0,-.66,.66),(.30,.24,.40),trim,e,.05); soft_((0,-.35,.46),(.22,.85,.22),trim,e,.05); box((0,-.635,.90),(.24,.02,.14),flat('scr',(.03,.12,.20),.1,em=.8),e,.006); box((.38,-.70,1.0),(.34,.16,.07),trim,e,.03); box((.38,-.62,.955),(.28,.012,.08),flat('dial',(.02,.10,.16),.2,em=1.2),e,.004)
        C.sw=w=empty('sw'); w.parent=e; w.location=(.38,-.40,.86); w.rotation_euler=(rad(-64),0,0); bpy.ops.mesh.primitive_torus_add(major_radius=.178,minor_radius=.015,major_segments=60,minor_segments=12); o=bpy.context.object; o.data.materials.append(blk); bpy.ops.object.shade_smooth(); o.parent=w; soft_((0,0,-.012),(.13,.10,.04),trim,w,.018); box((0,0,-.006),(.34,.030,.016),blk,w,.005); box((0,-.08,-.006),(.030,.16,.016),blk,w,.005); cyl((0,0,-.02),(0,0,-.30),.035,blk,w)
        for x in(-1,1):
            C.__dict__['lin'+('l' if x>0 else 'r')]=box((x*.762,.17,.64),(.03,2.28,.60),trim,e,.008); soft_((x*.725,-.05,.70),(.075,.52,.055),fab,e,.02); h=soft_((x*.735,-.42,.82),(.022,.13,.028),chrm,e,.009); sw_=soft_((x*.725,-.20,.735),(.030,.075,.018),blk,e,.006); C.__dict__['h'+('l' if x>0 else 'r')]=h; C.__dict__['b'+('l' if x>0 else 'r')]=sw_
    return C
def window(C,f,u,sd='l'):   # u=1: fully down
    k=1 if sd=='l' else -1; o=C.win[sd]; o.location=(k*.44*.50*u,0,-.50*u); key(o,f)
def pose(C,f,p,pitch=0,roll=0,yaw=0): C.e.rotation_mode='ZYX'; C.e.location=p; C.e.rotation_euler=(rad(pitch),rad(roll),rad(yaw)); key(C.e,f,'location','rotation_euler')   # pitch>0 = nose down
RHZ=REST['pelvis'].to_translation().z
def sit(t,la=None,ra=None,look=(0,0,0),tor=(0,0,0),x=.38,y=.16,z=.575,lean=(0,0,0),feet=-.60,curl=.75,el=None,yaw=0):   # hands and feet given in the car's own coordinates
    o=np.array((x,y,z-RHZ)); L=lambda p:tuple(np.array(p,float)-o); la=la or (x+.165,-.27,.93); ra=ra or (x-.165,-.27,.93)
    P=body((-13+lean[0],lean[1],lean[2]),(4+tor[0],tor[1],tor[2]),(6+look[0],look[1],look[2]),L(la),L(ra),L((x+.13,feet,.45)),L((x-.13,feet+.02,.45)),curl=curl,kn=[tuple(np.array((.22,-3,2.4))),tuple(np.array((-.22,-3,2.4)))],el=el or [(.55,.1,.3+RHZ-.2),(-.55,.1,.3+RHZ-.2)],toes=[(.06,-.8,.35),(-.06,-.8,.35)]); return P,M.Translation(o)
def inrig(C,r=None): (r or hero).parent=C.e
def belt(C,x=.38):   # shoulder belt
    m=flat('belt',(.03,.03,.034),.7); P=[(.80,.27,1.18),(.62,.10,1.10),(.44,-.045,.98),(.30,-.075,.80),(.18,.0,.62),(.14,.10,.50)]; o=mesh('belt',[(a+dx,b,c+dz) for a,b,c in P for dx,dz in((-.018,-.018),(.018,.018))],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)],m,C.e,True,.003); return o
# ---------- water
TEAL=(.010,.085,.095)
def tank(level=1.0,F=0,amp=.02,hole=(-.955,.955,-1.10,1.80),col=(.012,.075,.085),day_=1):   # the river outside, with a dry hole where the cabin is
    x0,x1,y0,y1=hole; e=empty('tank'); m,t,n,p=nodes('river'); o=objtex(t); mp=n.new('ShaderNodeMapping'); t.links.new(o,mp.inputs[0]); no=nse(t,1.7,7,mp.outputs[0],.62); p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=.08; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.7; b.inputs['Distance'].default_value=.12; t.links.new(no,b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal'])
    for f in(-1,F+1): mp.inputs['Location'].default_value=(.35*f/FPS,.6*f/FPS,.5*f/FPS); mp.inputs['Location'].keyframe_insert('default_value',frame=f)
    R_=60; mesh('surf',[(-R_,-R_,0),(R_,-R_,0),(R_,R_,0),(-R_,R_,0),(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,e)
    mu,t,n,p=nodes('under'); sp=n.new('ShaderNodeSeparateXYZ'); t.links.new(objtex(t),sp.inputs[0]); p.inputs['Base Color'].default_value=(.005,.03,.035,1); p.inputs['Roughness'].default_value=.25; c=ramp(t,nse(t,1.6,4,None,.6),[(.3,(.006,.075,.085)),(.75,(.020,.165,.165))]); t.links.new(c,p.inputs['Emission Color']); q=n.new('ShaderNodeMapRange'); q.inputs[1].default_value=-1.1; q.inputs[2].default_value=0; q.inputs[3].default_value=.35*day_; q.inputs[4].default_value=1.9*day_; t.links.new(sp.outputs[2],q.inputs[0]); t.links.new(q.outputs[0],p.inputs['Emission Strength'])
    mesh('walls',[(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0),(x0,y0,-2),(x1,y0,-2),(x1,y1,-2),(x0,y1,-2)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mu,e); fo=flat('line',(.55,.72,.72),.3,em=.25); tube([(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0),(x0,y0,0)],.012,fo,e,200); e.location=(0,0,level); return e
def inner(F,par,x=.745,y0=-1.0,y1=1.28,al=.78):   # water inside the cabin
    m,t,n,p=nodes('inw'); mp=n.new('ShaderNodeMapping'); t.links.new(objtex(t),mp.inputs[0]); p.inputs['Base Color'].default_value=(.018,.115,.12,1); p.inputs['Roughness'].default_value=.05; p.inputs['Alpha'].default_value=al; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.8; b.inputs['Distance'].default_value=.05; t.links.new(nse(t,4.5,6,mp.outputs[0],.6),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal'])
    for f in(-1,F+1): mp.inputs['Location'].default_value=(.3*f/FPS,.5*f/FPS,.9*f/FPS); mp.inputs['Location'].keyframe_insert('default_value',frame=f)
    xs,ys=np.linspace(-x,x,40),np.linspace(y0,y1,60); X,Y=np.meshgrid(xs,ys); o=grid('inw',X,Y,m); o.parent=par; o['n']=1; co=np.stack([X,Y,X*0],-1)
    def mv(t,z,amp=.02): co[...,2]=z+amp*(np.sin(X*5+t*6.1)*np.cos(Y*4-t*4.7)+.5*np.sin(X*11-t*9+Y*7)); o.data.vertices.foreach_set('co',co.ravel()); o.data.update()
    return mv
def deep(D=8,col=TEAL,depth=3.0,bed=-3.2,F=60):   # underwater world: everything fades to green; the bright surface overhead
    world_col(col,1.0); m=bpy.data.materials.new('top'); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); o=n.new('ShaderNodeOutputMaterial'); e=n.new('ShaderNodeEmission'); mp=n.new('ShaderNodeMapping'); t.links.new(objtex(t),mp.inputs[0]); t.links.new(ramp(t,nse(t,1.1,5,mp.outputs[0],.6),[(.40,(.02,.20,.21)),(.55,(.10,.48,.46)),(.68,(.55,.95,.88))]),e.inputs[0]); e.inputs[1].default_value=1.3; t.links.new(e.outputs[0],o.inputs[0])
    for f in(-1,F+1): mp.inputs['Location'].default_value=(.3*f/FPS,.5*f/FPS,.7*f/FPS); mp.inputs['Location'].keyframe_insert('default_value',frame=f)
    top=mesh('top',[(-60,-60,depth),(60,-60,depth),(60,60,depth),(-60,60,depth)],[(0,1,2,3)],m); top.visible_shadow=False
    g=rough('bed',(.05,.055,.04),(.12,.115,.08),.8,1,.8); X,Y=np.meshgrid(np.linspace(-30,30,90),np.linspace(-30,30,90)); b=grid('bed',X,Y,g); z=np.array([[bed+.7*noise.fractal((x*.13,y*.13,3),1,2,5) for x in X[0]] for y in Y[:,0]]); b.data.vertices.foreach_set('co',np.stack([X,Y,z],-1).ravel())
    bpy.ops.object.light_add(type='SUN',rotation=(rad(16),rad(12),0)); l=bpy.context.object.data; l.energy=4.2; l.angle=.25; l.color=(.55,.98,.90); fill(1.7,(66,0,38),(.55,.92,.95))
    haze(m,D*2.2,col,1.0)
    return lambda:[haze(m_,D,col,1.0) for m_ in list(bpy.data.materials) if m_.users and m_.use_nodes and 'Principled BSDF' in m_.node_tree.nodes and not m_.name.startswith(('top','up','red','green','hl','tl','cof')) and m_.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value>.99 and m_.name[:3] not in('las','bro','hai')]
def bubbles(ev,F,size=(.004,.03),seed=3): m=flat('bub',(.55,.85,.85),.08,em=.35,emc=(.35,.8,.8)); bits(ev,F,[m],seed,size,g=-4.5,stretch=0,drag=3.0)
def motes(F,n=160,box_=(4,4,3),c=(0,0,0),seed=2):
    m=flat('mote',(.35,.55,.48),.9,em=.25,emc=(.25,.5,.45)); R=random.Random(seed); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); d=bpy.context.object; d.hide_render=True; d.data.materials.append(m)
    for i in range(n):
        o=bpy.data.objects.new('mo',d.data); s.collection.objects.link(o); q=R.uniform(.002,.007); o.scale=(q,)*3; p=[c[k]+R.uniform(-1,1)*box_[k] for k in range(3)]; v=[R.uniform(-.1,.1) for _ in range(3)]
        for f in(-1,F+1): o.location=[a+b*f/FPS for a,b in zip(p,v)]; key(o,f)
        linear(o)
def jetw(p,d,F,n=260,sp=1.6,size=(.004,.016),seed=6,t0=0,t1=9):   # water spraying in through a gap
    m=flat('spr',(.62,.82,.84),.12,em=.18); R=random.Random(seed); bits([(R.uniform(t0-.4,min(t1,F/FPS)),p,1,.35,tuple(x*sp for x in d),.012) for _ in range(n)],F,[m],seed,size,stretch=1.2)
# ---------- glass that breaks into crumbs
def shatter(C,F,TE,hit_=(-.25,1.18),n=560,out=2.6,seed=4,sd='l'):
    from mathutils.geometry import delaunay_2d_cdt; R=random.Random(seed); A=[(-.90,.965),(.205,.965),(.23,1.445),(-.27,1.435)]; hide([C.win[sd]]); pts=[V(a) for a in A]
    for i in range(4): a,b=V(A[i]),V(A[(i+1)%4]); pts+=[a.lerp(b,(k+R.uniform(-.3,.3))/14) for k in range(1,14)]
    ins=lambda y,z:all((A[(i+1)%4][0]-A[i][0])*(z-A[i][1])-(A[(i+1)%4][1]-A[i][1])*(y-A[i][0])>.003 for i in range(4))
    while len(pts)<n: y,z=(R.gauss(hit_[0],.16),R.gauss(hit_[1],.12)) if R.random()<.45 else (R.uniform(-.9,.23),R.uniform(.97,1.44)); (pts.append(V((y,z))) if ins(y,z) else None)
    v,_,fc,*_=delaunay_2d_cdt(pts,[],[],0,1e-5); g=glass('gls',(.80,.92,.90),.12); w=flat('crack',(.55,.74,.72),.12,em=.10); w.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.42
    for fa in fc:
        q=[v[i] for i in fa]; c=sum(q,V((0,0)))/len(q)
        if not ins(c.x,c.y): continue
        k=.965; loc=V((gx(c.y),c.x,c.y)); me=bpy.data.meshes.new('sh'); me.from_pydata([((gx(a.y)-loc.x),(a.x-c.x)*k,(a.y-c.y)*k) for a in q],[],[tuple(range(len(q)))]); me.materials.append(w); o=bpy.data.objects.new('sh',me); s.collection.objects.link(o); o.parent=C.e; m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.005; o.rotation_mode='QUATERNION'
        d=math.hypot(c.x-hit_[0],c.y-hit_[1]); t0=TE+.05+d*.10+R.uniform(0,.03); f_=exp(-d*2.2); v0=V((out*f_*R.uniform(.5,1.1)+.35,(c.x-hit_[0])*1.6*R.uniform(.5,1.2),(c.y-hit_[1])*1.6+R.uniform(-.2,.7))); ax=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(); wr=R.uniform(4,15)
        for f in range(-1,F+2):
            t=max(0,f/FPS-t0); kk=(1-exp(-1.2*t))/1.2; o.location=loc+v0*kk-V((0,0,4.2*t*t)); o.rotation_quaternion=Q(ax,wr*t); key(o,f,'location','rotation_quaternion')
        o.hide_render=True; o.keyframe_insert('hide_render',frame=-1); o.hide_render=False; o.keyframe_insert('hide_render',frame=int(TE*FPS)+1)
    q=C.win[sd]; q.hide_render=False; q.keyframe_insert('hide_render',frame=-1); q.hide_render=True; q.keyframe_insert('hide_render',frame=int(TE*FPS)+1)
def hammer():   # a small escape tool: orange handle, steel point
    e=empty('ham'); org=flat('org',(.75,.17,.01),.45); st_=flat('stl',(.62,.63,.65),.2,1); soft_((0,0,0),(.026,.030,.15),org,e,.011); soft_((0,0,.085),(.030,.10,.034),blk_(),e,.010); bpy.ops.mesh.primitive_cone_add(radius1=.012,depth=.04,location=(0,-.068,.085),rotation=(pi/2,0,0),vertices=24); o=bpy.context.object; o.data.materials.append(st_); o.parent=e; e.rotation_mode='QUATERNION'; return e
def blk_(): return flat('blk2',(.015,.015,.016),.5)
def hold(o,P,m,f,sd='r',d=(1,0,0),up=(0,0,1),off=.075,par=None):   # put a tool in the fist, its point toward d
    h=P.get('hand_'+sd); w=(m if isinstance(m,M) else M.Translation(m))@h; c=w.to_translation()+w.to_quaternion()@V((0,off,0)); y=-V(d).normalized(); z=(V(up)-y*V(up).dot(y)).normalized(); x=y.cross(z); o.parent=par; o.location=c; o.rotation_quaternion=M((x,y,z)).transposed().to_quaternion(); key(o,f,'location','rotation_quaternion')
def guest(name):   # another person beside the main one
    with bpy.data.libraries.load(B+name) as (a,b): b.objects=a.objects
    for o in b.objects: s.collection.objects.link(o)
    r=[o for o in b.objects if o.type=='ARMATURE'][0]; r.rotation_mode='QUATERNION'; r['R']=1; RESTS[r.name]={b.name:b.matrix_local.copy() for b in r.data.bones}; return r
RESTS={hero.name:REST}
def who(r):
    global REST,EB; use(r); REST=RESTS[r.name]; EB={n:tuple([c for c in r.children if c.name.startswith(n)][0]['e0'] if 'e0' in [c for c in r.children if c.name.startswith(n)][0] else [c for c in r.children if c.name.startswith(n)][0].rotation_euler) for n in('eye_l','eye_r')}
    for n in EB:
        c=[c for c in r.children if c.name.startswith(n)][0]
        if 'e0' not in c: c['e0']=list(EB[n])
def recolor(o,top,legs=None): dress(top,legs,o=o)
def swim(t,ph=0,k=1,look=(-50,0,0)):   # breaststroke, face down along -Z of the body
    a=(t*1.05+ph)%1; r=keys(a,[(0,0),(.35,1),(.65,.55),(1,0)]); kk=keys(a,[(0,0),(.45,1),(.75,.1),(1,0)]); H=TOP
    la=(.10+.52*r,-.12-.20*r*(a>.3),H*(1.13-.42*r)); return body((0,0,0),(-10,0,0),look,la,(-la[0],la[1],la[2]),(.10+.30*kk,.05+.28*kk,ANK+.05+.40*kk),(-.10-.30*kk,.05+.28*kk,ANK+.05+.40*kk),curl=.12,kn=[(1.2,-1.6,.5),(-1.2,-1.6,.5)],toes=[(.4*kk,.5,-.85),(-.4*kk,.5,-.85)])
