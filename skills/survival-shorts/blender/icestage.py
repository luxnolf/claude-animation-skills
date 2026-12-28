"""Frozen lake stage: thick clear ice with a jagged hole, snow, pines, cracks that run, the green world underneath, a hospital bed. Used by thin_ice.py."""
_b=open(os.path.join(HERE,'orbit.py')).read(); exec(_b[:_b.index('SUN=(58')]); exec(cutout(_b,'def ring(','class Station')); exec(cutout(_b,'def stick(','def suit(')); exec(cutout(_b,'def spin(','def puffs(')); exec(cutout(_c,'# ---------- water','def tank(')); exec(cutout(_c,'def deep(','def jetw(')); exec(cutout(_c,'def soft_','class Car: pass'))
WL=-.07; TH=.13
def hole_r(a,seed=0): return .66*(1+.20*noise.noise((2.1*cos(a),2.1*sin(a),1.7+seed))+.10*noise.noise((6*cos(a),6*sin(a),4.2+seed)))
def icemat(snow=.5,name='ice'):
    m,t,n,p=nodes(name); g=n.new('ShaderNodeNewGeometry').outputs['Position']; a=ramp(t,nse(t,.55,9,g,.62),[(snow-.05,(0,)*3),(snow+.10,(1,)*3)]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(a,mx.inputs[0]); ic=ramp(t,nse(t,1.3,6,g,.6),[(.3,(.050,.145,.185)),(.55,(.115,.255,.300)),(.75,(.25,.42,.47))])
    vo=n.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=.85; w1=n.new('ShaderNodeTexNoise'); w1.inputs['Scale'].default_value=1.4; w1.inputs['Detail'].default_value=5; t.links.new(g,w1.inputs['Vector']); va=n.new('ShaderNodeVectorMath'); va.operation='MULTIPLY_ADD'; t.links.new(w1.outputs[1],va.inputs[0]); va.inputs[1].default_value=(.9,.9,0); t.links.new(g,va.inputs[2]); t.links.new(va.outputs[0],vo.inputs['Vector']); cr=ramp(t,vo.outputs['Distance'],[(0,(.85,)*3),(.006,(.4,)*3),(.018,(0,)*3)]); m2=n.new('ShaderNodeMix'); m2.data_type='RGBA'; t.links.new(cr,m2.inputs[0]); t.links.new(ic,m2.inputs[6]); m2.inputs[7].default_value=(.62,.74,.80,1)
    t.links.new(m2.outputs[2],mx.inputs[6]); mx.inputs[7].default_value=(.74,.79,.86,1); t.links.new(mx.outputs[2],p.inputs['Base Color']); t.links.new(ramp(t,a,[(0,(.13,)*3),(1,(.85,)*3)]),p.inputs['Roughness']); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.45; b.inputs['Distance'].default_value=.02; t.links.new(nse(t,14,6,g,.6),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); return m
def lake(snow=.5,hole=True,seed=0,sc=1.0,R_=70):   # the ice sheet; hole at the origin with a real broken edge
    m=icemat(snow); ed=rough('edge',(.28,.50,.56),(.62,.80,.84),7,.18,.5); PB(ed).inputs['Emission Strength'].default_value=.10; PB(ed).inputs['Emission Color'].default_value=(.3,.65,.7,1)
    if not hole: return mesh('ice',[(-R_,-R_,0),(R_,-R_,0),(R_,R_,0),(-R_,R_,0)],[(0,1,2,3)],m)
    n=150; A=[2*pi*i/n for i in range(n)]; rr=[1,1.03,1.25,2,4,12,R_/.66]; v=[(hole_r(a,seed)*sc*k*cos(a),hole_r(a,seed)*sc*k*sin(a),-.012 if k==1 else 0) for k in rr for a in A]; mesh('ice',v,[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(len(rr)-1) for i in range(n)],m)
    v=[(hole_r(a,seed)*sc*k*cos(a),hole_r(a,seed)*sc*k*sin(a),z) for k,z in((1,-.012),(1.035,-TH*.5),(.97,-TH)) for a in A]; mesh('edge',v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(2) for i in range(n)],ed); return m
