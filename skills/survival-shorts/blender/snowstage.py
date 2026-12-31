"""Avalanche country: a steep snowy slope (downhill is -Y), peaks, a rolling powder wall, breaking slabs, trees that snap, the inside of the snow. Used by avalanche.py."""
import bmesh
SKYC=(.62,.76,.94)
def alps(sun=(52,0,-40),e=4.3,f=.8,low=(.60,.76,.95),mid=(.22,.46,.86),top=(.07,.21,.58),ex=-.72):
    c=_t.nodes.new('ShaderNodeTexCoord'); q=_t.nodes.new('ShaderNodeSeparateXYZ'); _t.links.new(c.outputs['Generated'],q.inputs[0]); _t.links.new(ramp(_t,q.outputs[2],[(0,low),(.04,low),(.30,mid),(.8,top)]),BG.inputs[0]); BG.inputs[1].default_value=.80
    bpy.ops.object.light_add(type='SUN',rotation=[rad(a) for a in sun]); l=bpy.context.object; l.data.energy=e; l.data.angle=.012; l.data.color=(1,.95,.87); fill(f,(75,0,30),(.72,.85,1)); s.view_settings.exposure=ex; return l
SL=.56   # how steep
def sz(x,y):   # height of the snow; steep near, easing out far below, a ridge far above
    x,y=np.asarray(x,float),np.asarray(y,float); d=np.maximum(-y-55,0); u=np.maximum(y-150,0); z=SL*y+.5*SL*d*d/(d+70)*1.6-.25*u
    return z+1.5*np.sin(x*.045+.8)*np.sin(y*.038+.4)+.34*np.sin(x*.21+1.1*np.sin(y*.11))*np.sin(y*.17+.7)+.05*np.sin(x*1.1+.8*np.sin(y*.7))*np.sin(y*.9)
