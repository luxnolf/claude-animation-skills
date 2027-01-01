"""Wet street at night with a live power line: poles, houses, rain, arcs, the electrified ground, a car whose door opens, fire. Used by power_line.py."""
_b=open(os.path.join(HERE,'shaft.py')).read(); exec(cutout(_b,'SPK=None','def dust('))
ARC=(.50,.74,1.0)
def asphalt(wet=1,name='asph'):
    m,t,n,p=nodes(name); g=n.new('ShaderNodeNewGeometry').outputs['Position']; t.links.new(ramp(t,nse(t,1.1,8,g,.65),[(.3,(.016,.017,.020)),(.7,(.040,.041,.045))]),p.inputs['Base Color']); t.links.new(ramp(t,nse(t,.55,5,g,.6),[(.40,(.50 if wet else .85,)*3),(.54,(.17 if wet else .8,)*3)]),p.inputs['Roughness']); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.25; b.inputs['Distance'].default_value=.012; t.links.new(nse(t,38,4,g,.7),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); return m
def pole(x,y,h=8.5,e=None,arm=1):   # wooden power pole, crossarm along x, three insulators, a can transformer
    e=e or empty('pp'); e.location=(x,y,0); wd=bpy.data.materials.get('ppw') or rough('ppw',(.055,.036,.024),(.13,.088,.058),5,.9,.4); gy=bpy.data.materials.get('ppg') or flat('ppg',(.30,.32,.34),.45,.4); cer=bpy.data.materials.get('ppc') or flat('ppc',(.45,.40,.36),.2,coat=1)
    cyl((0,0,-.6),(0,0,h),.14,wd,e,20); box((0,-.12,h-.55),(2.4,.12,.14),wd,e,.01); [cyl((q,-.12,h-.48),(q,-.12,h-.26),.045,cer,e,14) for q in(-1.05,.15,1.05)]; cyl((.34,.05,h-2.2),(.34,.05,h-1.25),.23,gy,e,24); return e
def house(x,y,rz=0,col=(.20,.17,.14),lit=(1,0,1),seed=1):
    e=empty('hs'); w_=rough('siding%d'%seed,tuple(c*.7 for c in col),col,1.2,.9,.2); rf=rough('roofh%d'%seed,(.030,.028,.030),(.060,.055,.055),3,.9,.4); wn=glow('winl%d'%seed,(1,.62,.26),2.4); wd=flat('wind%d'%seed,(.02,.025,.035),.08,coat=1); tr=flat('trimh%d'%seed,(.42,.41,.39),.6)
    box((0,0,1.6),(9,7,3.2),w_,e); mesh('gab',[(-4.9,-4,3.1),(4.9,-4,3.1),(4.9,4,3.1),(-4.9,4,3.1),(-4.9,0,5.4),(4.9,0,5.4)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],rf,e)
    for i,q in enumerate((-2.9,0,2.9)):
        if i==1: box((q,-3.53,1.05),(1.0,.08,2.1),tr,e); box((q,-3.58,1.02),(.86,.06,1.98),flat('doorh%d'%seed,(.16,.05,.03),.4),e); continue
        box((q,-3.53,1.75),(1.7,.06,1.3),tr,e); box((q,-3.57,1.75),(1.52,.05,1.14),wn if lit[i] else wd,e); box((q,-3.60,1.75),(.05,.04,1.14),tr,e); box((q,-3.60,1.75),(1.52,.04,.05),tr,e)
    e.location=(x,y,0); e.rotation_euler=(0,0,rad(rz)); return e
