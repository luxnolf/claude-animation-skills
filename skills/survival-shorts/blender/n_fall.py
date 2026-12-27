"""New widescreen scenes for the fall chapter: the burned plane, the paper, the storm, the seat, the rainforest, the stream."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'n_pre.py')).read()); BLEND='betty.blend' if SHOT in('seat','seat2','jungle','stream') else 'airman.blend'
exec(rd('air.py')); SH_=rd('shaft.py'); exec(cutout(SH_,'def world_col','WD,DP,HT=')); exec(cutout(SH_,'HIP=REST','def stand(')); P2=rd('plane_fall.py'); exec(cutout(P2,"def water(","if SHOT=='L':")); go=lambda pm,f:put(pm[0],f,pm[1])
def outfit(): dress((.62,.50,.30),(.20,.24,.30))
class Leafy: pass
def leafmesh(name,build,mats):   # triangles from a builder(tri,stick,R)
    v=[]; mt=[]
    def tri(P,mi): P=np.asarray(P,float).reshape(-1,3,3); v.append(P); mt.append(np.full(len(P),mi))
    def stick(a,b,r0,r1,n=7):
        a,b=np.array(a,float),np.array(b,float); d=b-a; d/=np.linalg.norm(d); u=np.cross(d,(0,0,1.)) if abs(d[2])<.9 else np.cross(d,(1.,0,0)); u/=np.linalg.norm(u); w_=np.cross(d,u); an=np.arange(n)*2*pi/n; c=np.cos(an)[:,None]*u+np.sin(an)[:,None]*w_; A=a+c*r0; B_=b+c*r1; tri(np.stack([A,np.roll(A,-1,0),B_],1),0); tri(np.stack([np.roll(A,-1,0),np.roll(B_,-1,0),B_],1),0)
    build(tri,stick); P=np.concatenate(v).reshape(-1,3); n=len(P)//3; me=bpy.data.meshes.new(name); me.vertices.add(len(P)); me.vertices.foreach_set('co',P.ravel()); me.loops.add(len(P)); me.loops.foreach_set('vertex_index',np.arange(len(P))); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(0,len(P),3)); me.update(calc_edges=True)
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index',np.concatenate(mt)); print(name,n,flush=True); return me
def leafmat(name,c):
    m,t,n,p=nodes(name); g=n.new('ShaderNodeObjectInfo').outputs['Random']; gp=n.new('ShaderNodeNewGeometry').outputs['Random Per Island']; a=n.new('ShaderNodeMath'); t.links.new(g,a.inputs[0]); t.links.new(gp,a.inputs[1]); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.0; t.links.new(gp,a.inputs[1]); a.inputs[2].default_value=.15; t.links.new(ramp(t,gp,[(0,tuple(x*.55 for x in c)),(.5,c),(1,(c[0]*1.9,c[1]*1.35,c[2]*1.1))]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=.42; p.inputs['Transmission Weight'].default_value=0; p.inputs['Emission Color'].default_value=(c[0]*1.3,c[1]*1.3,c[2],1); p.inputs['Emission Strength'].default_value=.12; return m
def blade(o,d,up,l,w,R,sag=.35,seg=4):   # one long folded leaf as triangles
    d=d/np.linalg.norm(d); sd=np.cross(d,up); sd/=np.linalg.norm(sd)+1e-9; nn=np.cross(sd,d); u=np.linspace(0,1,seg+1); c=o+np.outer(u*l,d)-np.outer(sag*l*u*u,(0,0,1.)); wd=w*np.sin(pi*np.clip(u*.93+.05,0,1))**.8; L_=c+wd[:,None]*sd+.25*wd[:,None]*nn; R_=c-wd[:,None]*sd+.25*wd[:,None]*nn; T_=[]
    for i in range(seg): T_+=[(c[i],c[i+1],L_[i]),(L_[i],c[i+1],L_[i+1]),(c[i],R_[i],c[i+1]),(R_[i],R_[i+1],c[i+1])]
    return np.array(T_)
def jungle_kit():
    bk=rough('bark2',(.06,.045,.032),(.15,.12,.085),3,.95,.6); lf=leafmat('leaf',(.045,.15,.022)); l2=leafmat('leaf2',(.055,.20,.035)); K=Leafy()
    def tree(seed,H):
        def b(tri,stick):
            R=np.random.default_rng(seed); top=np.array((R.normal(0,.6),R.normal(0,.6),H)); stick((0,0,-.3),top*.6,.26,.20,12); stick(top*.6,top,.20,.10,10)
            for a in np.linspace(0,6.28,6)[:-1]: a+=R.uniform(-.3,.3); q=np.array((cos(a),sin(a),0)); tri([[q*.95+(0,0,-.2),q*.12+(0,0,1.7),np.array((-q[1],q[0],0))*.10+q*.18]],0); tri([[q*.95+(0,0,-.2),np.array((q[1],-q[0],0))*.10+q*.18,q*.12+(0,0,1.7)]],0)
            for i in range(15):
                a=R.uniform(0,6.28); z=H*R.uniform(.62,1); p0=top*(z/H); d=np.array((cos(a),sin(a),R.uniform(.05,.6))); l=R.uniform(1.6,3.4); p1=p0+d*l; stick(p0,p1,.07,.03,6)
                for j in range(5):
                    c=p0+d*l*R.uniform(.45,1.05)+R.normal(0,.45,3)
                    for k_ in range(26): e=R.normal(0,1,3); e[2]*=.55; e/=np.linalg.norm(e); tri(blade(c+e*R.uniform(.05,.55),e+(0,0,.15),(0,0,1.),R.uniform(.30,.52),R.uniform(.07,.12),R,.35,2),1)
        return leafmesh('tree%d'%seed,b,[bk,lf])
    def palm(seed,nf,l,w):
        def b(tri,stick):
            R=np.random.default_rng(seed)
            for i in range(nf):
                a=2*pi*i/nf+R.uniform(-.25,.25); el=R.uniform(.7,1.6); d=np.array((cos(a),sin(a),el)); d/=np.linalg.norm(d); L_=l*R.uniform(.7,1.1); u=np.linspace(0,1,15); P=np.outer(u*L_,d)-np.outer(.62*L_*u*u,(0,0,1.)); [stick(P[k_],P[k_+1],.014*(1-u[k_])+.004,.014*(1-u[k_+1])+.004,5) for k_ in range(14)]; sd=np.array((-sin(a),cos(a),0))
                for k_ in range(2,15):
                    T_=P[k_]-P[k_-1]; T_/=np.linalg.norm(T_)
                    for g in(-1,1): tri(blade(P[k_],T_*.55+sd*g,(0,0,1.),L_*.34*sin(pi*(.12+.80*u[k_])),w,R,.35,3),1)
        return leafmesh('palm%d'%seed,b,[bk,l2])
    def big(seed,nf,l):
        def b(tri,stick):
            R=np.random.default_rng(seed)
            for i in range(nf): a=2*pi*i/nf+R.uniform(-.3,.3); q=np.array((cos(a),sin(a),0)); h=l*R.uniform(.5,1.0); p=q*h*.35+(0,0,h); stick((0,0,0),p,.018,.012,6); tri(blade(p,q+(0,0,.25),(0,0,1.),l*R.uniform(.55,.8),l*R.uniform(.17,.24),R,.55,7),1)
        return leafmesh('big%d'%seed,b,[bk,l2])
    K.trees=[tree(i+1,H) for i,H in enumerate((11,13,9.5))]; K.palms=[palm(11,11,1.7,.030),palm(12,9,1.2,.026)]; K.big=[big(21,8,1.0),big(22,7,.75)]; K.lf=l2; return K
def floor_(fn,n=170,w=26,cols=((.030,.022,.014),(.085,.060,.035))):
    X,Y=np.meshgrid(np.linspace(-1,1,n)*w,np.linspace(-1,1,n)*w); X=np.sign(X)*np.abs(X/w)**1.5*w; Y=np.sign(Y)*np.abs(Y/w)**1.5*w; o=grid('soil',X,Y,rough('soil',*cols,3.5,.95,.9)); Z=np.array([[fn(x,y)+.10*noise.fractal((x*.9,y*.9,3),1,2,5) for x,y in zip(a,b)] for a,b in zip(X,Y)]); o.data.vertices.foreach_set('co',np.stack([X,Y,Z],-1).ravel()); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
def shafts(n=5,seed=2,col=(1,.95,.75)):
    m=bpy.data.materials.new('beam'); m.use_nodes=True; t=m.node_tree; q=t.nodes; q.clear(); o=q.new('ShaderNodeOutputMaterial'); e=q.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=.9; tr=q.new('ShaderNodeBsdfTransparent'); x=q.new('ShaderNodeMixShader'); lw=q.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; r=ramp(t,lw.outputs['Facing'],[(0,(.10,)*3),(.8,(0,)*3)]); t.links.new(r,x.inputs[0]); t.links.new(tr.outputs[0],x.inputs[1]); t.links.new(e.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],o.inputs[0]); R=random.Random(seed)
    for i in range(n): x_,y_=R.uniform(-3.5,3.5),R.uniform(1.2,6); c=cyl((x_,y_,-.5),(x_+2.6,y_+1.0,9),R.uniform(.16,.42),m,None,32); c.visible_shadow=False
# ---------- airline seats, three in a row, facing -Y; cushion top at z=.46
def seats():
    e=empty('seats'); fb=rough('fabric',(.02,.06,.13),(.035,.09,.18),22,.92,.2); gr=flat('shell',(.42,.42,.40),.5); mt=brushed('alu',(.55,.56,.58),.35); hd=rough('head',(.55,.52,.46),(.66,.63,.56),9,.9,.1)
    def b(p,d,m,bev,rx=0): o=box(p,d,m,e,bev); o.modifiers['b'].segments=5; o.rotation_euler=(rad(rx),0,0); [setattr(q,'use_smooth',True) for q in o.data.polygons]; o.modifiers.new('w','WEIGHTED_NORMAL'); return o
    for x in(-.56,0,.56): b((x,.0,.40),(.49,.50,.14),fb,.05,4); b((x,.285,.78),(.48,.13,.76),fb,.055,-12); b((x,.37,1.13),(.36,.10,.20),hd,.045,-12); b((x,.375,.78),(.47,.03,.72),gr,.014,-12)
    for x in(-.84,-.28,.28,.84): b((x,.02,.635),(.055,.42,.05),gr,.02); b((x,.16,.50),(.045,.10,.24),gr,.015)
    for y in(-.17,.17): cyl((-.86,y,.30),(.86,y,.30),.022,mt,e)
    for x in(-.55,.55): [cyl((x,y,.30),(x,y+.05,.02),.018,mt,e) for y in(-.17,.17)]; cyl((x,-.17,.05),(x,.22,.05),.014,mt,e)
    return e
RH_=REST['pelvis'].to_translation().z
def seated(t,x=0,la=None,ra=None,look=(0,0,0),tor=(0,0,0),fl=0,y=.10,z=.56,feet=None):   # in the middle seat; fl lifts the legs in the wind
    o=np.array((x,y,z-RH_)); L=lambda p:tuple(np.array(p,float)-o); la=la or (.24,-.10,.68); ra=ra or (-.24,-.10,.68); a=.05*sin(t*5)*fl; b=.05*sin(t*5.7+1)*fl
    P=body((-12,0,0),tuple(np.array((2,0,0))+tor),look,L((x+la[0],la[1],la[2])),L((x+ra[0],ra[1],ra[2])),L((x+.12+a*.4,-.50-.12*fl+b,.12+.20*fl+a)),L((x-.12+b*.4,-.48-.14*fl+a,.12+.14*fl+b)),curl=.65,kn=[tuple(np.array((.2,-3,2.4))),tuple(np.array((-.2,-3,2.4)))],el=[(.6,.3,.9),(-.6,.3,.9)],toes=[(.06,-.8,-.5),(-.06,-.8,-.5)]); return P,M.Translation(o)
def lapbelt(e): m=flat('web',(.03,.03,.035),.7); c=Cable_(m,[(.235,.10,.50),(.20,-.02,.60),(.08,-.085,.655),(-.08,-.085,.655),(-.20,-.02,.60),(-.235,.10,.50)]); c.parent=e; box((0,-.095,.655),(.055,.014,.040),flat('bkl',(.6,.6,.62),.25,1),e,.004)
def Cable_(m,P,w=.022):
    c=bpy.data.curves.new('b','CURVE'); c.dimensions='3D'; c.extrude=w; c.bevel_depth=.002; sp=c.splines.new('NURBS'); sp.points.add(len(P)-1); [setattr(sp.points[i],'co',(*q,1)) for i,q in enumerate(P)]; sp.use_endpoint_u=True; sp.order_u=4; c.materials.append(m); o=bpy.data.objects.new('b',c); s.collection.objects.link(o); return o
def airliner():   # a 1950s four-engine turboprop, no markings; flies toward -Y, 32 m long
    wh=flat('white',(.62,.64,.66),.28,coat=1); mt=flat('metal',(.42,.43,.45),.3,.8); gl=flat('glass',(.02,.025,.03),.08,coat=1); wn=flat('win',(1,.72,.38),.4,em=2.6); O=[]
    O+=[lathe([(-16,-.1,.1,.1),(-15.6,-.05,.75,.75),(-14.4,.1,1.35,1.40),(-12.5,.2,1.68,1.72),(8,.2,1.70,1.74),(12.5,.65,1.05,1.10),(16,1.1,.25,.35)],wh),wing([(-15,-.9,1.0,2.0,.16,0),(-5,-2.6,.1,4.2,.42,0),(0,-3.0,-.55,5.0,.6,0),(5,-2.6,.1,4.2,.42,0),(15,-.9,1.0,2.0,.16,0)],mt),wing([(-6.4,13.4,1.5,1.4,.10,0),(0,12.4,1.3,2.6,.16,0),(6.4,13.4,1.5,1.4,.10,0)],mt),wing([(0,10.4,1.3,5.0,.16,1),(0,13.4,4.0,2.8,.13,1),(0,14.6,6.2,1.6,.09,1)],wh)]
    for x,z in((-9.6,.55),(-4.9,.12),(4.9,.12),(9.6,.55)): o=lathe([(-5.8,z,.12,.12),(-5.4,z,.50,.52),(-3.6,z,.62,.72),(-.5,z-.05,.45,.55),(1.5,z,.12,.15)],mt); o.location.x=x; O+=[o,disc((x,-5.7,z),2.05,prop_mat(.15))]
    for sx in(-1,1):
        for i in range(20): o=box((sx*1.655,-10.6+.98*i,.62),(.05,.30,.40),wn,None,.02); O.append(o)
    for x in(-.5,.5): o=box((x,-14.75,.72),(.78,.5,.36),gl,None,.08); o.rotation_euler=(rad(-35),0,rad(x*22)); O.append(o)
    return group(O)
def bolt(P0,P1,seed,r=.12,n=26,em=60):
    R=np.random.default_rng(seed); a,b=np.array(P0,float),np.array(P1,float); u=np.linspace(0,1,n)[:,None]; q=np.cumsum(R.normal(0,1,(n,3)),0); q-=u*q[-1]; L_=np.linalg.norm(b-a); P=a+(b-a)*u+q*L_*.022; c=bpy.data.curves.new('bolt','CURVE'); c.dimensions='3D'; c.bevel_depth=r; m=flat('bolt',(.8,.88,1),.5,em=em)
    def add(P,k): sp=c.splines.new('POLY'); sp.points.add(len(P)-1); [(setattr(sp.points[i],'co',(*p,1)),setattr(sp.points[i],'radius',k*(1-.6*i/len(P)))) for i,p in enumerate(P)]
    add(P,1)
    for j in range(6): i=R.integers(3,n-6); d=R.normal(0,1,3)*L_*.018+(b-a)*.028; add(P[i]+np.cumsum(np.vstack([np.zeros(3),d+R.normal(0,1,(9,3))*L_*.010]),0),.45)
    c.materials.append(m); o=bpy.data.objects.new('bolt',c); s.collection.objects.link(o); return o
STORM=(.055,.065,.085)
def stormclouds(n,F,box_,v,size=(16,40),seed=3,tint=(.17,.19,.235),al=.8,avoid=9,zr=1):
    R=random.Random(seed); O=[]
    for i in range(n):
        x,y,z=[R.uniform(-1,1)*b for b in box_]; 
        if math.hypot(x,z)<avoid: x+=avoid*(1 if x>0 else -1)
        o=cloud(i,R.uniform(*size),tint,1.2,al); O.append(o); L=box_[1]*2
        for f in(-1,F+1): t=f/FPS; o.location=(x+v[0]*t,y+v[1]*t,z+v[2]*t); key(o,f)
        linear(o)
    return O
if SHOT=='wreck':   # morning: smoke, snow, a black hull, and the pack that never opened
    night((.05,.065,.10),(.20,.23,.29),(58,0,-40),.9); BG.inputs[1].default_value=1.5; fill(.6,(70,0,0),(.75,.85,1)); hide(HERO); pinemats((.020,.048,.030),.7); P=[pine(15,i+3,1,.6,'w%d'%i) for i in range(3)]; R=random.Random(5); plant(P,[(R.uniform(-40,40),R.uniform(19,46),-.2) for _ in range(70)],3,(.7,1.2)); sn=rough('snow',(.62,.68,.76),(.74,.79,.86),2.5,.8,.5); hills(160,460,50,(.12,.15,.20),700,(.20,.23,.29),1)
    X,Y=np.meshgrid(np.linspace(-60,60,220),np.linspace(-12,70,200)); g=grid('sn',X,Y,sn); Z=np.array([[.55*noise.fractal((x*.10,y*.10,4),1,2,6)+.05*noise.fractal((x*1.1,y*1.1,9),1,2,4) for x in X[0]] for y in Y[:,0]]); Z-=.9*np.exp(-(((X-1.5)/9)**2+((Y-11)/5)**2))+.0; Z*=np.clip((np.hypot(X+.55,Y+.2)-.5)/1.2,0,1); g.data.vertices.foreach_set('co',np.stack([X,Y,Z],-1).ravel()); g.data.polygons.foreach_set('use_smooth',[True]*len(g.data.polygons))
    BP=bomber(); BP.location=(2.5,12.5,.75); BP.rotation_euler=(rad(7),rad(-13),rad(62)); ch=rough('char',(.008,.007,.007),(.045,.038,.034),1.3,.92,.6)
    for o in BP.children:
        if o.type=='MESH' and not o.data.materials[0].name.startswith(('glass','prop')): o.data.materials[0]=ch
        if o.type=='MESH' and o.data.materials[0].name.startswith('prop'): o.hide_render=True
    for a,l in((.4,4.2),(1.6,4.5),(2.7,4.0)): pass
    for i in range(70): a=R.uniform(0,6.28); r=R.uniform(2,11); q=R.uniform(.06,.4); o=box((1+r*cos(a),10+r*.55*sin(a),.05),(q*R.uniform(1,3),q,.03),ch); o.rotation_euler=(R.uniform(-.6,.6),R.uniform(-.6,.6),a)
    SM=[cloud(i,1,(.11,.10,.105),1.2,.75) for i in range(16)]; firelight((3.2,9.4,1.2),900,F,.5); firelight((-1.5,11,1.0),420,F,.4)
    pk=empty('pk'); pk.location=(-.55,-.2,.16); pk.rotation_euler=(rad(-18),rad(6),rad(24)); cv=rough('canv',(.030,.026,.018),(.16,.13,.075),7,.95,.5); b=box((0,0,0),(.42,.30,.20),cv,pk,.07); b.modifiers['b'].segments=5; box((0,-.02,.10),(.30,.05,.03),flat('web',(.10,.09,.06),.9),pk,.008); box((.02,-.05,.118),(.05,.05,.015),brushed('ring',(.5,.5,.5),.35),pk,.004)
    X,Y=np.meshgrid(np.linspace(-1,1,70),np.linspace(-1,1,60)); sl=grid('silk',X,Y,None or rough('silk',(.020,.016,.013),(.62,.58,.50),2.2,.8,.4)); Z=np.array([[.10+.16*abs(noise.fractal((x*2.6,y*2.2,7),1,2,4)) for x in X[0]] for y in Y[:,0]])*np.clip(1.15-np.hypot(X,Y),0,1)**.6; sl.data.vertices.foreach_set('co',np.stack([X*.75+.42,Y*.40+.06,Z],-1).ravel()); sl.data.polygons.foreach_set('use_smooth',[True]*len(sl.data.polygons))
    fk=[(R.uniform(-4,4),R.uniform(-1.6,8),R.uniform(0,4)) for _ in range(170)]; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.007); fo=bpy.context.object; fo.data.materials.append(PM[2]); fo.hide_render=True
    for x,y,z in fk:
        o=bpy.data.objects.new('fk',fo.data); s.collection.objects.link(o)
        for f in(-1,F+1): o.location=(x+.15*f/FPS,y,z-.45*f/FPS); key(o,f)
        linear(o)
    def frame(t,f):
        k=t/T
        for i,o in enumerate(SM): u=((t/6+i/16)%1); o.location=(2.5+6*u*(1+.2*sin(i)),12+sin(i*2)*1.5,1.6+9*u); q=(1.6+6*u)*min(1,u*6)*min(1,(1-u)*2.5); o.scale=(q+1e-4,q+1e-4,1); key(o,f,'location','scale')
        camera(f,(-.75-.25*k,-2.7+.25*k,.72+.42*k),(.05+.45*k,1.2+2.0*k,.42+.35*k),29,-1+2*k,.6,7)
elif SHOT=='certificate':
    hide(HERO); world_col((.30,.36,.45),.10); dk=rough('desk',(.045,.020,.010),(.12,.055,.026),1.8,.42,.25); box((0,0,-.05),(4,3,.1),dk); pp=rough('paper',(.66,.58,.42),(.78,.71,.55),6,.9,.06); ink=flat('ink',(.02,.022,.06),.6); X,Y=np.meshgrid(np.linspace(-.21,.21,40),np.linspace(-.28,.28,50)); g=grid('pap',X,Y,pp); g.data.vertices.foreach_set('co',np.stack([X,Y,.0060+.0007*np.sin(X*9)*np.sin(Y*7)+.006*np.clip(np.abs(X)/.21-.7,0,1)],-1).ravel()); g.rotation_euler=(0,0,rad(-7)); D_=empty('d'); D_.rotation_euler=(0,0,rad(-7)); text('CERTIFICATE',(0,.205,.0075),.045,ink,(0,0,0),.0003,par=D_); box((0,.165,.0072),(.30,.0014,.0006),ink,D_); R=np.random.default_rng(4)
    def scrawl(x0,x1,y,h=.0085,r=.00085):
        c=bpy.data.curves.new('sc','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.materials.append(ink); x=x0
        while x<x1:
            w=R.uniform(.02,.052); u=np.linspace(0,1,max(8,int(w/.0022))); a=np.cumsum(R.uniform(.7,1.5,len(u))); P=[(x+w*q+.0022*sin(b*1.3),y+h*.5*sin(b)*(.55+.9*(i_%5==0)),.0076) for i_,(q,b) in enumerate(zip(u,a))]; sp=c.splines.new('NURBS'); sp.points.add(len(P)-1); [setattr(sp.points[i],'co',(*q,1)) for i,q in enumerate(P)]; sp.use_endpoint_u=True; sp.order_u=3; x+=w+.011
        o=bpy.data.objects.new('sc',c); s.collection.objects.link(o); o.parent=D_
    for i in range(8): scrawl(-.155,.150 if i%4!=3 else .02,.128-.030*i)
    for i,x in enumerate((-.15,.02)): scrawl(x,x+.07,-.205,.018,.0011); box((x+.06,-.222,.0072),(.13,.0010,.0005),ink,D_)
    st=empty('st'); wo=rough('hndl',(.14,.05,.02),(.26,.10,.04),7,.35,.1); lb=lathe([(0,0,.030,.030),(.012,0,.032,.032),(.02,0,.013,.013),(.05,0,.012,.012),(.065,0,.022,.022),(.085,0,.022,.022),(.097,0,.010,.010)],wo); lb.rotation_euler=(rad(90),0,0); lb.parent=st; rd_=flat('sred',(.45,.02,.02),.6); mk=empty('mk'); mk.parent=D_; mk.location=(.105,-.155,.0078); TE=1.75
    for r_ in(.030,.024): bpy.ops.mesh.primitive_torus_add(major_radius=r_,minor_radius=.0011,major_segments=64); o=bpy.context.object; o.data.materials.append(rd_); o.parent=mk; o.scale.z=.3
    sr=[(.017*(1 if i%2==0 else .42)*sin(i*pi/5),.017*(1 if i%2==0 else .42)*cos(i*pi/5),0) for i in range(10)]; me=bpy.data.meshes.new('star'); me.from_pydata(sr,[],[tuple(range(10))[::-1]]); me.materials.append(rd_); o=bpy.data.objects.new('star',me); s.collection.objects.link(o); o.parent=mk
    lamp((-.75,.55,.95),16,.22,(38,0,-128),(1,.78,.50)); lamp((.9,-.6,1.0),5,.6,(45,0,55),(.55,.72,1)); br=brushed('brs',(.6,.42,.16),.3); cyl((-.42,.24,0),(-.42,.24,.055),.034,flat('inkw',(.02,.03,.05),.08,coat=1),None,32); cyl((-.42,.24,.055),(-.42,.24,.068),.036,br,None,32); cyl((.30,.22,.010),(.44,-.02,.012),.0055,flat('pen',(.02,.02,.02),.25,coat=1)); box((-.36,-.12,.012),(.16,.24,.022),rough('book',(.04,.06,.045),(.07,.10,.07),6,.8,.2),None,.004)
    def frame(t,f):
        k=t/T; p=D_.rotation_euler.to_matrix()@V((.105,-.155,.0085)); q=keys(t,[(0,1),(1.15,.75),(TE-.12,.42),(TE,0),(TE+.16,0),(TE+.55,.6),(TE+1.2,1.4)]); st.location=(p.x+.16*max(0,q-.4),p.y-.10*max(0,q-.4),p.z+.16*q); st.rotation_euler=(0,rad(14*max(0,q-.2)),0); key(st,f,'location','rotation_euler')
        mk.scale=(1,1,1) if t>=TE else (1e-4,)*3; key(mk,f,'scale'); camera(f,(.06-.10*k,-.72+.12*k,.62-.08*k),(.0,-.005,0),40,-2+4*k,.10+.35*exp(-max(0,t-TE)*9)*(t>=TE),5)
elif SHOT=='storm':
    hide(HERO); world_col(STORM,1.0); lamp((0,0,60),52000,60,(0,0,0),(.62,.72,1)); fill(.55,(62,0,-30),(.55,.66,.95)); A=airliner(); stormclouds(46,F,(80,95,34),(0,30,0),(26,60)); TB=1.35; bs=[(TB,bolt((14,26,52),(9.6,.4,1.2),3,.13)),(TB+.10,bolt((9.6,.4,1.2),(-6,30,-50),7,.10)),(.35,bolt((-62,90,60),(-48,95,-40),5,.35)),(2.75,bolt((55,100,62),(40,95,-30),11,.4))]
    fl=lamp((14,-8,16),1,14,(35,30,0),(.75,.85,1)); f2=lamp((-30,60,20),1,40,(-60,0,0),(.6,.75,1)); jt=jet((9.6,-.8,.75),7,.8,F,9,2,15,A); jt.hide_render=True; jt.keyframe_insert('hide_render',frame=-1); jt.hide_render=False; jt.keyframe_insert('hide_render',frame=int((TB+.15)*FPS)); firelight((9.6,1.5,2.4),1,F,.8,par=A); pass; 
    for o in A.children:
        if o.name.startswith('cloud') or (o.type=='MESH' and o.animation_data and o is not jt and not o.data.materials[0].name.startswith(('white','metal','win'))): o.hide_render=True; o.keyframe_insert('hide_render',frame=-1); o.hide_render=False; o.keyframe_insert('hide_render',frame=int((TB+.3)*FPS))
    def frame(t,f):
        k=t/T; u=max(0,t-TB); g=lambda t0:(exp(-(t-t0)*13)+.7*exp(-abs(t-t0-.16)*26))*(t>=t0)
        for t0,o in bs: o.hide_render=not(t0<=t<t0+.09 or t0+.14<=t<t0+.21); o.keyframe_insert('hide_render',frame=f)
        fl.data.energy=60000*g(TB)+1; fl.data.keyframe_insert('energy',frame=f); f2.data.energy=220000*(g(.35)+g(2.75))+1; f2.data.keyframe_insert('energy',frame=f)
        A.location=(1.2*nz(t,1.6,2)-1.5*ss(u/2),0,1.6*nz(t,1.3,3)-3.2*ss(u/2.4)); A.rotation_euler=(rad(-2+3*nz(t,1.7,4)+7*ss(u/2)),rad(6*nz(t,1.4,5)+16*ss(u/1.9)),rad(2*nz(t,1.1,6))); key(A,f,'location','rotation_euler'); a=rad(38-16*k); D_=44-5*k; camera(f,(D_*sin(a),-D_*cos(a),5.5-9*k),(1.0,0,-.3-1.5*ss(u/2.4)),35,-6+9*k,3+22*g(TB),11)
elif SHOT in('seat','seat2'):
    outfit(); world_col((.17,.20,.25),1.0); l=day.__globals__; lamp((-3,-4,6),900,3,(38,0,-35),(.80,.88,1)); lamp((3.5,3.0,2.0),260,2,(-70,0,140),(.65,.78,1)); fill(.45,(80,0,10),(.7,.8,1)); S_=seats(); lapbelt(S_); hero.parent=S_; flutter(F,.03,v=12); streaks(F,46,46,(3.6,3.6,5),r=.0026,al=.32); O=[]; R=random.Random(4)
    for i in range(26): o=cloud(i,1,(.30,.34,.41),1.15,.8); O.append((o,R.uniform(-55,55),R.uniform(8,70),R.uniform(0,120),R.uniform(18,38)))
    def frame(t,f):
        k=t/T
        for o,x,y,z,q in O: z_=(z+42*t)%120-60; o.location=(x,y,z_); w=q*min(1,(60-abs(z_))/14); o.scale=(w+1e-4,w+1e-4,1); key(o,f,'location','scale')
        a=t*6; S_.rotation_mode='QUATERNION'; q=Q((0,0,1),rad(-28+30*t if SHOT=='seat' else 10+7*sin(t)))@Q((1,0,0),rad(-20+11*sin(t*1.5)))@Q((0,1,0),rad(12*sin(t*1.9)+(8 if SHOT=='seat' else 0))); S_.rotation_quaternion=q; S_.location=-(q@V((0,0,.62))); key(S_,f,'location','rotation_quaternion')
        g=.03*sin(t*21); go(seated(t,0,(.285,-.13,.685),(-.285,-.13,.685),(-8+7*sin(t*2.2)+(10 if SHOT=='seat2' else 0),0,12*sin(t*1.7)),(4*sin(t*3),0,0),1),f); b=max(blink(t,.7,2.1,3.2),.12); scared(f,.95,.38+.15*nz(t,6,1),b); eyes(f,.12*sin(t*2.4),.05)
        camera(f,(1.0-1.6*k,-4.6+.4*k,.55-1.0*k),(0,0,.02),47,-9+16*k,2.0,5) if SHOT=='seat' else camera(f,(-.62+.35*k,-1.95+.22*k,.38),(.0,-.02,.36),40,6-9*k,2.4,3.2)
elif SHOT=='jungle':   # the row of seats on the forest floor, light coming through
    outfit(); world_col((.30,.42,.30),.55); bpy.ops.object.light_add(type='SUN',rotation=(rad(18),rad(-28),0)); l=bpy.context.object.data; l.energy=5.0; l.angle=.03; l.color=(1,.93,.72); fill(.9,(68,0,8),(.78,.95,.80)); K=jungle_kit(); fn=lambda x,y:.35*noise.fractal((x*.12,y*.12,1.5),1,2,4)*min(1,math.hypot(x,y)/3); floor_(fn); R=random.Random(6)
    plant(K.trees,[(R.uniform(-15,15),R.uniform(3.4,20),-.1) for _ in range(34)]+[(-2.9,2.5,0),(3.3,2.9,0)],3,(.85,1.3)); plant(K.palms,[(R.uniform(-9,9),R.uniform(1.4,11),fn(0,3)) for _ in range(46)]+[(-1.75,.3,0),(1.9,.6,0),(-1.4,1.4,0)],4,(.75,1.35)); plant(K.big,[(R.uniform(-7,7),R.uniform(1.2,8),0) for _ in range(34)]+[(1.45,-.55,-.02),(-1.55,-.75,-.02),(-1.05,-2.55,-.18),(1.25,-2.9,-.2)],5,(.6,1.1)); shafts(6)
    S_=seats(); lapbelt(S_); hero.parent=S_; S_.rotation_euler=(rad(-13),rad(7),rad(12)); S_.location=(0,0,.02); lm=K.lf; bpy.ops.mesh.primitive_plane_add(size=1); lp=bpy.context.object; lp.scale=(1,1,1); lp.data.materials.append(lm); lp.hide_render=True; LV=[(R.uniform(-2.6,2.6),R.uniform(-1.6,3),R.uniform(.2,4.2),R.uniform(.05,.11),R.uniform(0,6)) for _ in range(46)]; OB=[]
    for x,y,z,q,p in LV: o=bpy.data.objects.new('lv',lp.data); s.collection.objects.link(o); o.scale=(q*.45,q,1); OB.append(o)
    def frame(t,f):
        k=t/T
        for o,(x,y,z,q,p) in zip(OB,LV): h=max(.05,z-.75*t); o.location=(x+.16*sin(t*2.6+p)*(h>.05),y+.10*cos(t*2.1+p)*(h>.05),h); o.rotation_euler=(.8*sin(t*2.6+p)*(h>.05),.6*cos(t*2.2+p)*(h>.05),p+t*(h>.05)); key(o,f,'location','rotation_euler')
        w=ss((t-.85)/.6); u=ss((t-1.7)/.8); go(seated(t,0,(.27,-.08,.67),(-.27,-.12,.68),(24-14*w-26*u,0,-14+12*w+16*u*sin((t-1.7)*1.3)),(8-7*w+.8*sin(t*3.4),0,0),0),f); b=max(1-ss((t-.75)/.4)*1.0,blink(t,1.35,2.6)); face(0,{'eye-left-closure':b,'eye-right-closure':b,'eyebrows-left-inner-up':.75,'eyebrows-right-inner-up':.75,'mouth-open':.12+.22*u,'mouth-depression-retraction':.15},f); eyes(f,0,-.12*u); camera(f,(-1.2+.65*k,-3.5+.55*k,.72+.12*k),(.03,0,.74),36,-2+3*k,.6,4)
elif SHOT=='stream':   # she follows the water
    outfit(); world_col((.32,.45,.32),.60); bpy.ops.object.light_add(type='SUN',rotation=(rad(20),rad(-24),0)); l=bpy.context.object.data; l.energy=7.5; l.angle=.03; l.color=(1,.93,.72); fill(1.7,(66,0,-10),(.78,.95,.80)); K=jungle_kit(); cx=lambda y:.9*sin(y*.22)-.0; fn=lambda x,y:-.42+1.35*(1-exp(-((x-cx(y))/2.3)**2))+.0; floor_(fn,200,24,((.05,.040,.026),(.13,.10,.065))); wt=water((.030,.050,.028),R_=6,n=160,wave=.30); R=random.Random(8)
    def side(lo,hi): x=R.choice((-1,1))*R.uniform(lo,hi); return x
    def spots(n,lo,hi,y0,y1): out=[]; [out.append((cx(y)+x,y,fn(cx(y)+x,y)-.05)) for x,y in [(side(lo,hi),R.uniform(y0,y1)) for _ in range(n)]]; return out
    plant(K.trees,spots(46,3.6,13,-8,24),3,(.85,1.3)); plant(K.palms,spots(64,2.2,8,-6,20),4,(.75,1.35)); plant(K.big,spots(56,1.7,5,-6.5,16),5,(.55,1.0)); shafts(4,9); st=rough('stone',(.07,.07,.06),(.17,.165,.14),4,.5,.5); 
    for i in range(80):
        y=R.uniform(-5,16); x=cx(y)+R.choice((-1,1))*R.uniform(.9,2.0); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1,location=(x,y,fn(x,y)+.02)); o=bpy.context.object; q=R.uniform(.07,.26); o.scale=(q*R.uniform(.8,1.5),q,q*.6); o.rotation_euler=(0,0,R.uniform(0,3)); o.data.materials.append(st); bpy.ops.object.shade_smooth()
    exec(cutout(rd('n_sand.py'),'    def walk(','    def tracks(').replace('\n    ','\n').lstrip())
    def frame(t,f):
        k=t/T; y0=3.4; sp=.72; P,l=walk(t,-.30,sp,(12-8*ss((t-2)/.6),0,8*sin(t*1.4)),y0); y=l[1]; put(P,f,M.Translation((cx(y),y,l[2]))@M.Rotation(rad(8*cos(y*.22)),4,'Z')); b=blink(t,.9,2.4); expr(f,eye_left_closure=b,eye_right_closure=b,eyebrows_left_inner_up=.4,eyebrows_right_inner_up=.4,mouth_open=.12); eyes(f,0,.1); camera(f,(-.55+.35*k,-3.4+.25*k,.78+.10*k),(cx(y)*.7,y,.62),34,1-2*k,.8,5)
    per=lambda t,f:hit(t,99)
s.cycles.transparent_max_bounces=40
for f in range(-1,F+2): frame(f/FPS,f)
render(F,per)