def pool(F,k=1,sc=1.0,al=.93):   # black water in the hole, always moving
    m,t,n,p=nodes('blackw'); p.inputs['Base Color'].default_value=(.004,.026,.034,1); p.inputs['Roughness'].default_value=.16; p.inputs['Specular IOR Level'].default_value=.3; p.inputs['Alpha'].default_value=al; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.03; mp=n.new('ShaderNodeMapping'); t.links.new(objtex(t),mp.inputs[0]); t.links.new(nse(t,7,5,mp.outputs[0],.55),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal'])
    for f in(-1,F+1): mp.inputs['Location'].default_value=(.3*f/FPS,.4*f/FPS,.8*f/FPS); mp.inputs['Location'].keyframe_insert('default_value',frame=f)
    xs=np.linspace(-1.05*sc,1.05*sc,90); X,Y=np.meshgrid(xs,xs); o=grid('poolw',X,Y,m); o.location=(0,0,WL); co=np.stack([X,Y,X*0],-1); Rr=np.hypot(X,Y)
    def mv(t,cx=0,cy=0,amp=.016,hit=None):
        r=np.hypot(X-cx,Y-cy); z=amp*k*(np.sin(r*22-t*13)*np.exp(-r*1.6)+.6*np.sin(X*9+t*5)*np.cos(Y*8-t*4.2))
        if hit is not None and t>hit: u=t-hit; z=z+.09*np.exp(-u*1.8)*np.sin(r*15-u*17)*np.exp(-(r-u*1.4)**2*3)
        co[...,2]=z; o.data.vertices.foreach_set('co',co.ravel()); o.data.update()
    return mv
def slabs(F,te=0,n=7,seed=3,sc=1.0,amp=.02):   # loose plates of ice, bobbing
    ed=bpy.data.materials.get('edge') or rough('edge',(.28,.50,.56),(.62,.80,.84),7,.18,.5); R=random.Random(seed); out=[]
    for i in range(n):
        a=6.283*i/n+R.uniform(-.3,.3); r=R.uniform(.34,.56)*sc; q=R.uniform(.10,.21); k=R.choice((4,5,5,6)); v=[(q*R.uniform(.7,1.25)*cos(2*pi*j/k),q*R.uniform(.7,1.25)*sin(2*pi*j/k),0) for j in range(k)]; v=v+[(x*.95,y*.95,-.05) for x,y,_ in v]; o=mesh('slab',v,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(j,k+j,k+(j+1)%k,(j+1)%k) for j in range(k)],ed); b=o.modifiers.new('b','BEVEL'); b.width=.008; b.segments=2
        for f in range(-1,F+2): t=f/FPS; u=max(0,t-te); w_=.35*exp(-u*2)*sin(u*9+i) if te>0 or t<1 else 0; o.location=(r*cos(a),r*sin(a),WL+.018+amp*sin(t*3.1+i*1.7)); o.rotation_euler=(.10*sin(t*2.3+i)+w_,.10*cos(t*2.7+i*2)+w_*.6,i+.12*t*(-1)**i); key(o,f,'location','rotation_euler')
        out.append(o)
    return out
def cracks(F,c=(0,0),te=0,v=6.0,n=9,L=3.2,seed=2,w_=.014,r0=0,col=(.88,.95,.98)):   # cracks that run outward from a point
    m=flat('ck',col,.4,em=.35); dk=flat('ckd',(.006,.035,.045),.2); R=random.Random(seed)
    def seg(p,q,w0,t0):
        d=V((q[0]-p[0],q[1]-p[1],0)); s_=V((-d.y,d.x,0)).normalized()
        for mt,k,z in((m,1.0,.004),(dk,.42,.0055)): o=mesh('ck',[tuple(V((*p,z))+s_*w0*k),tuple(V((*p,z))-s_*w0*k),tuple(V((*q,z))-s_*w0*k*.86),tuple(V((*q,z))+s_*w0*k*.86)],[(0,1,2,3)],mt); fr=int(max(0,t0)*FPS); o.hide_render=t0>0; o.keyframe_insert('hide_render',frame=-1); o.hide_render=False; o.keyframe_insert('hide_render',frame=fr)
    for i in range(n):
        a=6.283*i/n+R.uniform(-.25,.25); p=(c[0]+r0*cos(a),c[1]+r0*sin(a)); l=0; Li=L*R.uniform(.5,1.1); w0=w_*R.uniform(.7,1.2)
        while l<Li:
            st=R.uniform(.07,.20); a+=R.gauss(0,.33); q=(p[0]+st*cos(a),p[1]+st*sin(a)); k=(1-l/Li)**.6; seg(p,q,w0*k+.0015,te+l/v)
            if R.random()<.30:
                b=a+R.choice((-1,1))*R.uniform(.5,1.1); p2=q; l2=0
                while l2<.55*(Li-l): s2=R.uniform(.05,.14); b+=R.gauss(0,.3); q2=(p2[0]+s2*cos(b),p2[1]+s2*sin(b)); seg(p2,q2,w0*k*.5+.001,te+(l+l2+st)/v); p2=q2; l2+=s2
            p=q; l+=st