def hz(x,y): return float(sz(x,y))
def snowmat(name='snow',c0=(.60,.69,.82),c1=(.83,.87,.93),b=.55,sp=.10):
    m,t,n,p=nodes(name); g=n.new('ShaderNodeNewGeometry').outputs['Position']; t.links.new(ramp(t,nse(t,.35,3,g,.6),[(.3,c0),(.65,c1)]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=.8; q=n.new('ShaderNodeBump'); q.inputs['Strength'].default_value=b; q.inputs['Distance'].default_value=.05; mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,.35,.35); t.links.new(g,mp.inputs[0]); a=n.new('ShaderNodeMath'); t.links.new(nse(t,2.6,4,mp.outputs[0],.6),a.inputs[0]); s2=n.new('ShaderNodeMath'); s2.operation='MULTIPLY'; s2.inputs[1].default_value=sp; t.links.new(nse(t,60,1,g,.7),s2.inputs[0]); t.links.new(s2.outputs[0],a.inputs[1]); t.links.new(a.outputs[0],q.inputs['Height']); t.links.new(q.outputs[0],p.inputs['Normal']); return m
def slope(D=1700,hf=None,W=300,y0=-420,y1=330,name='slope',near=(0,0)):
    hf=hf or sz; m=haze(snowmat(),D,SKYC,.95); a=np.linspace(-1,1,210); X1=near[0]+np.sign(a)*np.abs(a)**2.1*W; lo,hi=near[1]-y0,y1-near[1]; Y1=near[1]+np.where(a<0,-np.abs(a)**2.1*lo,np.abs(a)**2.1*hi); X,Y=np.meshgrid(X1,Y1); o=grid(name,X,Y,m); o.data.vertices.foreach_set('co',np.stack([X,Y,hf(X,Y)],-1).ravel()); o.data.update(); return o
def peaks(up=True,down=True,D=5200,seed=0):   # real-looking rock and snow far away
    m,t,n,p=nodes('rockm'); g=n.new('ShaderNodeNewGeometry'); sp=n.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Normal'],sp.inputs[0]); a=n.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; t.links.new(nse(t,.012,6,g.outputs['Position'],.68),a.inputs[0]); a.inputs[1].default_value=.9; t.links.new(sp.outputs[2],a.inputs[2]); t.links.new(ramp(t,a.outputs[0],[(.0,(.07,.08,.10)),(.76,(.17,.19,.23)),(.84,(.80,.85,.92))]),p.inputs['Base Color']); a.use_clamp=False; a.inputs[1].default_value=.55; p.inputs['Roughness'].default_value=.9; haze(m,D,SKYC,.95)
    def rng(R0,R1,arc,base,H,sd):
        A=np.radians(np.linspace(*arc,300)); r_=np.linspace(R0,R1,90); X=np.outer(r_,np.cos(A)); Y=np.outer(r_,np.sin(A)); u=np.linspace(0,1,90)[:,None]; rg=np.array([[noise.multi_fractal((x*.0011+sd,y*.0011,sd*1.7),.85,2.1,8) for x,y in zip(a_,b_)] for a_,b_ in zip(X,Y)]); rd=np.array([[1-abs(noise.noise((x*.0019+sd,y*.0019,3.1))) for x,y in zip(a_,b_)] for a_,b_ in zip(X,Y)]); Z=base+H*np.sin(pi*np.clip(u*1.05,0,1))**1.1*(.34+.22*rg*rd**1.6+.34*rd**3); o=grid('peak',X,Y,m); o.data.vertices.foreach_set('co',np.stack([X,Y,Z],-1).ravel()); o.data.update(); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
    if down: rng(1100,3000,(178,362),-520,900,1.3+seed)
    if up: rng(620,1900,(-25,205),60,820,4.1+seed)
_pn=[]
def forest(pts,seed=1,sc=(.7,1.2),hf=None,par=None):
    if not _pn: pinemats((.030,.075,.032),.8); haze(PM[1],2600,SKYC,.9); _pn.extend(pine(11,k,1,.40,'sp%d'%k) for k in(1,2,3))
    hf=hf or hz; return plant(_pn,[(x,y,hf(x,y)-.25) for x,y in pts],seed,sc,par)
def flanks(n=60,x0=16,x1=70,y=(-120,90),seed=3): R=random.Random(seed); return forest([(R.choice((-1,1))*(x0+(x1-x0)*R.random()**1.4),R.uniform(*y)) for _ in range(n)],seed)
# ---------- the powder wall
_pf={}
def puffmesh(tone=1.0,soft=False):
    K_=(tone,soft)
    if K_ in _pf: return _pf[K_]
    m=bpy.data.materials.new('puff%.2f'%tone); m.use_nodes=True; t=m.node_tree; n=t.nodes; p=PB(m); g=n.new('ShaderNodeTexCoord').outputs['Object']; t.links.new(ramp(t,nse(t,2.2,3,g,.68),[(.30,tuple(c*tone for c in(.70,.78,.90))),(.62,tuple(c*tone for c in(.90,.92,.96)))]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=1; p.inputs['Specular IOR Level'].default_value=0; p.inputs['Emission Color'].default_value=(.62,.78,1,1); p.inputs['Emission Strength'].default_value=(.10 if soft else .035)*tone
    if soft: lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; a=n.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; t.links.new(nse(t,3.0,3,g,.7),a.inputs[0]); a.inputs[1].default_value=.75; t.links.new(lw.outputs['Facing'],a.inputs[2]); al=ramp(t,a.outputs[0],[(.42,(.42,)*3),(.86,(0,)*3)]); t.links.new(al,p.inputs['Alpha'])
    L_=[]
    for k in range(4):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4 if soft else 6,radius=1); o=bpy.context.object; o.hide_render=True; me=o.data; me.materials.append(m); co=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); cf=lambda c,q,o:math.sqrt(max(0,1-(noise.voronoi((c[0]*q+o,c[1]*q,c[2]*q))[0][0]/.72)**2)); d=np.array([.40*cf(c,1.25,k*7)+.20*cf(c,2.9,k*3+1)+.085*cf(c,6.3,k)+.05*noise.noise((c[0]*13,c[1]*13+k,c[2]*13))-.28 for c in co]); co*=(1+d)[:,None]; me.vertices.foreach_set('co',co.ravel()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); L_.append(me)
    _pf[K_]=L_; return L_
def wall(F,yf,H=16,W=60,n=130,seed=1,X0=0,hf=None,roll=1.0,chunks=60,mist=16,tone=1.0,xmin=-1e9,xmax=1e9,deep_=2.2,cs=(.12,.75)):   # yf(t): where its foot is. Boiling billows that climb, roll over and fall behind
    R=random.Random(seed); hf=hf or hz; S_=puffmesh(tone); lob=lambda x:1.6*sin(x*.11+seed)+1.1*sin(x*.27+2*seed)
    for i in range(n):
        o=bpy.data.objects.new('puff',S_[i%4]); s.collection.objects.link(o); lay_=R.random(); x=X0+R.uniform(-W,W);
        if not xmin<x<xmax: x=clamp(x,xmin,xmax)+R.uniform(-1,1)
        h=lay_**.85; r=H*(.17+.17*h)*R.uniform(.75,1.3); back=H*(.05+deep_*.42*h**1.3+R.uniform(0,.5)*(1-h)); ph=R.uniform(0,6.28); w_=R.uniform(.8,1.5)*roll; e0=R.uniform(0,6); lf=R.uniform(1.4,2.6); u0=R.random()
        for f in range(-1,F+2):
            t=f/FPS; u=(u0+t/lf)%1; g=min(1,u*5)*min(1,(1-u)*5); y=yf(t)+lob(x)+back+H*.35*u; z=hf(x,yf(t)+lob(x)+min(back,6))+H*h*.86*(.9+.10*sin(w_*t*2+ph))+H*.10*u; q=r*(.62+.5*u)*g; o.location=(x+.5*sin(t*w_+ph),y,z); o.rotation_euler=(-w_*t*1.7+e0,.3*sin(t+ph),e0*1.7); o.scale=(q+1e-3,q*1.0+1e-3,q*.92+1e-3); key(o,f,'location','rotation_euler','scale')
        linear(o)
    Q_=puffmesh(1.04,True)
    for i in range(mist):   # the smoky edge: along the foot and off the crest
        o=bpy.data.objects.new('mist',Q_[i%4]); s.collection.objects.link(o); o.visible_shadow=False; x=clamp(X0+R.uniform(-W,W)*.8,xmin,xmax); u0=R.random(); lf=R.uniform(.9,1.6); top=i%3==0; q_=H*R.uniform(.13,.24)
        for f in range(-1,F+2): t=f/FPS; u=(u0+t/lf)%1; y=yf(t)+lob(x); o.location=(x,y+(H*(.10+.42*deep_*.8) if top else .4-.05*H*u),hf(x,y)+(H*(.86+.22*u) if top else .05*H+.07*H*u)); o.rotation_euler=(-t*1.2+i,i,0); k=q_*(.5+.9*u)*min(1,u*5)*min(1,(1-u)*3); o.scale=(k*1.4+1e-3,k+1e-3,k*.8+1e-3); key(o,f,'location','rotation_euler','scale')
        linear(o)
    if chunks:
        C_=blocks()
        for i in range(chunks):
            o=bpy.data.objects.new('chk',R.choice(C_)); s.collection.objects.link(o); x=clamp(X0+R.gauss(0,.5)*W,xmin,xmax); q=R.uniform(*cs)*(H/14)**.5; u0=R.random(); lf=R.uniform(.7,1.2); sp=[R.uniform(-7,7) for _ in range(3)]; lead=R.uniform(.4,3.2)*(H/14)
            for f in range(-1,F+2): t=f/FPS; u=(u0+t/lf)%1; y=yf(t)+lob(x)+1.0-lead*sin(pi*u)*1.0; o.location=(x+.3*sin(i+t),y,hf(x,y)+q*.4+1.3*(H/14)*sin(pi*u)*(.4+.6*((i*7)%5)/4)); o.rotation_euler=[a*t for a in sp]; k=q*min(1,u*9)*min(1,(1-u)*9); o.scale=(k+1e-3,)*3; key(o,f,'location','rotation_euler','scale')
            linear(o)
_bl=[]
def blocks():   # lumps of broken snow, flat faces and crumbled corners
    if _bl: return _bl
    m=bpy.data.materials.get('blockm') or snowmat('blockm',(.58,.68,.83),(.86,.90,.96),.7,.3)
    for k in range(5):
        R=random.Random(k+3); bm=bmesh.new(); [bm.verts.new((V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,.8))).normalized()*R.uniform(.62,.86))) for _ in range(13)]; h=bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.delete(bm,geom=[e for e in h['geom_interior'] if isinstance(e,bmesh.types.BMVert)],context='VERTS'); me=bpy.data.meshes.new('blk'); bm.to_mesh(me); o=bpy.data.objects.new('blk',me); s.collection.objects.link(o); b=o.modifiers.new('b','BEVEL'); b.width=.11; b.segments=3; u=o.modifiers.new('s','SUBSURF'); u.subdivision_type='SIMPLE'; u.levels=u.render_levels=2; bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.modifier_apply(modifier='b'); bpy.ops.object.modifier_apply(modifier='s')
        for q in o.data.vertices: q.co*=1+.16*noise.noise(q.co*1.7+V((k*5,0,0)))+.09*noise.noise(q.co*5.5+V((0,k*3,0)))
        o.data.materials.append(m); o.hide_render=True; bpy.ops.object.shade_smooth(); _bl.append(o.data)
    return _bl
