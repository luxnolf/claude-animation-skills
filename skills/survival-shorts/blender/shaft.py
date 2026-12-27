"""Elevator stage: the cabin (new or 1940s), the shaft, cables, brakes, New York in fog. Used by elevator.py."""
bpy.data.objects['shoes'].data.materials[0]=flat('shoe',(.012,.010,.010),.25,coat=.6)
if BLEND=='office.blend':
    _m=bpy.data.materials['hair']; _p=PB(_m); _l=_p.inputs['Base Color'].links; _h=_m.node_tree.nodes.new('ShaderNodeHueSaturation'); _h.inputs['Value'].default_value=.16; _h.inputs['Saturation'].default_value=.4; _m.node_tree.links.new(_l[0].from_socket,_h.inputs['Color']); _m.node_tree.links.new(_h.outputs[0],_p.inputs['Base Color'])
def world_col(c,k=1): BG.inputs[0].default_value=(*c,1); BG.inputs[1].default_value=k
def objtex(t): return t.nodes.new('ShaderNodeTexCoord').outputs['Object']
def brushed(name,col,ro=.34,dirn=(60,60,1.2),k=.10):
    m,t,n,p=nodes(name); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=dirn; t.links.new(objtex(t),mp.inputs[0]); x=nse(t,1,4,mp.outputs[0]); t.links.new(ramp(t,x,[(.3,tuple(c*(1-k) for c in col)),(.7,tuple(c*(1+k) for c in col))]),p.inputs['Base Color']); t.links.new(ramp(t,x,[(.3,(ro-.08,)*3),(.7,(ro+.10,)*3)]),p.inputs['Roughness']); p.inputs['Metallic'].default_value=.95; return m
