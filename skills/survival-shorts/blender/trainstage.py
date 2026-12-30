"""Desert rail crossing at sunset: a freight train built from boxes and rings, rails on stones, gates with flashing lamps, mesas, a car that gets hit. Rails run along Y, the road along X, z=0 is the rail top. Used by train_crossing.py."""
DUSK=(.86,.47,.30)
def dusk(sun=(63,0,-48),e=3.6,low=(1.0,.50,.23),mid=(.62,.36,.40),top=(.10,.16,.36),k=.95,f=.9):
    c=_t.nodes.new('ShaderNodeTexCoord'); q=_t.nodes.new('ShaderNodeSeparateXYZ'); _t.links.new(c.outputs['Generated'],q.inputs[0]); _t.links.new(ramp(_t,q.outputs[2],[(0,low),(.05,low),(.20,mid),(.55,top)]),BG.inputs[0]); BG.inputs[1].default_value=k
    bpy.ops.object.light_add(type='SUN',rotation=[rad(a) for a in sun]); l=bpy.context.object.data; l.energy=e; l.angle=.03; l.color=(1,.74,.48); fill(f,(68,0,30),(.80,.82,1))
# ---------- the land
def gd(x,y):   # ground height
    ax,ay=abs(x),abs(y); n_=.06*noise.noise((x*.3,y*.3,0))+.03*noise.noise((x*1.1,y*1.1,4)); D=-.55+n_*2*clamp((ax-3)/3); bal=-.13-.42*clamp((ax-1.75)/1.0); off=max(D,bal) if ax<3 else D; rd=-.55*ss((ax-4)/10); k=ss((ay-3.7)/2.2); return rd*(1-k)+off*k