def lump(p,q,rot=(0,0,0),par=None): o=bpy.data.objects.new('lump',blocks()[int(abs(p[0]*7+p[1]*13))%5]); s.collection.objects.link(o); o.location=p; o.scale=(q,)*3 if not hasattr(q,'__len__') else q; o.rotation_euler=rot; o.parent=par; return o
def rubble(c,Rr,n,seed=1,q=(.10,.55),hf=None,keep=lambda x,y:True):   # a debris field: round-cornered blocks frozen together
    R=random.Random(seed); hf=hf or hz
    for _ in range(n):
        x,y=c[0]+R.uniform(-1,1)*Rr[0],c[1]+R.uniform(-1,1)*Rr[1]
        if keep(x,y): k=q[0]+(q[1]-q[0])*R.random()**2.2; lump((x,y,hf(x,y)+k*.10),k,(R.uniform(-.7,.7),R.uniform(-.7,.7),R.uniform(0,6)))
def snowbits(ev,F,seed=5,size=(.01,.05),g=5.5,drag=1.4): bits(ev,F,[bpy.data.materials.get('pow') or flat('pow',(.90,.94,.99),.9,em=.15)],seed,size,g=g,stretch=0,drag=drag)
def spray(F,fn,n=26,size=.5,v=(0,2,.8),life=.8,al=.55,seed=3,col=(.94,.97,1)):   # soft bursts of powder thrown from a moving point
    R=random.Random(seed); Q_=puffmesh(1.04,True)
    for i in range(n):
        o=bpy.data.objects.new('spr',Q_[i%4]); s.collection.objects.link(o); o.visible_shadow=False; t0=i*(F/FPS+life)/n-life; w_=V((R.gauss(0,.5),R.gauss(0,.4),R.uniform(0,.5))); p=V(fn(t0))
        for f in range(-1,F+2): u=(f/FPS-t0)/life; q=size*.42*(.35+1.1*u)*min(1,u*6)*(1-u) if 0<u<1 else 0; o.location=p+(V(v)+w_)*life*max(0,u)*(1-.3*max(0,u)); o.rotation_euler=(i+u,i*2,u); o.scale=(q*1.25+1e-4,q+1e-4,q*.85+1e-4); key(o,f,'location','rotation_euler','scale')