def street(wet=1,nightly=True,houses=True,poles=True,skip=()):   # the road runs along Y; the car stands at the origin
    a=asphalt(wet); mesh('road',[(-4.6,-70,0),(4.6,-70,0),(4.6,90,0),(-4.6,90,0)],[(0,1,2,3)],a); yl=flat('yel',(.50,.33,.03),.5); [box((-2.05+q,10,.002),(.10,160,.004),yl) for q in(-.12,.12)]; wl=flat('whl',(.42,.42,.42),.5); box((4.15,10,.002),(.10,160,.004),wl); box((-4.35,10,.002),(.10,160,.004),wl)
    cb=rough('curb',(.10,.10,.10),(.20,.20,.195),2,.7 if wet else .9,.3); gs=rough('lawn',(.012,.026,.008),(.035,.065,.020),1.4,1,1.2)
    for x in(-1,1): box((x*4.75,10,.07),(.30,160,.17),cb,None,.03); box((x*5.75,10,.06),(1.7,160,.16),cb); box((x*36,10,.05),(58.8,160,.14),gs)
    if houses: [house(x,y,rz,c,l,i) for i,(x,y,rz,c,l) in enumerate(((13.5,2,-90,(.17,.20,.24),(1,0,1)),(13.5,18,-90,(.25,.19,.12),(0,0,1)),(13.5,-15,-90,(.22,.21,.19),(1,0,0)),(-15,8,90,(.20,.13,.10),(1,0,1)),(-15,25,90,(.16,.18,.15),(1,0,0)),(-15,-9,90,(.24,.22,.20),(0,0,1)),(13.5,34,-90,(.2,.2,.2),(1,0,1)),(-15,42,90,(.2,.2,.2),(1,0,1))))]
    P_=[pole(6.9,y) for y in(-34,-14,28,50) if y not in skip] if poles else []
    if poles:   # wires, sagging
        wr=flat('wirep',(.012,.012,.013),.5)
        for y0,y1 in((-34,-14),(28,50)):
            for q in(-1.05,.15,1.05): tube([(6.9+q,y0+(y1-y0)*u-.12,8.24-3.2*u*(1-u)) for u in np.linspace(0,1,24)],.016,wr,None,24)
    if nightly:
        world_col((.034,.052,.10),1.15); bpy.ops.object.light_add(type='SUN',rotation=[rad(a) for a in(42,0,30)]); l=bpy.context.object.data; l.energy=.6; l.angle=.1; l.color=(.55,.70,1); hz=(.035,.050,.085)
        for x,y in((-5.4,-9),(5.4,12),(-5.4,30)):
            sx=1 if x<0 else -1; m=bpy.data.materials.get('lpole') or flat('lpole',(.05,.055,.06),.4,.6); cyl((x,y,0),(x,y,6),.07,m); cyl((x,y,6),(x+sx*1.7,y,6.35),.045,m); box((x+sx*1.9,y,6.32),(.6,.24,.10),m,None,.02); box((x+sx*1.9,y,6.262),(.46,.17,.02),bpy.data.materials.get('lhead') or glow('lhead',(1,.68,.32),14)); lamp((x+sx*1.9,y,6.2),260,.5,(0,0,0),(1,.70,.38))
        [haze(bpy.data.materials[k],95,hz,1) for k in[m.name for m in bpy.data.materials if m.name.startswith(('siding','roofh','lawn','ppw'))]]
def rain(F,c=(0,0,2),box_=(5,5,3),n=220,al=.30,seed=1): streaks(F,n,-9.5,box_,c,.0010,.11,seed,al)
def arclight(p,F,e=420,size=.12,seed=1,on=(-1,99),par=None):   # one soft flicker, never a strobe
    o=lamp(p,e,size,(0,0,0),ARC,par,kind='POINT')
    for f in range(-1,F+2): t=f/FPS; k=(ss((t-on[0])/.07) if on[0]>0 else 1)*(1-ss((t-on[1])/.1)); o.data.energy=e*k*(.80+.30*noise.noise((t*9,seed*3.3,0))); o.data.keyframe_insert('energy',frame=f)
    return o