def desert(H=(26,34),cross=True,D=1500,veg=170,rocks=True,seed=3):
    m,t,n,p=nodes('sand'); g=n.new('ShaderNodeNewGeometry').outputs['Position']; t.links.new(ramp(t,nse(t,.35,9,g,.66),[(.30,(.20,.085,.040)),(.52,(.36,.165,.075)),(.72,(.50,.27,.14))]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=1; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.8; b.inputs['Distance'].default_value=.05; t.links.new(nse(t,6,7,g,.7),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); haze(m,D,DUSK,.9)
    a,b_=H; xs=np.unique(np.r_[np.linspace(-a,-5,40),np.linspace(-5,5,46),np.linspace(5,a,40)]); ys=np.linspace(-b_,b_,130); X,Y=np.meshgrid(xs,ys); f_=gd if cross else (lambda x,y:gd(x,99+y)); Z=np.array([[f_(x,y)-.03 for x in xs] for y in ys]); o=grid('sand',X,Y,m); o.data.vertices.foreach_set('co',np.stack([X,Y,Z],-1).ravel()); o.data.update()
    c=9000; mesh('far',[(-c,-c,-.58),(c,-c,-.58),(c,c,-.58),(-c,c,-.58),(-a,-b_,-.58),(a,-b_,-.58),(a,b_,-.58),(-a,b_,-.58)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    bal=haze(rough('ballast',(.10,.085,.075),(.33,.28,.24),14,1,1),D,DUSK,.9); L=3000
    for y0,y1 in(((-L,-3.8),(3.8,L)) if cross else ((-L,L),)): mesh('bal',[(-2.75,y0,-.60),(-1.7,y0,-.12),(1.7,y0,-.12),(2.75,y0,-.60),(-2.75,y1,-.60),(-1.7,y1,-.12),(1.7,y1,-.12),(2.75,y1,-.60)],[(0,1,5,4),(1,2,6,5),(2,3,7,6)],bal)
    st=haze(flat('rail',(.42,.36,.33),.25,.9),D,DUSK,.9); rs=haze(flat('railr',(.16,.075,.045),.8),D,DUSK,.9); tie=haze(rough('tie',(.055,.036,.026),(.13,.09,.065),5,.95,.6),D,DUSK,.9)
    for x in(-.75,.75): box((x,0,-.018),(.075,2*L,.036),st); box((x,0,-.09),(.05,2*L,.12),rs); box((x,0,-.155),(.15,2*L,.02),rs)
    for sg in(-1,1):
        o=box((0,sg*4.1 if cross else sg*.3,-.155),(2.55,.24,.17),tie); q=o.modifiers.new('a','ARRAY'); q.use_relative_offset=False; q.use_constant_offset=True; q.constant_offset_displace=(0,sg*.60,0); q.count=420
    if rocks:
        R=np.random.default_rng(seed); N=7000; x=R.uniform(-2.6,2.6,N); y=R.uniform(-20,20,N); ok=(np.abs(y)>4.0) if cross else np.ones(N,bool); x,y=x[ok],y[ok]; N=len(x); z=np.where(np.abs(x)<1.7,-.125,-.125-.46*(np.abs(x)-1.7)); r=R.uniform(.022,.055,N); u=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); P=(u[None]*R.uniform(.6,1.3,(N,6,1))+R.uniform(-.3,.3,(N,6,3)))*r[:,None,None]+np.stack([x,y,z],1)[:,None]; T=np.array([(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]); Q_=(T[None]+np.arange(N)[:,None,None]*6).reshape(-1,3); mesh('stones',P.reshape(-1,3),Q_.tolist(),bal)
    if cross: road_(D)
    scrub(veg,H,cross,seed); return m
def road_(D=1500):
    r=haze(rough('asph',(.050,.047,.048),(.120,.105,.095),1.4,.85,.4),D,DUSK,.9); yl=haze(flat('ry',(.60,.36,.03),.6),D,DUSK,.9); wl=haze(flat('rw',(.62,.56,.50),.6),D,DUSK,.9); xs=np.r_[np.linspace(-14,-1.75,16)]; 
    def strip(y0,y1,mt,up,x0=-14,x1=-1.78):
        for sg in(-1,1):
            X=np.linspace(x0,x1,18); v=[(sg*x,y,-.55*ss((abs(x)-4)/10)+up) for x in X for y in(y0,y1)]; mesh('rd',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(17)],mt,None,True); mesh('rdf',[(sg*14,y0,-.55+up),(sg*14,y1,-.55+up),(sg*1500,y1,-.52+up),(sg*1500,y0,-.52+up)],[(0,1,2,3)],mt)
    strip(-3.7,3.7,r,0); [strip(q-.06,q+.06,yl,.006) for q in(-.13,.13)]; [strip(q-.06,q+.06,wl,.006) for q in(-3.3,3.3)]
    for sg in(-1,1): box((sg*5.6,sg*-1.8,.0-.55*ss(1.6/10)+.006),(.45,3.0,.012),wl)
    pn=haze(rough('panel',(.15,.135,.125),(.27,.24,.22),2,.9,.4),D,DUSK,.9)
    for i in range(4):
        y=-2.85+1.9*i; box((0,y,-.02),(1.33,1.86,.05),pn,None,.01); [box((x,y,-.02),(.86,1.86,.05),pn,None,.01) for x in(-1.26,1.26)]
def tuft(R,n,h,sp):
    P=[];q=[]
    for i in range(n):
        a=R.uniform(0,6.28); r=R.random()**.5*sp*.4; l=h*R.uniform(.5,1.1); lean=R.uniform(.2,1.0)*sp/h; w_=.010; x,y=r*cos(a),r*sin(a); tx,ty=x+cos(a)*lean*l*.6,y+sin(a)*lean*l*.6; b=len(P); P+=[(x-w_*sin(a),y+w_*cos(a),0),(x+w_*sin(a),y-w_*cos(a),0),((x+tx)/2+w_*.6*sin(a),(y+ty)/2,l*.62),(tx,ty,l)]; q+=[(b,b+1,b+2),(b,b+2,b+3)]
    me=bpy.data.meshes.new('tuft'); me.from_pydata(P,[],q); return me
def scrub(n,H,cross,seed=3):
    R=random.Random(seed); m,t,nn,p=nodes('scrub'); g=nn.new('ShaderNodeObjectInfo').outputs['Random']; t.links.new(ramp(t,g,[(0,(.10,.085,.035)),(.5,(.20,.15,.065)),(1,(.33,.21,.09))]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=.9; haze(m,1500,DUSK,.9); S=[tuft(R,420,.55,.9) for _ in range(4)]; [q.materials.append(m) for q in S]
    for i in range(n*3):
        far=i>=n; x,y=(R.uniform(-H[0],H[0]),R.uniform(-H[1],H[1])) if not far else (R.gauss(0,110),R.gauss(0,140))
        if abs(x)<4.0 or (cross and abs(y)<6.5): continue
        o=bpy.data.objects.new('sc',R.choice(S)); s.collection.objects.link(o); k=R.uniform(.5,1.5)*(1.3 if far else 1); o.scale=(k,k,k*R.uniform(.7,1.1)); o.location=(x,y,(gd(x,y) if abs(x)<H[0] and abs(y)<H[1] and cross else -.58)-.03); o.rotation_euler=(0,0,R.uniform(0,6))
def saguaro(x,y,h=5,seed=1):
    R=random.Random(seed); m=bpy.data.materials.get('sag') or haze(rough('sag',(.045,.075,.030),(.10,.14,.055),6,.85,.6),1500,DUSK,.9); e=empty('sag'); e.location=(x,y,-.6)
    def limb(P,r): tube(P,r,m,e,24)
    limb([(0,0,0),(.03,0,h*.5),(0,.03,h)],.24)
    for sg in(-1,1): z=h*R.uniform(.35,.6); l=h*R.uniform(.22,.4); a=R.uniform(-.5,.5); limb([(0,0,z),(sg*.55*cos(a),.55*sin(a),z+.02),(sg*.85*cos(a),.85*sin(a),z+.45),(sg*.88*cos(a),.88*sin(a),z+.45+l)],.16)
    for p,r in(((0,.03,h),.24),): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=20,ring_count=12); o=bpy.context.object; o.data.materials.append(m); o.parent=e; bpy.ops.object.shade_smooth()
def mesa(x,y,r,h,seed=1,sq=1.0):
    m=bpy.data.materials.get('mesa')
    if not m:
        m,t,n,p=nodes('mesa'); g=n.new('ShaderNodeNewGeometry').outputs['Position']; mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.004,.004,.075); t.links.new(g,mp.inputs[0]); t.links.new(ramp(t,nse(t,1,7,mp.outputs[0],.6),[(.30,(.20,.060,.030)),(.45,(.42,.15,.070)),(.58,(.26,.085,.045)),(.72,(.55,.25,.13))]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=1; haze(m,3200,DUSK,.9)
    na,rings=90,[(2.3,0),(1.7,.16),(1.25,.36),(1.05,.46),(1.0,.75),(.95,.98),(.90,1.0),(.02,1.02)]; v=[]
    for k,(rr,zz) in enumerate(rings):
        for i in range(na): a=2*pi*i/na; j=1+.34*noise.noise((cos(a)*1.6+seed*7,sin(a)*1.6,0))+.13*noise.noise((cos(a)*6+seed,sin(a)*6,zz*2)); v.append((x+r*rr*j*cos(a),y+r*rr*j*sq*sin(a),-.6+h*zz*(1+.03*noise.noise((a*2,seed,k)))))
    mesh('mesa',v,[(k*na+i,k*na+(i+1)%na,(k+1)*na+(i+1)%na,(k+1)*na+i) for k in range(len(rings)-1) for i in range(na)],m)
def vista(): [mesa(*a) for a in((-420,1150,120,190,1),(330,1500,190,230,2),(-60,2300,260,250,3,.6),(620,900,90,150,4),(-900,700,170,200,5),(1000,-200,170,220,6,1.4),(-1100,-500,200,230,7),(300,-1300,170,210,8),(-350,-1500,220,240,9))]; [saguaro(*a) for a in((-11,19,5.2,1),(13,30,6,2),(-19,44,5.5,3),(24,58,6.5,4),(-14,-22,5.4,5),(15,-31,6,6),(9.5,-14,4.4,7),(-31,8,6,8),(33,-9,5.5,9))]
# ---------- lamps and signs
def halo(par,p,r,col=(1,.86,.60),k=3.0):   # soft glare that always faces the camera
    m=bpy.data.materials.get('halo%s'%str(col)) 
    if not m:
        m=bpy.data.materials.new('halo%s'%str(col)); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); g=n.new('ShaderNodeTexCoord').outputs['Object']; l=n.new('ShaderNodeVectorMath'); l.operation='LENGTH'; t.links.new(g,l.inputs[0]); a=ramp(t,l.outputs['Value'],[(0,(1,)*3),(.10,(.55,)*3),(.35,(.12,)*3),(1,(0,)*3)]); e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=k; tr=n.new('ShaderNodeBsdfTransparent'); mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=k; t.links.new(a,mu.inputs[0]); t.links.new(mu.outputs[0],e.inputs[1]); mx=n.new('ShaderNodeAddShader'); t.links.new(tr.outputs[0],mx.inputs[0]); t.links.new(e.outputs[0],mx.inputs[1]); o=n.new('ShaderNodeOutputMaterial'); t.links.new(mx.outputs[0],o.inputs[0])
    v=[(cos(2*pi*i/40),sin(2*pi*i/40),0) for i in range(40)]; o=mesh('halo',v,[tuple(range(40))],m,par); o.location=p; o.scale=(r,)*3; o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; c=o.constraints.new('TRACK_TO'); c.target=cam; c.track_axis='TRACK_Z'; c.up_axis='UP_Y'; return o
_rl=[]
def redlamps(F,hz=.9,p0=0):   # two materials that blink in turn
    for k in(0,1):
        m=glow('rl%d'%k,(1,.015,.005),6); inp=PB(m).inputs['Emission Strength']; bc=PB(m).inputs['Base Color']; bc.default_value=(.10,.004,.003,1)
        for f in range(-1,F+2): inp.default_value=11 if (int((f/FPS+p0)*2*hz)%2)==k else .15; inp.keyframe_insert('default_value',frame=f)
        _rl.append(m)
    return _rl
def signal(x,y,F,rz=0,arm=1,up=None):   # crossbuck, lamps, gate; the arm reaches along local +X. up: angle by time
    if not _rl: redlamps(F)
    e=empty('sig'); e.location=(x,y,gd(x,y)); e.rotation_euler=(0,0,rad(rz)); al=flat('alu',(.52,.50,.48),.35,.8); bk=flat('sbk',(.012,.012,.013),.6); wh=flat('swh',(.72,.70,.66),.5); rd=flat('srd',(.62,.02,.015),.5)
    cyl((0,0,0),(0,0,4.2),.065,al,e,24); box((0,0,.25),(.55,.5,.5),al,e,.02)
    for a in(45,-45):
        o=box((0,-.10,3.75),(1.35,.02,.22),wh,e,.004); o.rotation_euler=(0,rad(a),0)
    for sg,txt in((1,'RAIL'),(1,'CROSSING')): pass
    box((0,-.09,2.62),(1.05,.07,.09),al,e)
    for i,sx in enumerate((-1,1)):
        bpy.ops.mesh.primitive_cylinder_add(radius=.30,depth=.025,location=(sx*.42,-.13,2.62),rotation=(pi/2,0,0),vertices=40); o=bpy.context.object; o.data.materials.append(bk); o.parent=e
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.155,location=(sx*.42,-.17,2.62),segments=28,ring_count=16); o=bpy.context.object; o.scale=(1,.45,1); o.data.materials.append(_rl[i]); bpy.ops.object.shade_smooth(); o.parent=e
        tube([(sx*.42+.17*cos(a),-.30,2.62+.17*sin(a)) for a in np.linspace(.2,pi-.2,9)],.05,bk,e,20)
    bl=box((0,0,4.32),(.30,.30,.12),bk,e,.05); G=empty('arm'); G.parent=e; G.location=(.22,-.02,1.12); box((-.35,0,0),(.5,.16,.22),al,G,.02)
    if arm:
        for i in range(12): box((.25+.42*i,0,0),(.42,.045,.13),rd if i%2 else wh,G)
        for q in(1.5,3.2,5.0): bpy.ops.mesh.primitive_uv_sphere_add(radius=.06,location=(q,-.02,.12),segments=14,ring_count=8); o=bpy.context.object; o.data.materials.append(_rl[0]); o.parent=G
    return G
def gate(G,f,deg): G.rotation_euler=(0,-rad(deg),0); key(G,f,'rotation_euler')
def text(p,txt,size,mat,par=None,rot=(90,0,0),al='CENTER',depth=.002):
    bpy.ops.object.text_add(location=p,rotation=[rad(a) for a in rot]); o=bpy.context.object; o.data.body=txt; o.data.size=size; o.data.align_x=al; o.data.align_y='CENTER'; o.data.extrude=depth; o.data.offset=size*.012; o.data.materials.append(mat); o.parent=par; return o
def bluesign(x,y,rz=0,k=1):   # made-up number
    e=empty('ens'); e.location=(x,y,gd(x,y)); e.rotation_euler=(0,0,rad(rz)); al=flat('ealu',(.50,.49,.47),.35,.8); bl=flat('eblu',(.012,.060,.36),.38,coat=.3); w_=flat('ewh',(.80,.80,.80),.5); cyl((0,.03,0),(0,.03,1.95),.03,al,e,20); box((0,0,1.62),(.62*k,.012,.46*k),w_,e,.004); box((0,-.008,1.62),(.60*k,.006,.44*k),bl,e,.003)
    for z,tx,sz in((1.765,'REPORT PROBLEM',.052),(1.70,'OR EMERGENCY',.052),(1.615,'1-800-555-0142',.066),(1.515,'CROSSING',.044),(1.455,'000 407 X',.062)): text((0,-.014,1.62+(z-1.62)*k),tx,sz*k,w_,e)
    return e
# ---------- the train: nose at y=0, tail toward +Y
class Train: pass
def wheelset(y,par,mt,r=.50):
    for x in(-.75,.75): cyl((x-.06,y,r),(x+.06,y,r),r,mt,par,36); cyl((x*1.05-.02,y,r),(x*1.05+.02,y,r),.20,mt,par,20)
def loco(par=None,cab=False):
    e=empty('loco'); e.parent=par; mr=rough('mar',(.115,.010,.014),(.165,.018,.022),1.2,.35,.05); PB(mr).inputs['Coat Weight'].default_value=.5; cr=flat('cream',(.66,.55,.36),.4,coat=.4); bk=flat('lbk',(.016,.015,.015),.6); gr=flat('lgr',(.05,.048,.046),.7,.3); st=flat('lst',(.34,.32,.31),.4,.8); gl=flat('lgl',(.015,.02,.028),.06,coat=1); yl=flat('lyl',(.70,.38,.02),.5); W_=1.52; U=empty('underframe'); U.parent=e
    box((0,10.7,1.36),(3.0,20.6,.26),bk,U,.02); box((0,10.7,1.36),(3.04,20.4,.07),cr,U)
    v=[(-1.45,.15,.22),(1.45,.15,.22),(1.45,.45,1.25),(-1.45,.45,1.25),(0,-.35,.24),(0,.18,1.22),(-1.45,.9,.22),(1.45,.9,.22),(1.45,.9,1.25),(-1.45,.9,1.25)]; mesh('plow',v,[(0,4,5,3),(4,1,2,5),(1,7,8,2),(0,3,9,6),(3,5,2,8,9),(0,6,7,1,4)],bk,U)
    for i in range(6): o=box((-1.22+.49*i,.22-.13*(1-abs(-1.22+.49*i)/1.45)+.10,.80),(.13,.02,.62),yl,U); o.rotation_euler=(rad(-17),rad(26 if i<3 else -26),rad(-14 if i<3 else 14))
    box((0,-.25,.98),(.26,.7,.30),st,U,.05); box((0,-.55,.98),(.40,.22,.36),st,U,.06)
    # nose and cab
    N_=[(-1.42,.62,1.48),(1.42,.62,1.48),(1.42,2.7,1.48),(-1.42,2.7,1.48),(-1.22,1.12,2.98),(1.22,1.12,2.98),(1.30,2.7,3.10),(-1.30,2.7,3.10)]; o=mesh('nose',N_,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],mr,e); b=o.modifiers.new('b','BEVEL'); b.width=.12; b.segments=4; bpy.context.view_layer.objects.active=o
    [setattr(box((sx*.62,.80,2.05),(1.42,.03,.20),cr,e),'rotation_euler',(rad(-18),rad(sx*-24),0)) for sx in(-1,1)]; 
    dr=box((0,.90,2.32),(.62,.05,1.20),mr,e,.02); dr.rotation_euler=(rad(-18.5),0,0)
    C_=[(-W_,2.62,1.48),(W_,2.62,1.48),(W_,5.5,1.48),(-W_,5.5,1.48),(-W_,2.62,3.08),(W_,2.62,3.08),(-1.42,3.02,4.18),(1.42,3.02,4.18),(-1.1,3.10,4.52),(1.1,3.10,4.52),(1.1,5.5,4.52),(-1.1,5.5,4.52),(1.42,5.5,4.18),(-1.42,5.5,4.18),(W_,5.5,3.08),(-W_,5.5,3.08)]
    if not cab:
        mesh('cab',C_,[(0,1,5,4),(4,5,7,6),(6,7,9,8),(8,9,10,11),(7,12,10,9),(6,8,11,13),(1,2,14,5),(5,14,12,7),(0,4,15,3),(4,6,13,15),(2,3,15,13,11,10,12,14)],mr,e)
        for sx in(-1,1):
            o=box((sx*.72,2.80,3.62),(1.14,.05,.86),bk,e,.03); o.rotation_euler=(rad(-20),0,0); o=box((sx*.72,2.765,3.62),(1.02,.05,.74),gl,e,.03); o.rotation_euler=(rad(-20),0,0)
            for y in(3.65,4.75): o=box((sx*1.475,y,3.60),(.05,.86,.74),bk,e,.03); o.rotation_euler=(0,rad(-sx*5),0); o=box((sx*1.50,y,3.60),(.05,.76,.64),gl,e,.03); o.rotation_euler=(0,rad(-sx*5),0)
            text((sx*1.60,4.2,2.45),'407',.62,cr,e,(90,0,90*sx))
        box((0,3.02,4.36),(1.5,.10,.26),bk,e,.02); [text((sx*.55,2.96,4.36),'407',.20,flat('nbw',(.8,.75,.62),.5,em=1.2),e) for sx in(-1,1)]
    # long hood
    box((0,12.7,2.93),(1.95,14.4,2.9),mr,e,.06); box((0,17.4,3.75),(3.02,4.2,.95),mr,e,.06); box((0,12.7,1.66),(1.99,14.3,.22),cr,e); [box((sx*.985,12.0,2.72),(.03,10.5,.16),cr,e) for sx in(-1,1)]; [box((sx*1.52,17.4,3.75),(.03,3.8,.70),gr,e) for sx in(-1,1)]
    for i in range(9): [box((sx*.99,6.6+1.15*i,3.55),(.035,.95,.75),gr if i in(1,2,6) else mr,e,.01) for sx in(-1,1)]
    for y in(16.3,17.5,18.7): cyl((0,y,4.2),(0,y,4.48),.62,gr,e,32)
    box((0,9.6,4.48),(.9,1.5,.20),gr,e,.04); box((0,10.6,.72),(2.6,4.6,.80),bk,U,.18)
    for sx in(-1,1):
        tube([(sx*1.46,.75,1.5),(sx*1.46,.75,2.45),(sx*1.46,2.4,2.5)],.022,cr,e,24); tube([(sx*1.46,5.8,2.5),(sx*1.46,12,2.52),(sx*1.46,20.6,2.5),(sx*1.46,20.6,1.5)],.022,cr,e,60); [cyl((sx*1.46,y,1.5),(sx*1.46,y,2.5),.018,cr,e,8) for y in(6,8.4,10.8,13.2,15.6,18)]; [box((sx*1.40,.72,.45+.30*i),(.20,.30,.04),st,U) for i in range(3)]
    for y0 in(3.6,17.6):
        [wheelset(y0+d,U,st,.52) for d in(-1.7,0,1.7)]; [box((sx*1.05,y0,.62),(.14,4.7,.30),gr,U,.05) for sx in(-1,1)]; [box((sx*1.07,y0+d,.52),(.18,.42,.42),bk,U,.05) for sx in(-1,1) for d in(-1.7,0,1.7)]; [cyl((sx*1.10,y0+d,.55),(sx*1.10,y0+d,.98),.11,gr,U,14) for sx in(-1,1) for d in(-.85,.85)]
    hd=glow('hdl',(1,.90,.70),26); 
    for x,y,z,r in() if cab else ((-.16,2.93,4.18,.105),(.16,2.93,4.18,.105),(-1.12,.42,1.52,.115),(1.12,.42,1.52,.115)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=20,ring_count=12); o=bpy.context.object; o.scale=(1,.5,1); o.data.materials.append(hd); o.parent=e; bpy.ops.object.shade_smooth(); cyl((x,y+.02,z),(x,y+.16,z),r*1.25,bk,e,24)
    return e
_wg={}
def wagon(kind):
    if kind in _wg: return _wg[kind]
    c=bpy.data.collections.new('w'+kind); before=set(bpy.data.objects); st=bpy.data.materials.get('wst') or haze(flat('wst',(.20,.17,.15),.5,.7),1600,DUSK,.9); bk=bpy.data.materials.get('wbk') or haze(flat('wbk',(.020,.018,.017),.75),1600,DUSK,.9); col={'a':(.20,.070,.035),'b':(.045,.090,.085),'c':(.30,.22,.12),'d':(.055,.055,.065)}[kind]; m=haze(rough('wg'+kind,tuple(x*.6 for x in col),tuple(x*1.25 for x in col),1.6,.75,.2),1600,DUSK,.9)
    box((0,8,1.10),(2.7,15.2,.22),bk); [box((0,y,.95),(.24,.9,.26),st) for y in(.15,15.85)]
    if kind in 'ab':
        box((0,8,2.85),(2.95,14.8,3.4),m,None,.05); [box((sx*1.49,.9+.92*i,2.85),(.07,.10,3.3),m) for sx in(-1,1) for i in range(16)]; [box((sx*1.53,8,2.8),(.06,2.9,3.1),m,None,.02) for sx in(-1,1)]; box((0,8,4.58),(2.3,14.6,.12),m)
    elif kind=='c':
        v=[(sx*a,y,z) for y,q in((.9,0),(15.1,0)) for a,z in((1.45,2.0),(1.45,4.2),(.8,4.65)) for sx in(-1,1)]; mesh('hop',v,[(0,2,4,5,3,1),(6,7,9,11,10,8),(0,6,8,2),(2,8,10,4),(4,10,11,5),(5,11,9,3),(3,9,7,1),(1,7,6,0)],m); [box((sx*1.46,1.6+1.6*i,3.0),(.06,.12,2.2),m) for sx in(-1,1) for i in range(9)]; [mesh('hp',[(-1.3,y-1.6,2.0),(1.3,y-1.6,2.0),(1.3,y+1.6,2.0),(-1.3,y+1.6,2.0),(-.5,y-.4,.75),(.5,y-.4,.75),(.5,y+.4,.75),(-.5,y+.4,.75)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m) for y in(3.4,8,12.6)]
    else:
        lathe([(1.0,2.75,.1,.1),(1.05,2.75,1.0,1.0),(1.5,2.75,1.42,1.42),(14.5,2.75,1.42,1.42),(14.95,2.75,1.0,1.0),(15.0,2.75,.1,.1)],m,'tank',36); cyl((0,8,4.0),(0,8,4.6),.45,m); [cyl((-1.47,y,2.75),(-1.46,y,2.75),.02,st) for y in(1,)]; [box((0,y,1.6),(2.6,.5,1.0),bk) for y in(2.6,13.4)]
    for y0 in(2.2,13.8): [wheelset(y0+d,None,st,.44) for d in(-.88,.88)]; [box((sx*1.0,y0,.55),(.14,2.6,.34),bk,None,.05) for sx in(-1,1)]
    for o in set(bpy.data.objects)-before: [q.objects.unlink(o) for q in list(o.users_collection)]; c.objects.link(o)
    _wg[kind]=c; return c
def train(n=8,light=1,cab=False,glare=1.0,order='abcadbcabdca'):
    T_=Train(); e=T_.e=empty('train'); T_.loco=loco(e,cab)
    for i in range(n): k=order[i%len(order)]; o=bpy.data.objects.new('wag',None); s.collection.objects.link(o); o.instance_type='COLLECTION'; o.instance_collection=wagon(k); o.parent=e; o.location=(0,21.6+16.2*i,0)
    if light:
        for x,z,en in((0,4.1,9000),(-1.1,1.5,5000),(1.1,1.5,5000)):
            l=bpy.data.lights.new('hl','SPOT'); l.energy=en*light; l.color=(1,.88,.66); l.spot_size=rad(34); l.spot_blend=.8; l.shadow_soft_size=.12; o=bpy.data.objects.new('hl',l); o.location=(x,.1 if z<2 else 2.7,z); o.rotation_euler=(rad(86),0,rad(180)); o.parent=e; s.collection.objects.link(o)
        if glare: T_.h=[halo(e,(0,2.6,4.18),2.0*glare),halo(e,(-1.12,.20,1.52),1.25*glare),halo(e,(1.12,.20,1.52),1.25*glare)]
    return T_
def rail(T_,f,y,j=1): t=f/FPS; T_.e.location=(.012*sin(t*13)*j,y,.010*sin(t*17)*j); T_.e.rotation_euler=(0,rad(.25*sin(t*9))*j,0); key(T_.e,f,'location','rotation_euler')
def sparks(F,src,v=(0,-6,1),n=260,seed=3,size=(.004,.014),par=None):   # from the wheels
    m=glow('spk',(1,.42,.07),14); before=set(bpy.data.objects); R=random.Random(seed); bits([(R.uniform(-.3,F/FPS),src[R.randrange(len(src))],1,1.3,v,.02) for _ in range(n)],F,[m],seed,size,stretch=2.4); N_=[o for o in set(bpy.data.objects)-before]; [setattr(o,'visible_shadow',False) for o in N_]; return N_
# ---------- the hit
def crumple(C,depth=.85,side=1,seed=2):   # push one side of the car in, wrinkle the metal
    inv=C.e.matrix_world.inverted(); bpy.context.view_layer.update()
    for o in list(C.e.children_recursive):
        if o.type!='MESH' or o.parent!=C.e: continue
        me=o.data=o.data.copy(); L_=o.matrix_local.copy(); Li=L_.inverted()
        for v in me.vertices:
            p=L_@v.co; u=clamp((p.x*side+.95)/1.9); k=exp(-((p.y+.1)/1.25)**2); d=depth*k*u*(.75+.35*clamp(p.z/1.2)); n_=noise.noise((p.x*2.6,p.y*2.6+seed,p.z*2.6))*.10*(.3+k)+noise.noise((p.x*7,p.y*7,p.z*7+seed))*.035*(.2+k); p.x-=side*(d+n_); p.z+=n_*.8-.16*k*u*clamp((p.z-.9)/.5); p.y+=n_*.7; v.co=Li@p
        me.update()
    for q in(C.ws,*C.win.values()): q.hide_render=True
def plates(F,TE,c0,vel,n=46,seed=5,col=(.6,.6,.6),slow=1,wheels=2,spread=3.4,glass_=260):   # what comes off
    R=random.Random(seed); M_=[flat('pl1',col,.3,.2,coat=1),flat('pl2',(.02,.02,.022),.5),flat('pl3',(.55,.55,.56),.22,1),flat('pl4',(.10,.10,.11),.7)]; g=flat('plg',(.62,.80,.78),.08,em=.25); O=[]
    for i in range(n+glass_):
        gls=i>=n
        if gls: a=R.uniform(.012,.05); o=mesh('gc',[(-a,-a*.8,0),(a,-a*.6,0),(a*.3,a,0),(-a*.5,a*.7,a*.2)],[(0,1,2,3)],g)
        else:
            a,b=R.uniform(.08,.55),R.uniform(.05,.35); N_=4; v=[(a*(x/N_-.5),b*(y/N_-.5),.10*a*sin(x*1.1+i)+.08*b*cos(y*1.4+i)) for x in range(N_+1) for y in range(N_+1)]; o=mesh('pl',v,[(x*5+y,x*5+y+1,x*5+y+6,x*5+y+5) for x in range(4) for y in range(4)],M_[R.choice((0,0,0,1,1,2,3))],None,True,.006)
        O.append(o)
    for i in range(wheels): bpy.ops.mesh.primitive_torus_add(major_radius=.255,minor_radius=.085,major_segments=40,minor_segments=14); o=bpy.context.object; o.data.materials.append(M_[1]); bpy.ops.object.shade_smooth(); bpy.ops.mesh.primitive_cylinder_add(radius=.20,depth=.09,vertices=28); q=bpy.context.object; q.data.materials.append(M_[2]); q.parent=o; O.append(o)
    for i,o in enumerate(O):
        o.rotation_mode='QUATERNION'; ax=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(); wr=R.uniform(5,20); p0=V(c0)+V((R.uniform(-1.9,1.9),R.uniform(-.7,.7),R.uniform(-.4,.6))); v0=V(vel)*R.uniform(.55,1.25)+V((R.gauss(0,spread),R.gauss(0,1.2),abs(R.gauss(0,spread*.8))+.6)); td=R.uniform(0,.05)
        for f in range(-1,F+2): u=max(0,(f/FPS-TE-td)*slow); q=p0+v0*u-V((0,0,4.9*u*u)); q.z=max(q.z,-.45); o.location=q; o.rotation_quaternion=Q(ax,wr*u); k=1 if f/FPS>=TE else 1e-4; o.scale=(k,k,k); key(o,f,'location','rotation_quaternion','scale')
    return O
def swap(a,b,F,TE):   # whole car before, wreck after
    for C,x,y in((a,False,True),(b,True,False)):
        for o in [q for q in C.e.children_recursive]:
            if o.hide_render and o.type=='MESH' and C is b: continue
            o.hide_render=x; o.keyframe_insert('hide_render',frame=-1); o.hide_render=y; o.keyframe_insert('hide_render',frame=int(TE*FPS)+1); [setattr(k,'interpolation','CONSTANT') for c in curves(o) if c.data_path=='hide_render' for k in c.keyframe_points]
def fan(mat,y0=-1.2,L=34,a=30,z=.03,par=None):   # the area ahead, on the ground
    v=[(0,y0,z)]+[(L*sin(rad(q)),y0-L*cos(rad(q)),z-.45*clamp(L*abs(sin(rad(q)))/8)) for q in np.linspace(-a,a,30)]; o=mesh('fan',v,[(0,i,i+1) for i in range(1,30)],mat,par); o.visible_shadow=False; return o
def veil(name,col,al=.35,e=1.2):   # a see-through colour laid on the ground
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); em=n.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=e; tr=n.new('ShaderNodeBsdfTransparent'); x=n.new('ShaderNodeMixShader'); x.inputs[0].default_value=al; t.links.new(tr.outputs[0],x.inputs[1]); t.links.new(em.outputs[0],x.inputs[2]); o=n.new('ShaderNodeOutputMaterial'); t.links.new(x.outputs[0],o.inputs[0]); return m
def farrow(mat,l=1.0):   # a thick arrow that reads on a phone
    bpy.ops.mesh.primitive_cylinder_add(radius=.075*l,depth=l*.62,location=(0,0,l*.31),vertices=28); a=bpy.context.object; bpy.ops.mesh.primitive_cone_add(radius1=.20*l,depth=l*.40,location=(0,0,l*.80),vertices=36); b=bpy.context.object; a.select_set(True); b.select_set(True); bpy.context.view_layer.objects.active=b; bpy.ops.object.join(); b.data.materials.clear(); b.data.materials.append(mat); bpy.ops.object.shade_smooth_by_angle(); s.cursor.location=(0,0,0); bpy.ops.object.origin_set(type='ORIGIN_CURSOR'); b.rotation_mode='QUATERNION'; b.visible_shadow=False; return b
def std(t,*a,z=None,**kw):   # stand on the ground, wherever it is
    P,m=stand(t,*a,**kw); return P,M.Translation((0,0,(gd(kw.get('x',0),kw.get('y',0)) if z is None else z)+.02))@m
def garrow(mat,L=5,w=1.0):   # an arrow painted on the ground, pointing along +Y of its own axes
    o=mesh('ga',[(-.18*w,0,0),(.18*w,0,0),(.18*w,L*.62,0),(.5*w,L*.62,0),(0,L,0),(-.5*w,L*.62,0),(-.18*w,L*.62,0)],[(0,1,2,6),(5,3,4)],mat); o.visible_shadow=False; return o
def lay(o,f,p,hd,q): o.location=p; o.rotation_euler=(0,0,rad(-hd)); o.scale=(max(q,1e-3),)*3; key(o,f,'location','rotation_euler','scale')   # hd: 0 = +Y, 90 = +X