def shoreline(D=45,n=46,seed=4,arc=(20,160),hills=True,k=1):   # snowy bank, pines with snow on them, white hills
    global PM; pinemats((.035,.085,.035),.8); T_=[pine(11,s_,1,.42,'p%d'%s_) for s_ in(1,2,3)]; R=random.Random(seed); P=[]
    for i in range(n): a=rad(R.uniform(*arc)); d=D*R.uniform(1.0,1.55); P.append((d*cos(a),d*sin(a),.9+.03*(d-D)))
    plant(T_,P,seed,(.55,1.15)); sn=rough('bank',(.62,.68,.76),(.80,.84,.90),.12,.9,.3); hs=np.radians(np.linspace(arc[0]-25,arc[1]+25,90)); rs=np.array([D-7,D-4,D,D*1.3,D*1.8,D*3]); X=np.outer(rs,np.cos(hs)); Y=np.outer(rs,np.sin(hs)); b=grid('bank',X,Y,sn); z=np.array([[(0,.35,1.1,2.0,3.5,6)[j]*(1+.5*noise.noise((X[j,i]*.12,Y[j,i]*.12,0)))-(.05 if j==0 else 0) for i in range(90)] for j in range(6)]); b.data.vertices.foreach_set('co',np.stack([X,Y,z],-1).ravel())
    if hills:
        hm=rough('mount',(.10,.14,.19),(.74,.80,.88),.010,.95,.5); a_=np.radians(np.linspace(arc[0]-40,arc[1]+40,170)); r_=np.linspace(300,900,44); X=np.outer(r_,np.cos(a_)); Y=np.outer(r_,np.sin(a_)); g=grid('mt',X,Y,hm); z=np.array([[sin(pi*min(1,(j/43)*1.15)*.5)*k*(70+210*max(0,noise.fractal((X[j,i]*.0036,Y[j,i]*.0036,7.7),1,2.1,7)+.35)) for i in range(170)] for j in range(44)]); g.data.vertices.foreach_set('co',np.stack([X,Y,z],-1).ravel()); haze(hm,1500,(.58,.70,.86),.95)
def steps(p0,p1,n=14,seed=2):   # footprints leading here
    m=flat('foot',(.20,.33,.42),.7); p0,p1=V((*p0,0)),V((*p1,0)); d=(p1-p0).normalized(); sd=V((-d.y,d.x,0)); a=math.atan2(d.y,d.x)
    for i in range(n):
        p=p0.lerp(p1,i/(n-1))+sd*(.11 if i%2 else -.11)
        for r_,off_ in((.062,.055),(.050,-.075)): bpy.ops.mesh.primitive_circle_add(radius=1,vertices=24,fill_type='NGON',location=(p.x+d.x*off_,p.y+d.y*off_,.0035)); o=bpy.context.object; o.scale=(r_*1.35,r_*.82,1); o.rotation_euler=(0,0,a); o.data.materials.append(m)
def flakes(F,n=170,box_=(3,3,2.4),c=(0,0,1.2),v=(.45,-.1,-.75),seed=2,r=.006):
    m=flat('flk',(.92,.95,1),.8,em=.25); R=random.Random(seed); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); d=bpy.context.object; d.hide_render=True; d.data.materials.append(m)
    for i in range(n):
        o=bpy.data.objects.new('fk',d.data); s.collection.objects.link(o); o.scale=(r*R.uniform(.5,1.3),)*3; p=[c[k]+R.uniform(-1,1)*box_[k] for k in range(3)]; o.visible_shadow=False
        for f in(-1,F+1): o.location=[a+b*f/FPS*(.8+.4*(i%3)/2) for a,b in zip(p,v)]; key(o,f)
        linear(o)