# ---------- things people carry
def pack(col=(.80,.24,.02),r=None):   # small rucksack; follow with stick(PACK,P,m,'spine_03',f)
    e=empty('pack'); c=rough('packm%.2f'%col[0],tuple(a*.7 for a in col),col,14,.8,.5); d=flat('packd',(.03,.035,.045),.7); b=TOP-.17; soft_((0,.235,b-.20),(.30,.17,.46),c,e,.07); soft_((0,.335,b-.28),(.22,.06,.24),c,e,.03); soft_((0,.235,b+.05),(.28,.18,.09),d,e,.04)
    for sx in(-1,1): tube([(sx*.105,.16,b+.02),(sx*.115,.05,b+.075),(sx*.12,-.10,b-.02),(sx*.125,-.145,b-.16),(sx*.14,-.06,b-.33),(sx*.13,.15,b-.38)],.019,d,e,24)
    return e
def shovel():   # avalanche shovel; the blade is at -Z
    e=empty('shv'); al=brushed('shaft_',(.66,.68,.70),.3); rd=flat('blade',(.72,.05,.03),.35,.3); bk=flat('grip',(.03,.03,.035),.6); cyl((0,0,-.42),(0,0,.40),.016,al,e,16); cyl((-.065,0,.41),(.065,0,.41),.018,bk,e,14); X,Y=np.meshgrid(np.linspace(-1,1,13),np.linspace(0,1,13)); v=[(x*.115*(1-.10*y**3),.045*x*x-.01-.02*y,-.42-.27*y) for x,y in zip(X.ravel(),Y.ravel())]; mesh('bld',v,[(13*i+j,13*i+j+1,13*i+14+j,13*i+13+j) for i in range(12) for j in range(12)],rd,e,True,.006); e.rotation_mode='QUATERNION'; return e