def rough(name,c0,c1,sc=1.6,ro=.9,b=.4):
    m,t,n,p=nodes(name); o=objtex(t); x=nse(t,sc,8,o,.65); t.links.new(ramp(t,x,[(.3,c0),(.7,c1)]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=ro; q=n.new('ShaderNodeBump'); q.inputs['Strength'].default_value=b; q.inputs['Distance'].default_value=.02; t.links.new(nse(t,sc*9,5,o),q.inputs['Height']); t.links.new(q.outputs[0],p.inputs['Normal']); return m
def tiles(name,c0,c1,sx=.32,sy=.32,mort=(.02,.02,.02),ro=.3,off=0,gap=.008,plane='xy'):
    m,t,n,p=nodes(name); o=objtex(t); b=n.new('ShaderNodeTexBrick'); b.offset=off; b.inputs['Color1'].default_value=(*c0,1); b.inputs['Color2'].default_value=(*c1,1); b.inputs['Mortar'].default_value=(*mort,1); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=sx; b.inputs['Row Height'].default_value=sy; b.inputs['Mortar Size'].default_value=gap
    if plane!='xy':
        q=n.new('ShaderNodeSeparateXYZ'); t.links.new(o,q.inputs[0]); c=n.new('ShaderNodeCombineXYZ'); a=n.new('ShaderNodeMath'); t.links.new(q.outputs[0],a.inputs[0]); t.links.new(q.outputs[1],a.inputs[1]); t.links.new(a.outputs[0],c.inputs[0]); t.links.new(q.outputs[2],c.inputs[1]); o=c.outputs[0]
    t.links.new(o,b.inputs['Vector']); t.links.new(b.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=ro; return m
def box(p,d,mat,par=None,bev=0,name='box'):
    x,y,z=[a/2 for a in d]; me=bpy.data.meshes.new(name); me.from_pydata([(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.materials.append(mat); o=bpy.data.objects.new(name,me); s.collection.objects.link(o); o.location=p; o.parent=par
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    return o
def cyl(p0,p1,r,mat,par=None,n=16):
    d=V(p1)-V(p0); bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,location=(V(p0)+V(p1))/2,vertices=n); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.data.materials.append(mat); bpy.ops.object.shade_smooth_by_angle(); o.parent=par; return o
def empty(n='e'): e=bpy.data.objects.new(n,None); s.collection.objects.link(e); return e
def lamp(p,e,size,rot=(0,0,0),col=(1,.95,.88),par=None,sy=None,kind='AREA'):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=col
    if kind=='AREA': l.shape='RECTANGLE'; l.size=size; l.size_y=sy or size
    else: l.shadow_soft_size=size
    o=bpy.data.objects.new('l',l); o.location=p; o.rotation_euler=[rad(a) for a in rot]; o.parent=par; s.collection.objects.link(o); o.visible_camera=False; return o
def linear(o):
    for c in curves(o): [setattr(k,'interpolation','LINEAR') for k in c.keyframe_points]
WD,DP,HT=1.15,.85,2.42    # half width, half depth, height
class Cabin: pass
def cabin(old=False,roof=True):
    C=Cabin(); e=C.e=empty('cab'); C.old=old; C.p={}
    if old: wall_=rough('wood',(.10,.040,.015),(.19,.080,.030),2.2,.32,.12); trim=brushed('brass',(.62,.40,.14),.28); fl=tiles('fl',(.32,.27,.20),(.05,.045,.04),.22,.22,ro=.22); ce=flat('ce',(.42,.36,.26),.6); dr=trim
    else: wall_=brushed('steel',(.42,.44,.47),.36,(26,26,.8),.05); trim=brushed('trim',(.74,.75,.77),.20,(1.2,60,60)); fl=tiles('fl',(.060,.065,.075),(.075,.080,.09),.46,.46,(.012,.012,.012),.16); ce=flat('ce',(.40,.41,.43),.5); dr=brushed('door',(.60,.62,.65),.26)
    wd2=rough('panel',(.075,.040,.022),(.135,.075,.042),2.4,.38,.08); dk=flat('dk',(.02,.02,.022),.5,.6); C.m=dict(wall=wall_,trim=trim,dk=dk)
    P=C.p; P['floor']=[box((0,0,-.05),(2*WD+.1,2*DP+.1,.10),fl,e)]; P['ceil']=[box((0,0,HT+.04),(2*WD+.1,2*DP+.1,.08),ce,e)]
    P['back']=[box((0,DP+.03,HT/2),(2*WD+.12,.06,HT),wall_,e)]
    for k in range(4): P['back'].append(box((-WD+.02+(k+.5)*(2*WD-.04)/4,DP-.012,1.60),((2*WD-.04)/4-.03,.03,1.45),wd2 if not old else wall_,e,.006))
    for k in range(4): P['back'].append(box((-WD+.02+(k+.5)*(2*WD-.04)/4,DP-.012,.46),((2*WD-.04)/4-.03,.03,.72),wall_ if not old else wall_,e,.006))
    P['back']+=[cyl((-WD+.12,DP-.10,.95),(WD-.12,DP-.10,.95),.02,trim,e)]+[cyl((x,DP-.10,.95),(x,DP,.95),.012,trim,e) for x in(-.9,0,.9)]+[box((0,DP-.02,.06),(2*WD,.03,.12),dk,e)]
    for sd,x in(('left',-1),('right',1)):
        P[sd]=[box((x*(WD+.03),0,HT/2),(.06,2*DP,HT),wall_,e)]+[box((x*(WD-.012),-DP+.02+(k+.5)*(2*DP-.04)/3,1.60),(.03,(2*DP-.04)/3-.03,1.45),wd2 if not old else wall_,e,.006) for k in range(3)]+[box((x*(WD-.02),0,.06),(.03,2*DP,.12),dk,e),cyl((x*(WD-.10),-DP+.45,.95),(x*(WD-.10),DP-.12,.95),.02,trim,e)]
    # front: posts, header, two leaves with a narrow window each
    P['front']=[box((x*(WD-.13),-DP-.03,HT/2),(.32,.06,HT),wall_,e) for x in(-1,1)]+[box((0,-DP-.03,HT-.14),(2*WD,.06,.28),wall_,e)]; C.leaf=[]
    for x in(-1,1):
        g=empty('leaf'); g.parent=e; C.leaf.append(g); w_=.50; cx=x*w_/2
        if old:
            for q in np.linspace(.03,w_-.03,6): P['front'].append(cyl((x*q,-DP-.03,.02),(x*q,-DP-.03,2.13),.011,trim,g))
            for z in(.06,.75,1.45,2.10): P['front'].append(box((cx,-DP-.03,z),(w_,.02,.03),trim,g))
        else:
            P['front']+=[box((cx-.17,-DP-.03,1.07),(.15,.04,2.14),dr,g),box((cx+.17,-DP-.03,1.07),(.15,.04,2.14),dr,g),box((cx,-DP-.03,.40),(.20,.04,.80),dr,g),box((cx,-DP-.03,1.99),(.20,.04,.30),dr,g)]
    # buttons
    if not old:
        P['front'].append(box((WD-.13,-DP+.012,1.25),(.17,.025,.80),trim,e,.008)); on=flat('on',(1,.72,.25),.4,em=5); of=flat('of',(.80,.82,.85),.25,.6)
        for i in range(14): bpy.ops.mesh.primitive_cylinder_add(radius=.019,depth=.016,location=(WD-.165+.07*(i%2),-DP+.03,.95+.085*(i//2)),rotation=(pi/2,0,0)); o=bpy.context.object; o.data.materials.append(on if i==9 else of); o.parent=e; P['front'].append(o)
    else:
        P['right']+=[box((WD-.05,-DP+.32,1.10),(.07,.20,.34),trim,e,.02),cyl((WD-.10,-DP+.32,1.10),(WD-.20,-DP+.40,1.24),.014,trim,e)]
    X0=box((0,0,HT+.085),(2*WD+.1,2*DP+.1,.01),rough('roof',(.085,.09,.095),(.17,.172,.175),2.2,.7,.2),e)
    # lights
    C.em=flat('lum',(1,.96,.90) if not old else (1,.72,.38),.5,em=7); C.lights=[]
    for x in((-.55,.55) if not old else (0,)):
        P['ceil'].append(box((x,0,HT-.012),(.62,.62,.03),C.em,e,.01) if not old else box((x,0,HT-.03),(.42,.42,.07),C.em,e,.03)); C.lights.append(lamp((x,0,HT-.05),34 if not old else 48,.6,col=(1,.95,.88) if not old else (1,.72,.42),par=e))
    # outside: roof frame, hitch, side guides, floor frame
    X=P['out']=[X0]; st=C.st=rough('girder',(.05,.055,.06),(.11,.11,.115),3,.55,.15); red=flat('redoxide',(.22,.045,.025),.6)
    X+=[box((0,0,HT+.40),(2*WD+.55,.20,.26),red,e,.01),box((0,0,HT+.56),(.80,.42,.07),st,e,.01),box((0,0,-.22),(2*WD+.55,.22,.24),red,e,.01)]
    for x in(-1,1): X+=[box((x*(WD+.20),0,HT/2),(.10,.24,HT+1.05),red,e,.01),box((x*(WD+.30),0,HT+.62),(.20,.22,.24),st,e,.02),box((x*(WD+.30),0,-.28),(.20,.22,.24),st,e,.02)]
    for y in(-.5,.5): X.append(box((0,y,-.16),(2*WD+.1,.10,.14),st,e)); X.append(box((0,y,HT+.12),(2*WD+.1,.06,.08),st,e))
    X+=[box((.62,.35,HT+.22),(.42,.30,.24),flat('jb',(.30,.32,.33),.5,.3),e,.015),box((-.62,-.30,HT+.13),(.5,.5,.05),st,e,.01)]
    return C
def ghost(C,*names):   # unseen by the lens, still there for the light
    for n in names:
        for o in C.p[n]: o.visible_camera=False
def off(C,*names):
    for n in names: hide(C.p[n])
def flick(C,fn,F,base=7):
    for f in range(-1,F+2):
        k=max(0,fn(f/FPS)); q=PB(C.em).inputs['Emission Strength']; q.default_value=base*k+.02; q.keyframe_insert('default_value',frame=f)
        for l in C.lights: l.data.energy=(34 if not C.old else 48)*k; l.data.keyframe_insert('energy',frame=f)
FL=3.6; SX,SY=1.72,1.35
def shaft(n0,n1,old=False,front=True,light=1,lampcol=(1,.80,.50),pit=None):   # a stack of floors around the cabin, all hung from one empty
    e=empty('shaft'); con=tiles('brick',(.13,.058,.040),(.18,.085,.058),.42,.13,(.13,.12,.11),.92,.5,.012,'w') if old else rough('conc',(.15,.155,.16),(.30,.30,.295),1.1,.92,.5); bnd=rough('band',(.10,.10,.10),(.19,.185,.18),2,.9,.4); st=brushed('rail',(.42,.43,.45),.28); dr=brushed('ldoor',(.40,.41,.43),.38) if not old else brushed('ldoorb',(.42,.29,.12),.4); em=flat('sl',lampcol,.5,em=9); red=flat('brk',(.10,.10,.11),.5,.5); O=[]; fr=[]
    def one(i):
        z=i*FL; a=[box((-SX-.1,0,z+FL/2),(.2,2*SY+.4,FL),con,e),box((SX+.1,0,z+FL/2),(.2,2*SY+.4,FL),con,e),box((0,SY+.1,z+FL/2),(2*SX,.2,FL),con,e)]
        a+=[box((0,SY-.03,z),(2*SX,.12,.30),bnd,e),box((-SX+.03,0,z),(.12,2*SY,.30),bnd,e),box((SX-.03,0,z),(.12,2*SY,.30),bnd,e)]
        a+=[box((x*(SX-.10),0,z+FL*.5),(.22,.30,.10),red,e) for x in(-1,1)]
        a+=[box((-.95,SY-.03,z+2.1),(.07,.05,.55),em,e,.01)]; b=[box((0,-SY-.1,z+FL-.5),(2*SX,.2,1.0),con,e),box((-1.2,-SY-.1,z+1.3),(1.05,.2,2.6),con,e),box((1.2,-SY-.1,z+1.3),(1.05,.2,2.6),con,e),box((0,-SY-.12,z+1.3),(1.4,.06,2.6),dr,e)]
        return a,b
    for i in range(n0,n1): a,b=one(i); O+=a; fr+=b
    h=(n1-n0)*FL; zc=(n0+n1)/2*FL
    for x in(-1,1): O+=[box((x*(SX-.13),0,zc),(.03,.13,h),st,e),box((x*(SX-.20),0,zc),(.13,.03,h),st,e)]
    if not front:
        for o in fr: o.visible_camera=False; o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False
    if WIDE and not front:   # the shaft is cut through a solid building: earth-dark wall left and right, a lit cut edge
        wl=rough('mass',(.030,.032,.036),(.055,.058,.064),.7,.95,.4); ed=rough('cutedge',(.16,.165,.17),(.26,.26,.26),1.5,.9,.4)
        for x in(-1,1): O+=[box((x*(SX+.2+7),-SY-.05,zc),(14,.3,h),wl,e),box((x*(SX+.11),-SY-.16,zc),(.18,.12,h),ed,e)]
        O+=[box((x*(SX+.2+7),-SY-.22,i*FL),(14,.06,.22),ed,e) for x in(-1,1) for i in range(n0,n1+1)]
    if pit is not None: O.append(box((0,-3,pit-.1),(2*SX+.4,2*SY+6.4,.2),bnd,e))
    e['x']=1; return e
def glide(e,F,fz,xy=(0,0)):
    for f in range(-1,F+2): e.location=(xy[0],xy[1],fz(f/FPS)); key(e,f)
    linear(e)
def passing(F,v,e=60,gap=3.6,col=(1,.86,.62),y=-DP-.55,z0=0,n=None,acc=0):   # floor lights sweeping up past the door windows
    n=n or int((v*F/FPS+acc*(F/FPS)**2/2+8)/gap)+2
    for i in range(n):
        o=lamp((0,y,0),e,1.2,(90,0,180),col,sy=.5)
        for f in range(-1,F+2): t=f/FPS; o.location=(0,y,z0+3-i*gap+v*t+acc*t*t/2); key(o,f)
        linear(o)
class Cable:
    def __init__(c,r,mat,n=90,k=8,seam=True):
        c.r,c.n,c.k=r,n,k; me=bpy.data.meshes.new('cable'); q=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]; me.from_pydata([(0,0,0)]*(n*k),[],q); uv=me.uv_layers.new(); me.polygons.foreach_set('use_smooth',[True]*len(q)); me.materials.append(mat); c.o=bpy.data.objects.new('cable',me); s.collection.objects.link(c.o)
        a=np.zeros((len(q)*4,2)); 
        for l,(i,j) in enumerate((i,j) for i in range(n-1) for j in range(k)): a[l*4:l*4+4]=[(i,j/k),(i,(j+1)/k),(i+1,(j+1)/k),(i+1,j/k)]
        uv.data.foreach_set('uv',a.ravel())
    def set(c,P):   # any polyline, resampled evenly
        P=np.asarray(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)+1e-9)]; u=np.linspace(0,d[-1],c.n); P=np.stack([np.interp(u,d,P[:,i]) for i in range(3)],1); T_=np.gradient(P,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]+1e-9; up=np.where(np.abs(T_[:,[2]])>.95,np.array([[1.,0,0]]),np.array([[0,0,1.]])); 
        N_=np.zeros_like(P); v=np.cross(T_[0],(0.3,1.,.1)); v/=np.linalg.norm(v)
        for i in range(c.n): v=v-T_[i]*v.dot(T_[i]); v/=np.linalg.norm(v)+1e-9; N_[i]=v
        B_=np.cross(T_,N_); a=np.arange(c.k)*2*pi/c.k; co=P[:,None]+c.r*(np.cos(a)[None,:,None]*N_[:,None]+np.sin(a)[None,:,None]*B_[:,None]); c.o.data.vertices.foreach_set('co',co.ravel()); c.o.data.update()
def wire(L=8):   # twisted steel rope; L = length, for the size of the twist
    m,t,n,p=nodes('wire'); uv=n.new('ShaderNodeTexCoord').outputs['UV']; mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(L*.5,3,1); mp.inputs['Rotation'].default_value=(0,0,0); t.links.new(uv,mp.inputs[0]); sp=n.new('ShaderNodeSeparateXYZ'); t.links.new(uv,sp.inputs[0]); a=n.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; t.links.new(sp.outputs[0],a.inputs[0]); a.inputs[1].default_value=L*.12; b=n.new('ShaderNodeMath'); b.operation='MULTIPLY'; b.inputs[1].default_value=6; t.links.new(sp.outputs[1],b.inputs[0]); t.links.new(b.outputs[0],a.inputs[2]); w_=n.new('ShaderNodeMath'); w_.operation='SINE'; q=n.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=2*pi; t.links.new(a.outputs[0],q.inputs[0]); t.links.new(q.outputs[0],w_.inputs[0])
    t.links.new(ramp(t,w_.outputs[0],[(0,(.05,.05,.055)),(.5,(.36,.37,.39)),(1,(.62,.63,.65))]),p.inputs['Base Color']); p.inputs['Metallic'].default_value=.85; p.inputs['Roughness'].default_value=.36; return m
SPK=None
def sparks(ev,F,size=(.003,.011),st=1.4,drag=0,seed=5): bits(ev,F,[flat('spark',(1,.55,.15),.5,em=45,emc=(1,.50,.12))],seed,size,stretch=st,drag=drag)
def dust(te,F,n=9,size=1.8,col=(.62,.55,.46),al=.5,p=(0,0,0),v0=1.0,up=.8,k=.9):
    for i in range(n):
        o=cloud(i,1,col,k,al); an=6.283*i/n+.4
        for f in range(-1,F+2):
            v=max(0,f/FPS-te); d=v0*(1-exp(-v*2.6)); o.location=(p[0]+d*cos(an)*(.6+.4*sin(i*3.1)),p[1]+d*.7*sin(an),p[2]+.15+up*(1-exp(-v*1.6))*(.4+.6*abs(sin(i*2.2)))); q=size*(.25+1.0*(1-exp(-v*3)))*max(0,1-v*.28) if v>0 else 0; o.scale=(q*(1 if i%2 else -1)+1e-4,q+1e-4,1); key(o,f,'location','scale')
HIP=REST['thigh_l'].to_translation().z; HX=abs(REST['thigh_l'].to_translation().x); ANK=REST['foot_l'].to_translation().z; TOP=REST['head'].to_translation().z
def stand(t,dz=0,la=None,ra=None,look=(0,0,0),tor=(0,0,0),w=.14,curl=.35,el=None,kn=None,x=0,y=0,rz=0,pel=(0,0,0),flat=0,fy=.02):   # feet planted, body lowered by dz
    H=TOP/1.62; la=la or (.33*H,-.04,.86*H); ra=ra or (-.33*H,-.04,.86*H)
    return body(pel,tor,look,la,ra,(w,fy,ANK+dz),(-w,fy,ANK+dz),flat,curl,kn,el,toes=[(.12,-1,-.38),(-.12,-1,-.38)]),M.Translation((x,y,-dz))@M.Rotation(rad(rz),4,'Z')
def floaty(t,look=(-10,0,0),k=1,seed=0,la=None,ra=None):   # nothing under him: arms and knees drift up
    j=lambda a,q=.05:q*nz(t,2.2,a+seed)
    la=la or (.46+j(1),-.34+j(2),1.32+.16*k+j(3)); ra=ra or (-.48+j(4),-.30+j(5),1.26+.2*k+j(6))
    return body((0,0,0),(6+4*nz(t,1.5,7),5*nz(t,1.4,8),6*nz(t,1.3,9)),look,la,ra,(.17+j(10),-.12*k+j(11),ANK+.16*k+j(12)),(-.18+j(13),.16*k+j(14),ANK+.10*k+j(15)),curl=.25,toes=[(.1,-.7,-.75),(-.1,-.6,-.8)])
def lying(t,x=0,y=0,cover=1,look=(0,0,0),rz=90,br=.004):
    la=(.34*(1-cover)+.09*cover,-.02*(1-cover)-.20*cover,.86*(1-cover)+(TOP+.10)*cover); ra=(-.34*(1-cover)-.07*cover,-.02*(1-cover)-.235*cover,.86*(1-cover)+(TOP+.05)*cover)
    P=body((0,0,0),(-1.5+1.2*sin(t*5),0,0),look,la,ra,(.16,.03,ANK),(-.16,.03,ANK),curl=.2,el=[(.62,-.32,TOP-.12),(-.62,-.32,TOP-.12)] if cover>.3 else [(.8,.1,1.1),(-.8,.1,1.1)],kn=[(.2,-2.5,.5),(-.2,-2.5,.5)],toes=[(.2,-.9,-.35),(-.2,-.9,-.35)])
    return P,M.Translation((x,y,.135+br*sin(t*6)))@M.Rotation(rad(rz),4,'Z')@M.Rotation(rad(-90),4,'X')@M.Translation((0,0,-.95))
def twin():   # a 1940s twin-engine bomber, unarmed look, flies toward -Y, 16 m long
    al_=flat('alu',(.055,.062,.050),.45); dk=flat('und',(.05,.055,.05),.5); gl=flat('glass',(.05,.07,.09),.06,coat=1); O=[]
    O+=[lathe([(-7.6,.0,.10,.12),(-7.3,.0,.50,.55),(-6.2,.1,.66,.85),(-4,.2,.70,1.05),(1,.2,.70,1.0),(5,.3,.50,.66),(8.0,.45,.22,.35),(8.4,.45,.08,.1)],al_)]
    O+=[wing([(-10.3,-.6,.55,1.2,.09,0),(-3.0,-1.9,.35,2.7,.26,0),(0,-2.1,.0,3.2,.36,0),(3.0,-1.9,.35,2.7,.26,0),(10.3,-.6,.55,1.2,.09,0)],al_),wing([(-3.4,6.9,.75,1.2,.07,0),(3.4,6.9,.75,1.2,.07,0)],al_)]
    for x in(-3.4,3.4): O.append(wing([(x,7.1,-.4,.8,.05,1),(x,6.6,.5,1.6,.08,1),(x,6.7,1.5,1.4,.08,1),(x,7.1,2.2,.7,.05,1)],al_))
    for x in(-2.9,2.9): o=lathe([(-4.3,.15,.15,.15),(-4.1,.15,.62,.62),(-2.8,.15,.70,.72),(-.6,.15,.55,.6),(1.8,.25,.12,.16)],al_); o.location.x=x; O+=[o,disc((x,-4.4,.15),1.75,prop_mat(.16))]
    for p,sc in(((0,-7.15,.0),(.46,.6,.48)),((0,-4.6,1.05),(.52,1.1,.42)),((0,2.0,1.05),(.42,.55,.4))): bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p,segments=24,ring_count=16); o=bpy.context.object; o.scale=sc; o.data.materials.append(gl); bpy.ops.object.shade_smooth(); O.append(o)
    return group(O)
FOG=(.30,.345,.41)
def winwall(name,col,D,win=(.03,.035,.045),w=2.2,h=3.4):   # stone piers with dark window columns
    m,t,n,p=nodes(name); q=n.new('ShaderNodeSeparateXYZ'); t.links.new(objtex(t),q.inputs[0]); a=n.new('ShaderNodeMath'); t.links.new(q.outputs[0],a.inputs[0]); t.links.new(q.outputs[1],a.inputs[1])
    def band(src,per,duty): u=n.new('ShaderNodeMath'); u.operation='MULTIPLY_ADD'; u.inputs[1].default_value=1/per; u.inputs[2].default_value=100; t.links.new(src,u.inputs[0]); r=n.new('ShaderNodeMath'); r.operation='FRACT'; t.links.new(u.outputs[0],r.inputs[0]); g=n.new('ShaderNodeMath'); g.operation='LESS_THAN'; g.inputs[1].default_value=duty; t.links.new(r.outputs[0],g.inputs[0]); return g.outputs[0]
    k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; t.links.new(band(a.outputs[0],w,.5),k.inputs[0]); t.links.new(band(q.outputs[2],h,.62),k.inputs[1]); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; t.links.new(k.outputs[0],x.inputs[0]); x.inputs[6].default_value=(*col,1); x.inputs[7].default_value=(*win,1); t.links.new(x.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.7; return haze(m,D,FOG,1)
def tower(D):   # stepped limestone skyscraper, 380 m
    e=empty('tower'); m=winwall('lime',(.42,.39,.34),D); st=haze(flat('steel2',(.35,.37,.40),.35,.8),D,FOG,1)
    for w_,d,z0,z1 in((130,60,0,22),(96,54,22,80),(78,48,80,105),(62,42,105,255),(52,36,255,300),(40,30,300,320)): box((0,0,(z0+z1)/2),(w_,d,z1-z0),m,e)
    for x in(-1,1): box((x*20,0,180),(14,47,270),m,e)
    box((0,0,328),(20,20,16),st,e); cyl((0,0,336),(0,0,372),5.5,st,e,24); cyl((0,0,372),(0,0,381),3,st,e,16); return e
def city(D,seed=3,n=150,R0=95,R1=900):
    r=random.Random(seed); M_=[winwall('b%d'%i,c,D,w=2.6+i*.4,h=3.6) for i,c in enumerate(((.30,.20,.15),(.36,.33,.29),(.22,.21,.21),(.33,.27,.20)))]
    for i in range(n):
        a=r.random()*2*pi; q=R0+(R1-R0)*r.random()**.8; h=r.uniform(35,130)*(1.25-.5*q/R1); x,y=round(q*cos(a)/42)*42,round(q*sin(a)/42)*42
        if abs(x)<80 and abs(y)<60: continue
        w_=r.uniform(22,34); mt=r.choice(M_); box((x,y,h/2),(w_,w_,h),mt); box((x,y,h+7),(w_*.6,w_*.6,14),mt)
    box((0,0,-.5),(4000,4000,1),haze(flat('street',(.06,.06,.065),.9),D,FOG,1))

def fogmat(al=.6,col=FOG,i=0):   # a cloud picture turned into plain fog
    m=cloudmat(i,(1,1,1),1.0,al).copy(); t=m.node_tree; n=t.nodes; x=[q for q in n if q.type=='TEX_IMAGE']; mm=[q for q in n if q.type=='MIX'][0]; y=[q for q in x if q.image.name.startswith('a')][0]; t.links.new(y.outputs[0],mm.inputs[6]); mm.inputs[7].default_value=(*[c*al*1.06 for c in col],1); return m
