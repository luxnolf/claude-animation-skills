"""New widescreen sand scenes: the empty beach, the first bad step, grains in water, dropping the bag."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'n_pre.py')).read())
if SHOT=='sandgrains':
    BLEND='man2.blend'; exec(rd('air.py')); exec(cutout(rd('shaft.py'),'def world_col','WD,DP,HT=')); hide(HERO)
    # a small box of grains: packed and still, then shaken loose so that water fills the gaps
    world_col((.05,.16,.22),.55); R=np.random.default_rng(3); lamp((1.6,-2.2,2.6),130,.8,(48,0,36),(1,.90,.74)); lamp((-2.2,-1.4,1.0),60,1.4,(74,0,-58),(.35,.80,1)); lamp((0,2.2,.6),70,2.2,(-90,0,0),(.12,.62,.85))
    bk=bpy.data.materials.new('back'); bk.use_nodes=True; p=PB(bk); p.inputs['Base Color'].default_value=(.004,.07,.11,1); p.inputs['Emission Color'].default_value=(.004,.16,.25,1); p.inputs['Emission Strength'].default_value=2.2; box((0,3.0,0),(16,.1,10),bk)
    cols=[(.55,.36,.18),(.42,.27,.14),(.68,.50,.30),(.30,.22,.17),(.34,.17,.09),(.74,.66,.55)]; mts=[rough('g%d'%i,tuple(x*.7 for x in c),c,9,.24,.25) for i,c in enumerate(cols)]; mes=[]
    for i in range(18):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=bpy.context.object; me=o.data; co=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); a=np.array([1+.20*noise.fractal(V(c)*1.3+V((i*7,0,0)),1,2,3) for c in co]); co=co*a[:,None]*R.uniform(.82,1.12,3); me.vertices.foreach_set('co',co.ravel()); me.materials.append(mts[i%6]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); mes.append(me); bpy.data.objects.remove(o)
    r_=.155; P=[]      # close-packed rows with a little disorder
    for j in range(-1,2):
        for k_ in range(-8,8):
            for i in range(-13,14): P.append(((i+.5*((j+k_)%2))*r_*2*.96,j*r_*1.68+.0,k_*r_*1.70))
    P=np.array(P)+R.normal(0,.016,(len(P),3)); OB=[]; n=len(P); sd=R.uniform(0,6.28,(n,6)); sz=r_*R.uniform(.88,1.06,n)
    for i in range(n): o=bpy.data.objects.new('gr',mes[R.integers(18)]); s.collection.objects.link(o); o.scale=(sz[i],)*3; OB.append(o)
    rot0=R.uniform(0,6.28,(n,3)); TS=2.0; bb=flat('drop',(.55,.85,.92),.05,em=.25,emc=(.2,.7,.9)); PB(bb).inputs['Alpha'].default_value=.6
    bub=[]; bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=20,ring_count=12); b0=bpy.context.object; b0.data.materials.append(bb); bpy.ops.object.shade_smooth(); b0.hide_render=True
    for i in range(46): o=bpy.data.objects.new('b',b0.data); s.collection.objects.link(o); bub.append((o,*R.uniform(-1,1,3),R.uniform(.012,.030),R.uniform(.3,.8)))
    def frame(t,f):
        k=t/T; q=ss((t-TS)/.7); sh=ss((t-TS)/.15); c=P*np.array((1+.42*q,1+.5*q,1+.36*q)); a=.055*sh*(1-.35*q)
        for m in range(3): c[:,m]+=a*np.sin(t*(17+3*m)+sd[:,m])*.35+.13*q*np.sin(t*(2.2+.6*m)+sd[:,m+3])
        c[:,2]-=.35*q*(t-TS)
        for i,o in enumerate(OB): o.location=c[i]; o.rotation_euler=rot0[i]+q*np.sin(t*1.4+sd[i,:3])*1.1; key(o,f,'location','rotation_euler')
        for o,x,y,z,e_,v in bub: o.location=(x*2.4,-.45+y*.3,((z*1.6+v*max(0,t-TS))+1.6)%3.2-1.6); w=e_*q+1e-4; o.scale=(w,)*3; key(o,f,'location','scale')
        camera(f,(-.55+.9*k,-4.1+.25*k,.35-.25*k),(.05,0,-.05),41,-5+8*k,.5+3.0*sh*(1-.5*q),2.2)
    for f in range(-1,F+2): frame(f/FPS,f)
    render(F,per)
else:
    src=rd('quicksand_opening.py' if 0 else 'quicksand.py'); i0=src.index("FRAMES=dict"); i1=src.index("FRAMES[SHOT]; T="); body_=src[:i0]+src[src.index('sin,cos,pi,exp=',i1):src.index("if SHOT=='E':")]; exec(body_)
    rad=math.radians; vis=lambda: None
    def strap(P,m,f): pass
    PK=None
    def pack():   # a hiker's rucksack
        def mt(n,c,ro=.8,me=0): m,t,q,p=nodes(n); p.inputs['Base Color'].default_value=(*c,1); p.inputs['Roughness'].default_value=ro; p.inputs['Metallic'].default_value=me; return m
        e=bpy.data.objects.new('pack',None); s.collection.objects.link(e); e.rotation_mode='QUATERNION'; A=mt('canvas',(.025,.10,.13)); Bm=mt('straps',(.02,.02,.022)); K=mt('buckle',(.5,.5,.5),.3,1); Rr=mt('roll',(.45,.10,.02))
        def bx(p,d,m,bev=.05):
            bpy.ops.mesh.primitive_cube_add(size=1,location=p); o=bpy.context.object; o.scale=d; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=6; bpy.ops.object.shade_smooth(); o.modifiers.new('w','WEIGHTED_NORMAL'); o.parent=e; return o
        bx((0,.12,.0),(.32,.20,.48),A,.075); bx((0,.235,-.06),(.24,.08,.25),A,.036); bx((0,.115,.235),(.34,.22,.09),A,.040); [bx((x*.085,.225,.10),(.022,.014,.28),Bm,.004) for x in(-1,1)]; [bx((x*.085,.236,.06),(.032,.012,.022),K,.003) for x in(-1,1)]
        bpy.ops.mesh.primitive_cylinder_add(radius=.062,depth=.40,location=(0,.13,.335),rotation=(0,pi/2,0),vertices=36); o=bpy.context.object; o.data.materials.append(Rr); b=o.modifiers.new('b','BEVEL'); b.width=.018; b.segments=4; bpy.ops.object.shade_smooth(); o.parent=e
        for x in(-1,1):   # shoulder loops
            c=bpy.data.curves.new('lp','CURVE'); c.dimensions='3D'; c.bevel_depth=.013; sp=c.splines.new('NURBS'); pts=[(x*.09,.02,.22),(x*.11,-.10,.25),(x*.13,-.20,.10),(x*.13,-.16,-.12),(x*.12,.02,-.20)]; sp.points.add(4); [setattr(sp.points[i],'co',(*q,1)) for i,q in enumerate(pts)]; sp.use_endpoint_u=True; sp.order_u=4; c.materials.append(Bm); o=bpy.data.objects.new('lp',c); s.collection.objects.link(o); o.parent=e
        return e
    def walk(t,z=0,sp=1.15,look=(4,0,0),y0=0,sink=0):   # facing -Y; returns pose and place
        ph=t*sp*2*pi/1.42; P_=[]
        def foot(a): u=(a/(2*pi))%1; return (.36-.72*u/.6,0.0) if u<.6 else (-.36+.72*(u-.6)/.4,.13*sin(pi*(u-.6)/.4))
        (yl,zl),(yr,zr)=foot(ph),foot(ph+pi); dz=.030+.018*cos(2*ph); sw=sin(ph)
        P=body((0,0,6*sw),(4,0,-10*sw),look,(.27,-.05+.20*sw*1,.93),(-.27,-.05-.20*sw,.93),(.10,-yl,.10+zl+dz),(-.10,-yr,.10+zr+dz),curl=.35,toes=[(.08,-1,-.38-1.4*zl),(-.08,-1,-.38-1.4*zr)]); return P,(0,y0-sp*t,z-dz)
    def tracks(y0,y1,sp=1.15): # footprints left behind
        m,t,n,p=nodes('print'); p.inputs['Base Color'].default_value=(.045,.030,.020,1); p.inputs['Roughness'].default_value=.12; y=y0; i=0
        while y<y1: bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(.10*(-1)**i,y,.002)); o=bpy.context.object; o.scale=(.055,.145,.006); o.data.materials.append(m); bpy.ops.object.shade_smooth(); y+=.71; i+=1
    if SHOT=='beach':
        pool.hide_render=False; tracks(-1.0+.0,24); per=lambda t,f:surface(t,0,[],(.3,.8),(6,6))
        def frame(t,f):
            k=t/T; P,l=walk(t,0,1.15,(2,0,5*sin(t*2)),.6); put(P,f,l); expr(f,eye_left_closure=blink(t,1),eye_right_closure=blink(t,1),mouth_corner_puller=.25); eyes(f,0,0); camera(f,(3.0-.3*k,-7.6-.4*k,.62+.06*k),(.35,l[1]-.4,.98),46,-1+2*k,.8,8)
    elif SHOT in('firststep','firststep2'):
        TE=.62; H_=.50; hx=.10; hy=-.30     # his left foot comes down on ground that is not there
        per=lambda t,f:surface(t,.35*exp(-max(0,t-TE)*2)*(t>TE),[(TE,.9)],(.13,.17),(hx,hy)); throw([(TE,hx,hy,46,1.8)],F)
        def frame(t,f):
            k=t/T; q=ss((t-TE)/.26)*(1+.0); a=ss(t/TE); dz=.02+.36*q; ft=np.array((hx,-.0-.30*a+.28*(1-a),.10+.14*sin(pi*a)*(1-q)+dz-H_*q)); ff=ss((t-TE)/.3); arm=np.array((.30+.36*ff,-.10-.18*ff,.92+.32*ff+.06*sin(t*13)*ff))
            P=body((8*ff,0,0),(6+26*ff-8*ss((t-1.2)/.4),0,-8*ff),(8+14*ff,0,4*ff),tuple(arm),(-arm[0],arm[1]+.10,arm[2]+.10*ff),tuple(ft),(-.11,.10+.12*a,.10+dz+.02*0),curl=.15+.2*(1-ff),kn=[(.2,-2.5,.8),(-.3,-2.0,.9)],toes=[(.05,-1,-.4-.5*ff),(-.1,-.9,-.5)]); put(P,f,(0,0,-dz)); scared(f,.8*ff,.5*ff,blink(t,.3)); eyes(f,0,.2*ff); mudlevel(-9)
            if SHOT=='firststep': camera(f,(1.75-.25*k,-2.0+.15*k,.34),(.08,-.15,.60),24,3-5*k,1+4*exp(-max(0,t-TE)*5)*(t>TE),4)
            else: camera(f,(-1.55+.2*k,-3.0+.25*k,1.15),(0,-.10,.86),34,-3+4*k,1+3*exp(-max(0,t-TE)*5)*(t>TE),4)
    elif SHOT=='bag':
        e=pack(); per=ext([(1.45,.0)],lambda t:.15); TR=1.02; throw([(TR+.33,-1.05,-.10,26,1.0)],F)
        def frame(t,f):
            sk=-.90; S0=-sk; q=ss((t-.10)/.55); r=ss((t-TR)/.22); P=body((0,0,0),(6-8*q,8*q-8*r,-14*q+10*r),(10,4*q,-24*q+18*r),(.52,-.20,S0+.12),(-.40-.36*q+.10*r,-.02-.16*q,S0+.44-.02*q-.24*r),*dangle(sk,t,.02),flat=.2,curl=.7*(1-r)+.1,el=[(.9,.5,S0),(-.9,.6,S0+.6)]); put(P,f,(0,0,sk)); expr(f,mouth_compression=.6,eyebrows_left_down=.35,eyebrows_right_down=.35,eye_left_closure=blink(t,1.9),eye_right_closure=blink(t,1.9)); eyes(f,-.15*q+.15*r,.15)
            h=(M.Translation((0,0,sk))@P.get('hand_r')).to_translation(); on=V((-.02,.12,.34)); up_=h+V((-.03,.02,-.42)); u=max(0,t-TR); fl=up_+V((-.9*u,-.10*u,.7*u-4.9*u*u)); g=ss((t-.12)/.5); p=on.lerp(up_,g) if t<TR else fl
            if t>=TR and p.z<.10: p=V((-1.05,p.y if p.y>-.3 else -.2,.10-.05*ss((t-TR-.3)/1.5)))
            tl=ss((t-TR)/.35); e.location=p; e.rotation_quaternion=Q((0,0,1),rad(-55*g-20*tl))@Q((1,0,0),rad(-8*g-70*tl)); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_quaternion',frame=f); k=t/T; camera(f,(-.95+.35*k,-3.0+.25*k,.92),(-.38+.15*k,0,.38),36,-3+5*k,1,4)
    for f in range(-1,F+2): frame(f/FPS,f)
    render(F,per)