def beacon(col=(.86,.30,.02)):   # a transceiver: three red lights and an arrow, no words
    e=empty('bcn'); soft_((0,0,0),(.076,.028,.118),flat('bcnb',col,.4),e,.012); box((0,-.0148,.012),(.056,.003,.062),flat('bcns',(.012,.016,.014),.15),e); g=glow('bcng',(1,.10,.03),5); [box((x,-.0168,.034),(.012,.002,.008),g,e) for x in(-.018,0,.018)]; w_=glow('bcnw',(.75,.95,.85),1.6); mesh('bcna',[(-.012,-.0170,-.008),(.012,-.0170,-.008),(0,-.0170,.018)],[(0,1,2)],w_,e); e.rotation_mode='QUATERNION'; return e
def heli():   # a rescue helicopter, flies toward -Y; about 11 m long
    e=empty('heli'); rd=flat('hred',(.68,.05,.03),.3,coat=1); wh=flat('hwh',(.80,.81,.82),.3,coat=1); gl=flat('hgl',(.02,.035,.05),.06,coat=1); dk=flat('hdk',(.03,.03,.035),.5); O=[lathe([(-3.0,-.1,.10,.10),(-2.8,-.05,.55,.55),(-2.1,.1,.88,.95),(-.6,.2,.98,1.10),(.9,.25,.95,1.05),(1.9,.55,.45,.55),(3.2,.80,.22,.25),(6.6,1.05,.10,.13)],rd),lathe([(-1.6,.95,.10,.10),(-1.2,1.15,.42,.25),(.6,1.2,.45,.28),(1.5,1.05,.12,.12)],wh),wing([(0,6.0,.9,1.1,.06,1),(0,6.7,2.1,.7,.05,1)],rd),wing([(-1.1,5.6,.95,.5,.04,0),(1.1,5.6,.95,.5,.04,0)],wh)]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(0,-2.0,.35),segments=32,ring_count=20); o=bpy.context.object; o.scale=(.80,1.0,.66); o.data.materials.append(gl); bpy.ops.object.shade_smooth(); O.append(o); O+=[cyl((sx*.9,-1.9,-1.35),(sx*.9,1.3,-1.35),.05,dk) for sx in(-1,1)]+[cyl((sx*.55,y,-.7),(sx*.9,y,-1.35),.04,dk) for sx in(-1,1) for y in(-1.1,.6)]+[cyl((0,0,1.3),(0,0,1.75),.09,dk)]
    for o in O: o.parent=e
    r=empty('rot'); r.parent=e; r.location=(0,0,1.75); [box((5.2*cos(a)/2,5.2*sin(a)/2,0),(5.2,.28,.04),dk,r).__setattr__('rotation_euler',(0,0,a)) for a in(0,pi/2,pi,3*pi/2)]; [setattr(q,'location',(2.6*cos(a),2.6*sin(a),0)) for q,a in zip(r.children,(0,pi/2,pi,3*pi/2))]; return e,r