def winterwear(col=(.62,.045,.02),legs=(.030,.038,.055),hat=(.10,.16,.26),puff=.018,r=None):   # padded jacket and a wool hat; returns the hat, follow head
    r=r or hero; K={c.name.split('.')[0]:c for c in r.children}; dress(col,legs,o=K['clothes']); d=K['clothes'].modifiers.new('puff','DISPLACE'); d.strength=puff; d.mid_level=0; tx=bpy.data.textures.new('pf','CLOUDS'); tx.noise_scale=.05; d.texture=tx; d.mid_level=-.3
    K['hair'].hide_render=True; h=empty('hat'); w_=rough('wool',tuple(c*.75 for c in hat),hat,60,.95,.8); hz=[(b.co) for b in K['body'].data.vertices if b.co.z>TOP+.02]; top=max(q.z for q in hz); lo=TOP+.066; ys=[q.y for q in hz]; cy=(max(ys)+min(ys))/2+.012; rx=max(abs(q.x) for q in hz)*1.06; ry=(max(ys)-min(ys))/2*1.02
    H_=top-lo+.022; prof=[(0,1.0),(.012,1.045),(.040,1.045),(.050,1.0)]+[(.050+(H_-.050)*sin(a),1.0*cos(a)**.8+.01) for a in np.linspace(.12,pi/2,9)]; n=48; v=[(rx*k*cos(2*pi*i/n),cy+ry*k*sin(2*pi*i/n)+.02*(z/.15),lo+z+.022*sin(2*pi*i/n)*-1*(1-min(1,z/.12))) for z,k in prof for i in range(n)]; mesh('beanie',v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)],w_,h,True); ball((0,cy+.015,top+.045),.030,flat('pom',(.75,.78,.80),1),h); return h
def breath(F,ts,fn,size=.30,al=.30,v=(0,-.55,.10)):   # fog from the mouth; fn(t) gives the mouth
    for j,(t0,k) in enumerate(ts):
        for i in range(4):
            o=cloud(i+j,1,(.92,.96,1),.85,al); u0=t0+i*.05
            for f in range(-1,F+2):
                u=f/FPS-u0; p=V(fn(max(0,u0))); q=size*k*(.25+1.3*u)*max(0,1-u/1.1)**.8 if 0<u<1.1 else 0; e_=(1-exp(-2.2*max(0,u)))/2.2; o.location=p+V(v)*e_*(.8+.25*i)+V((.05*(i-1.5)*e_*2,0,.02*i*e_)); o.scale=(q*(1 if i%2 else -1)+1e-4,q*1.2+1e-4,1); key(o,f,'location','scale')
def frost(mat,k=.5):   # pale, icy skin or cloth
    t=mat.node_tree; p=PB(mat); l=p.inputs['Base Color'].links; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(l[0].from_socket,mx.inputs[6]); mx.inputs[7].default_value=(.60,.72,.85,1); g=t.nodes.new('ShaderNodeTexCoord').outputs['Generated']; t.links.new(ramp(t,nse(t,60,8,g,.7),[(.60-k*.30,(0,)*3),(.80-k*.2,(.6,)*3)]),mx.inputs[0]); t.links.new(mx.outputs[2],p.inputs['Base Color'])
def cold(k=.35):   # bluish skin
    t=bpy.data.materials['skin'].node_tree; p=PB(bpy.data.materials['skin']); l=p.inputs['Base Color'].links[0].from_socket; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[0].default_value=k; t.links.new(l,mx.inputs[6]); mx.inputs[7].default_value=(.36,.46,.62,1); t.links.new(mx.outputs[2],p.inputs['Base Color'])