class Bolts:   # ragged threads of light between two moving points; fn(t) -> (a,b) or None
    def __init__(B_,fns,r=.007,jit=.07,n=26,e=16,col=ARC,seed=1,par=None):
        B_.m=bpy.data.materials.get('bolt%s'%(col,)) or glow('bolt%s'%(col,),col,e); B_.c=[]; B_.fn=fns; B_.j=jit; B_.n=n; B_.sd=seed
        for f_ in fns: k=Cable(r,B_.m,n,6); k.o.visible_shadow=False; k.o.parent=par; B_.c.append(k)
    def set(B_,t,f):
        for i,(k,fn) in enumerate(zip(B_.c,B_.fn)):
            ab=fn(t)
            if ab is None: k.set([(0,0,-60),(0,0,-60.01)]); continue
            R=np.random.default_rng(max(0,int(f//2))*97+i*13+B_.sd); P=np.array(ab,float); 
            if len(P)==2:
                u=np.linspace(0,1,B_.n)[:,None]; L=np.linalg.norm(P[1]-P[0]); w_=np.cumsum(R.normal(size=(B_.n,3)),0); w_-=u*w_[-1]; P=P[0]+(P[1]-P[0])*u+w_*B_.j*L*.55*np.sin(pi*u)**.5
            else: P=P+R.normal(size=P.shape)*B_.j*.12
            k.set(P)
class Current:   # power running along a path: a trembling glowing thread and arrows that travel with it
    def __init__(C_,path,F,n=5,sp=.9,col=(.10,.50,1.0),r=.012,ar=.30,k=1.0,par=None,t0=0,t1=99,e=3.2):
        C_.p=np.array(path,float); C_.th=Cable(r,bpy.data.materials.get('cur%s'%(col,)) or glow('cur%s'%(col,),col,e),70,8); C_.th.o.parent=par; C_.th.o.visible_shadow=False; C_.t0,C_.t1=t0,t1; am=bpy.data.materials.get('cua%s'%(col,)) or glow('cua%s'%(col,),col,1.5); C_.a=[arrow(am,ar) for _ in range(n)]; d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C_.p,axis=0),axis=1))]; at_=lambda s_:np.array([np.interp(s_,d,C_.p[:,i]) for i in range(3)]); L=d[-1]; C_.at,C_.L=at_,L
        for i,o in enumerate(C_.a):
            o.parent=par; o.visible_shadow=False
            for f in range(-1,F+2):
                t=f/FPS; u=((t*sp/L+i/n)%1)*L; q=at_(u); d_=at_(min(L,u+.05))-at_(max(0,u-.05)); z=ss((t-t0)/.25)*(1-ss((t-t1)/.2))*ss(u/L*8)*ss((L-u)/L*8); aim_arrow(o,f,q-d_/np.linalg.norm(d_)*ar*k*.5,d_,k*z)
            linear(o)
    def set(C_,t,f):
        g=ss((t-C_.t0)/.35)
        if g<.01 or t>C_.t1+.1: C_.th.set([(0,0,-60),(0,0,-60.01)]); return
        u=np.linspace(0,C_.L*g,34); P=np.array([C_.at(x) for x in u]); R=np.random.default_rng(max(0,int(f//2))*31+3); C_.th.set(P+R.normal(size=P.shape)*.006)
def volts(F,k=1,rmax=11,c=(0,0),ax=(1,1.55),r0=1.0,grow=None,per_=1.25,sp=1.1,z=.012,par=None):   # the live ground: bands of voltage, hot by the car, cooler farther out
    m=bpy.data.materials.new('volts'); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); o=n.new('ShaderNodeOutputMaterial'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/ax[0],1/ax[1],0); t.links.new(objtex(t),mp.inputs[0]); ln=n.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; t.links.new(mp.outputs[0],ln.inputs[0]); d=ln.outputs['Value']
    M_=lambda op,a,b=None,c_=None:(lambda q:([t.links.new(x,q.inputs[i]) if hasattr(x,'links') else setattr(q.inputs[i],'default_value',x) for i,x in enumerate((a,b,c_)) if x is not None],setattr(q,'operation',op),q.outputs[0])[-1])(n.new('ShaderNodeMath'))
    ph=n.new('ShaderNodeValue'); 
    for f in(-1,F+1): ph.outputs[0].default_value=-sp*f/FPS; ph.outputs[0].keyframe_insert('default_value',frame=f)
    for q in t.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if hasattr(t.animation_data.action,'layers') else t.animation_data.action.fcurves: [setattr(kp,'interpolation','LINEAR') for kp in q.keyframe_points]
    wob=nse(t,.8,4,objtex(t),.6); d2=M_('ADD',d,M_('MULTIPLY',wob,.35)); fr_=M_('FRACT',M_('ADD',M_('MULTIPLY',d2,1/per_),M_('ADD',ph.outputs[0],50))); band=ramp(t,fr_,[(0,(.035,)*3),(.70,(.06,)*3),(.90,(1,)*3),(1,(.035,)*3)]); col=ramp(t,M_('DIVIDE',d,rmax),[(0,(1,.80,.35)),(.16,(1,.52,.06)),(.34,(1,.16,.02)),(.62,(.45,.03,.05)),(1,(0,0,0))]); g=n.new('ShaderNodeValue'); g.outputs[0].default_value=rmax
    if grow:
        for f in range(-1,F+2): g.outputs[0].default_value=grow(f/FPS); g.outputs[0].keyframe_insert('default_value',frame=f)
    msk=M_('MULTIPLY',ramp(t,M_('SUBTRACT',g.outputs[0],d),[(0,(0,)*3),(.7,(1,)*3)]),ramp(t,M_('SUBTRACT',d,r0-.2),[(0,(0,)*3),(.3,(1,)*3)])); e=n.new('ShaderNodeEmission'); t.links.new(col,e.inputs[0]); t.links.new(M_('MULTIPLY',M_('MULTIPLY',band,msk),1.5*k),e.inputs[1]); tr=n.new('ShaderNodeBsdfTransparent'); ad=n.new('ShaderNodeAddShader'); t.links.new(e.outputs[0],ad.inputs[0]); t.links.new(tr.outputs[0],ad.inputs[1]); t.links.new(ad.outputs[0],o.inputs[0])
    R_=rmax*1.7; q=mesh('volts',[(-R_,-R_,0),(R_,-R_,0),(R_,R_,0),(-R_,R_,0)],[(0,1,2,3)],m,par); q.location=(c[0],c[1],z); q.visible_shadow=False; return q
def fire(p,F,s_=1.0,seed=0,par=None,e=70):   # flames that stand up, with their own light and smoke
    h=empty('fire'); h.location=(p[0],p[1],p[2]-.12); h.parent=par; h.rotation_euler=(rad(90),0,0); [jet((dx*s_,0,-dy*s_),L*s_,r*s_,F,7,seed+i,4.2,h) for i,(dx,dy,L,r) in enumerate(((0,0,1.35,.26),(.30,.08,.85,.20),(-.30,-.06,.95,.21),(.12,-.22,.75,.17),(-.14,.24,.80,.18)))]; o=lamp((p[0],p[1],p[2]+.55*s_),e,.35,(0,0,0),(1,.46,.14),par,kind='POINT')
    for m in [m for m in bpy.data.materials if m.name.startswith('jet')]:   # truer orange
        for n in m.node_tree.nodes:
            if n.type=='EMISSION': n.inputs[1].default_value=3.0; cr=n.inputs[0].links[0].from_node.color_ramp.elements; [setattr(q,'color',(*c,1)) for q,c in zip(cr,((.75,.05,.0),(1,.20,.0),(1,.42,.015),(1,.72,.12)))]
    for f in range(-1,F+2): t=f/FPS; o.data.energy=e*(.85+.35*noise.noise((t*4,seed+7.7,0))); o.data.keyframe_insert('energy',frame=f)
    return h
def smokeup(p,F,n=12,v=1.6,life=1.6,size=(.25,1.5),col=(.10,.095,.10),al=.55,seed=2,par=None,drift=(.25,.3)):
    R=random.Random(seed); S=[cloudmat(i,col,1.0,al) for i in range(4)]
    for i in range(n):
        o=cloud(0,1,mat=S[i%4]); o.parent=par; a=R.uniform(.8,1.2); dx,dy=R.gauss(0,.18),R.gauss(0,.18)
        for f in range(-1,F+2): u=((f/FPS+life*i/n)%life)/life; q=(size[0]+(size[1]-size[0])*u)*a*min(1,u*6)*min(1,(1-u)*2.5); o.location=(p[0]+dx+drift[0]*u,p[1]+dy+drift[1]*u,p[2]+v*life*u); o.scale=(q+1e-4,q*1.3+1e-4,1); key(o,f,'location','scale')
        for c in curves(o):
            K=c.keyframe_points
            for k0,k1 in zip(K,list(K)[1:]): k0.interpolation='CONSTANT' if abs(k1.co.y-k0.co.y)>.35*v*life else 'LINEAR'
def opendoor(C):   # cut the driver's door out of the body and hang it on a hinge
    H_=C.hinge=empty('hinge'); H_.parent=C.e; HP=V((.86,-.945,0)); H_.location=HP; me=C.hull.data; n=len(me.polygons); c=np.zeros(n*3); me.polygons.foreach_get('center',c); c=c.reshape(-1,3); y0,y1=-.955,.235; sel=(c[:,0]>.70)&(c[:,1]>y0)&(c[:,1]<y1)&(c[:,2]>.30); out=sel&(c[:,0]>.79); wall_=(abs(c[:,0]-.765)<.012)&(c[:,1]>-.98)
    import bmesh
    def keep(mask):
        b=bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table(); bmesh.ops.delete(b,geom=[b.faces[i] for i in range(n) if not mask[i]],context='FACES'); q=me.copy(); b.to_mesh(q); b.free(); return q
    dm=keep(out); hm=keep(~(sel|wall_)); C.hull.data=hm; d=bpy.data.objects.new('doorskin',dm); s.collection.objects.link(d); d.parent=H_; d.location=-HP; blk=C.blk
    def mv_(o): o.parent=H_; o.location=o.location-HP
    [mv_(o) for o in(C.win['l'],C.hl_,C.bl_) if o] if 0 else None
    for o in list(C.e.children):
        if o.type!='MESH' or o.name.startswith(('hull','roof','liner')): continue
        v=[x.co for x in o.data.vertices]; a=[o.location+x for x in v]; xs,ys_,zs=[p.x for p in a],[p.y for p in a],[p.z for p in a]
        if min(xs)>.62 and min(ys_)>-1.0 and max(ys_)<.33 and not(max(zs)>1.455) and not(max(ys_)-min(ys_)<.05 and max(zs)>1.2): mv_(o)
        elif o==C.linl: hide([o])
        elif min(xs)>.70 and max(xs)<1.2 and min(ys_)>-.80 and max(ys_)<-.5: mv_(o)   # mirror
    lin_=box(V((.775,-.36,.64))-HP,(.04,1.13,.60),C.trim,H_,.01); box(V((.835,-.36,.62))-HP,(.10,1.14,.60),blk,H_,.01); box((.762,.78,.64),(.03,1.06,.60),C.trim,C.e,.008); [box((.82,q,.62),(.14,.035,.66),blk,C.e) for q in(-.985,.27)]; box((.82,-.36,.315),(.15,1.24,.05),C.paint,C.e,.01); return H_
def door(C,f,a): C.hinge.rotation_euler=(0,0,rad(-a)); key(C.hinge,f,'rotation_euler')
def downed(C,land=None,F=60,sway=.02,car_=True):   # the broken line: from the leaning pole, over the roof, down the hood, its bare end on the road
    m=flat('line',(.018,.018,.02),.42,.5); L=Cable(.026,m,150,10); B_=[(1.02,2.55,1.0),(.62,1.55,1.32),(.40,.95,1.52),(.18,.35,1.535),(-.02,-.28,1.515),(-.16,-.75,1.20),(-.24,-1.10,.965),(-.38,-1.65,.90),(-.55,-2.12,.79),(-.66,-2.34,.52),(-.74,-2.52,.22),(-.92,-2.78,.035),(-1.30,-3.02,.022),(-1.65,-2.92,.022)]
    def mv(t,h=0): # h: how far above the car it still is
        A=[(5.6-.0,9.2,5.6),(4.2,7.0,3.6+.05*sin(t*2)),(2.6,4.8,1.9+.04*sin(t*2.4+1)),(1.6,3.4,1.15)]; P=np.array(A+B_); P[:,2]+=h*np.r_[np.linspace(0,.8,4),np.ones(len(B_))]*(1+.25*np.sin(np.arange(len(P))*1.1+t*6)); u=np.linspace(0,len(P)-1,140); ks=[(i,p) for i,p in enumerate(P)]; L.set([keys(x,ks) for x in u])
    return mv
def lean(): e=pole(6.6,10.6); e.rotation_euler=(rad(9),rad(-13),0); return e