# ---------- inside the snow
def cutface(F=60,W=5,D_=2.6,hole=None,top=lambda x:0,y=0,layers=None,name='cutf',res=(220,130),sd=None,lv=0):   # a wall of snow sawn open, seen from the front (-Y); hole(x,z)->True leaves it open
    m,t,n,p=nodes(name); g=n.new('ShaderNodeNewGeometry').outputs['Position']; sp=n.new('ShaderNodeSeparateXYZ'); t.links.new(g,sp.inputs[0]); a=n.new('ShaderNodeAttribute'); a.attribute_name='dp'; L_=layers or [(0,(.86,.91,.97)),(.12,(.70,.80,.92)),(.55,(.40,.56,.78)),(1,(.16,.29,.52))]; c=ramp(t,a.outputs['Fac'],L_); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.75; t.links.new(c,mx.inputs[6]); t.links.new(ramp(t,nse(t,5.5,8,g,.7),[(.32,(.62,.68,.78)),(.62,(1.08,1.06,1.04))]),mx.inputs[7]); t.links.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.85; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.7; b.inputs['Distance'].default_value=.03; t.links.new(nse(t,11,7,g,.7),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal'])
    nx,nz_=res; a=np.linspace(-1,1,nx); xs=W*np.sign(a)*np.abs(a)**1.9; v=[];dp=[]
    for j in range(nz_):
        u=(j/(nz_-1))**1.5
        for x in xs: z=top(x)-D_*u; v.append((x,y+.03*noise.noise((x*3,z*3,2)),z)); dp.append(u)
    if sd:   # pull the ragged edge of the hole onto its outline
        for i,(x,yy,z) in enumerate(v):
            if abs(x)<1.6 and z>-3.2:
                d=sd(x,z)-lv
                if abs(d)<.022: e=.004; gx,gz=(sd(x+e,z)-lv-d)/e,(sd(x,z+e)-lv-d)/e; L=max(.3,gx*gx+gz*gz); v[i]=(x-gx*d/L*.98,yy,z-gz*d/L*.98)
    q=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nz_-1) for i in range(nx-1) if not(hole and hole((v[j*nx+i][0]+v[j*nx+i+1][0])/2,(v[j*nx+i][2]+v[(j+1)*nx+i][2])/2))]; o=mesh(name,v,q,m,None,True); at=o.data.attributes.new('dp','FLOAT','POINT'); at.data.foreach_set('value',np.array(dp,'f')); return o
def snowtop(y0,y1,W=6,top=lambda x:0,m=None):   # the snow surface behind the cut
    m=m or bpy.data.materials.get('snow') or snowmat(); X,Y=np.meshgrid(np.linspace(-W,W,90),np.linspace(y0,y1,50)); o=grid('stop',X,Y,m); z=np.array([[top(x)+(.05*noise.noise((x*.9,y*.9,4)) if y>y0+.3 else 0) for x in X[0]] for y in Y[:,0]]); o.data.vertices.foreach_set('co',np.stack([X,Y,z],-1).ravel()); o.data.update(); return o
def snowrig(col,legs,hat,packc=None,r=None):   # dressed for winter; returns a function that keeps hat and pack on
    h=winterwear(col,legs,hat,.016,r); k=pack(packc,r) if packc else None
    def on(P,m,f): stick(h,P,m,'head',f); stick(k,P,m,'spine_03',f) if k else None
    return on
class Mould:   # how far a point on the cut lies from the body: lets the snow close around someone like a mould
    def __init__(M_,P,m):
        g=lambda b:m@P.get(b).to_translation(); C=[('pelvis','spine_03',.17),('spine_03','head',.13),('clavicle_l','upperarm_l',.12),('clavicle_r','upperarm_r',.12)]+[x for q in 'lr' for x in(('upperarm_'+q,'lowerarm_'+q,.085),('lowerarm_'+q,'hand_'+q,.075),('thigh_'+q,'calf_'+q,.11),('calf_'+q,'foot_'+q,.085),('foot_'+q,'ball_'+q,.075))]; M_.S=[((g(a).x,g(a).z),(g(b).x,g(b).z),r) for a,b,r in C]; h=g('head'); M_.S.append(((h.x,h.z+.02),(h.x,h.z+.16),.125)); a,b=g('hand_l'),g('hand_r'); M_.S+=[((q.x,q.z),(q.x,q.z),.12) for q in(a,b)]
    def d(M_,x,z):
        o=9
        for (ax,az),(bx,bz),r in M_.S: dx,dz=bx-ax,bz-az; u=clamp(((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz+1e-9)); o=min(o,math.hypot(x-ax-u*dx,z-az-u*dz)-r)
        return o+.022*noise.noise((x*9,z*9,3))