def under(F,D=5.5,col=(.006,.048,.068),bed=-4.2,hole=True,sc=1.0):   # beneath the ice: glowing ceiling, a bright broken window in it
    fin=deep(D,col,60,bed,F); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('top')]; m=bpy.data.materials.new('topice'); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); o=n.new('ShaderNodeOutputMaterial'); e=n.new('ShaderNodeEmission'); g=n.new('ShaderNodeNewGeometry').outputs['Position']
    vo=n.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=1.0; va=n.new('ShaderNodeVectorMath'); va.operation='MULTIPLY_ADD'; w1=n.new('ShaderNodeTexNoise'); w1.inputs['Scale'].default_value=1.6; w1.inputs['Detail'].default_value=5; t.links.new(g,w1.inputs['Vector']); t.links.new(w1.outputs[1],va.inputs[0]); va.inputs[1].default_value=(.8,.8,0); t.links.new(g,va.inputs[2]); t.links.new(va.outputs[0],vo.inputs['Vector']); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(ramp(t,vo.outputs['Distance'],[(0,(.8,)*3),(.03,(0,)*3)]),mx.inputs[0]); t.links.new(ramp(t,nse(t,.9,8,g,.62),[(.35,(.012,.085,.115)),(.52,(.045,.22,.27)),(.70,(.16,.47,.52))]),mx.inputs[6]); mx.inputs[7].default_value=(.30,.66,.72,1); t.links.new(mx.outputs[2],e.inputs[0]); e.inputs[1].default_value=1.15; t.links.new(e.outputs[0],o.inputs[0])
    n_=110; A=[2*pi*i/n_ for i in range(n_)]; rr=[1,1.06,3,12,90]; hr=lambda a:(hole_r(a) if hole else .30)*sc; z=lambda x,y,k:-TH-.03*noise.noise((x*1.6,y*1.6,0)) if k>1 else -TH*.2; v=[(hr(a)*k*cos(a),hr(a)*k*sin(a),z(hr(a)*k*cos(a),hr(a)*k*sin(a),k)) for k in rr for a in A]; v+=[(0,0,-TH)]*(not hole); c=mesh('ceil',v,[(j*n_+i,(j+1)*n_+i,(j+1)*n_+(i+1)%n_,j*n_+(i+1)%n_) for j in range(4) for i in range(n_)]+([] if hole else [(i,(i+1)%n_,5*n_) for i in range(n_)]),m,None,True); c.visible_shadow=False; (slabs(F) if hole else None); haze(m,D*2.0,col,1.0)
    if hole:
        w_=glow('topwin',(.40,.80,.88),1.15); q=mesh('win',[(hr(a)*1.02*cos(a),hr(a)*1.02*sin(a),-.02) for a in A],[tuple(range(n_))],w_); q.visible_shadow=False; lamp((0,0,-.05),46,.9*sc,(0,0,0),(.72,.97,1))
        sh=bpy.data.materials.new('shaft'); sh.use_nodes=True; t=sh.node_tree; n=t.nodes; n.clear(); o=n.new('ShaderNodeOutputMaterial'); e=n.new('ShaderNodeEmission'); sp_=n.new('ShaderNodeSeparateXYZ'); t.links.new(objtex(t),sp_.inputs[0]); lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; mu=n.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-3.4; mr.inputs[2].default_value=0; mr.inputs[3].default_value=0; mr.inputs[4].default_value=1; t.links.new(sp_.outputs[2],mr.inputs[0]); t.links.new(ramp(t,mr.outputs[0],[(0,(0,0,0)),(1,(.055,.16,.18))]),mu.inputs[6]); t.links.new(ramp(t,lw.outputs['Facing'],[(.2,(1,)*3),(.95,(0,)*3)]),mu.inputs[7]); t.links.new(mu.outputs[2],e.inputs[0]); tr=n.new('ShaderNodeBsdfTransparent'); a_=n.new('ShaderNodeAddShader'); t.links.new(e.outputs[0],a_.inputs[0]); t.links.new(tr.outputs[0],a_.inputs[1]); t.links.new(a_.outputs[0],o.inputs[0]); v=[(k*hr(a)*cos(a)+dx,k*hr(a)*sin(a),z_) for k,z_,dx in((1,-.1,0),(1.7,-3.4,-.5)) for a in A]; o=mesh('shaft',v,[(i,(i+1)%n_,n_+(i+1)%n_,n_+i) for i in range(n_)],sh,None,True); o.visible_shadow=o.visible_diffuse=False
    return fin
