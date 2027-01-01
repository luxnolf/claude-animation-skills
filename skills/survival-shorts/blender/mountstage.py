"""A mountain pass: a road that winds down along a cliff, guardrail over a deep valley, pines, signs; a manual car's pedals, stick and handbrake; a see-through brake system; a lorry and a gravel escape ramp. Used by brakes.py."""
AIRM=(.52,.64,.80); GR=.095; MD=1500
def golden(turn=40,sun=(56,0,38),e=4.0,f=.7): l=day(turn,sun,e); l.color=(1,.87,.68); fill(f,(66,0,-30),(.80,.88,1)); return l
# ---------- the road: s is the distance driven, u the distance to the driver's left (+) or right (-)
class Path:
    def __init__(R_,bends=((120,215,-78),(300,370,60)),L=620,grade=GR):   # bends: (from, to, degrees); minus turns right
        n=int(L*2)+1; R_.s=np.linspace(-120,L-120,n); k=np.zeros(n)
        for a,b,d in bends: q=np.clip((R_.s-a)/(b-a),0,1); w_=q*q*(3-2*q); k+=rad(d)*w_
        R_.h=k; ds=R_.s[1]-R_.s[0]; i0=int(np.argmin(abs(R_.s))); x=np.cumsum(np.sin(k)*ds); y=np.cumsum(-np.cos(k)*ds); R_.x=x-x[i0]; R_.y=y-y[i0]; R_.z=-grade*R_.s; R_.g=grade
    def at(R_,a,u=0,z=0):
        f=lambda q:np.interp(a,R_.s,q); h=f(R_.h); return np.array([f(R_.x)+u*np.cos(h),f(R_.y)+u*np.sin(h),f(R_.z)+z]).T
    def head(R_,a): return math.degrees(float(np.interp(a,R_.s,R_.h)))
    def ribbon(R_,u0,u1,z,mat,s0=-110,s1=440,d=1.0,nm='rib'):
        S_=np.arange(s0,s1,d); A,B_=R_.at(S_,u0,z),R_.at(S_,u1,z); n=len(S_); return mesh(nm,np.vstack([A,B_]),[(i,i+1,n+i+1,n+i) for i in range(n-1)],mat)
    def extrude(R_,prof,mat,s0,s1,d=1.0,nm='ext',smooth=True):
        S_=np.arange(s0,s1,d); m=len(prof); P=np.stack([R_.at(S_,u,z) for u,z in prof],1).reshape(-1,3); return mesh(nm,P,[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(len(S_)-1) for j in range(m-1)],mat,None,smooth)
CL=-7.2; RAIL=5.1
def prof(a,u):   # height of the land beside the road
    n=noise.noise((a*.05,u*.07,1.0)); f=noise.fractal((a*.11,u*.13,4.0),1,2.1,5)
    if u<CL: d=CL-u; c=17*ss((d+1.2*n)/(4.6+2*n)); return c*(1+.10*f)+max(0,d-5)*.55+f*min(1,d/2)*1.7
    if u>RAIL+1.0: d=u-RAIL-1.0; return -.82*d-.9*ss(d/2)+f*min(1,d/3)*1.5
    return -.10*ss((abs(u)-4.5)/.5)-(.16*exp(-abs((u+6.3)/.5)**2) if u<-5 else 0)
def landmat():
    m,t,n,p=nodes('mland'); g=n.new('ShaderNodeNewGeometry'); sp=n.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Normal'],sp.inputs[0]); Mt=_math(t); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,2.6); t.links.new(g.outputs['Position'],mp.inputs[0]); nn=nse(t,.55,10,mp.outputs[0],.68); rk=ramp(t,nn,[(.30,(.085,.065,.050)),(.48,(.23,.175,.130)),(.60,(.36,.285,.215)),(.74,(.52,.43,.33))]); gr_=ramp(t,nse(t,.9,8,g.outputs['Position'],.7),[(.30,(.035,.050,.016)),(.52,(.085,.095,.030)),(.72,(.20,.165,.070))]); q=Mt('ADD',sp.outputs[2],Mt('MULTIPLY',Mt('SUBTRACT',nn,.5),.7)); k=ramp(t,q,[(.55,(0,0,0)),(.72,(1,1,1))]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(k,mx.inputs[0]); t.links.new(rk,mx.inputs[6]); t.links.new(gr_,mx.inputs[7]); t.links.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=1
    b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=.28; t.links.new(nse(t,1.6,10,mp.outputs[0],.72),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); haze(m,MD,AIRM,.9); return m
_pm=[]
def pines():
    if not _pm: pinemats((.040,.085,.030),.9); haze(PM[1],MD,AIRM,.9); _pm.extend(pine(12,k,0,.45,'mp%d'%k) for k in(1,2,3))
    return _pm
def pass_(R_=None,s0=-60,s1=330,trees=True,rail=True,signs=True,seed=2):   # the whole mountainside
    R_=R_ or Path(); m=landmat(); S_=np.arange(s0-40,s1+30,1.6); U=np.unique(np.r_[np.linspace(-46,-14,18),np.linspace(-14,CL,24),np.linspace(CL,-4.4,8),np.linspace(-4.4,4.4,3),np.linspace(4.4,8,8),np.linspace(8,26,16),np.linspace(26,190,26)]); H=np.array([[prof(a,u)-.03 for u in U] for a in S_]); P=np.stack([R_.at(S_,u) for u in U],1); P[...,2]+=H; o=grid('mland',P[...,0],P[...,1],m); o.data.vertices.foreach_set('co',P.ravel()); o.data.update()
    asp=haze(rough('masp',(.060,.060,.064),(.125,.120,.116),1.1,.85,.35),MD,AIRM,.9); yl=haze(flat('my',(.72,.46,.03),.6),MD,AIRM,.9); wl=haze(flat('mw',(.66,.66,.63),.6),MD,AIRM,.9); R_.ribbon(-4.5,4.5,0,asp,s0,s1,nm='asp'); [R_.ribbon(u-.06,u+.06,.012,yl,s0,s1) for u in(-.14,.14)]; [R_.ribbon(u-.07,u+.07,.012,wl,s0,s1) for u in(-3.9,3.9)]
    if rail:
        g=haze(flat('grl',(.46,.48,.50),.38,.75),MD,AIRM,.9); pg=haze(rough('gps',(.11,.08,.055),(.20,.15,.11),6,.9,.4),MD,AIRM,.9); pr=[(RAIL,.42),(RAIL-.06,.47),(RAIL-.06,.52),(RAIL,.575),(RAIL-.06,.63),(RAIL-.06,.68),(RAIL,.73)]; R_.extrude(pr,g,s0,s1,nm='rail')
        pm=box((0,0,.38),(.16,.20,.86),pg); pm.location=(0,0,-60)
        for a in np.arange(s0,s1,2.6): q=bpy.data.objects.new('gp',pm.data); s.collection.objects.link(q); q.location=R_.at(a,RAIL+.13,.34); q.rotation_euler=(0,0,rad(R_.head(a)))
    if trees:
        R=random.Random(seed); pts=[]
        for i in range(620):
            a=R.uniform(s0-30,s1+20); u=R.uniform(-44,-14) if i%3==0 else RAIL+6+150*R.random()**1.5; p=R_.at(a,u); pts.append((p[0],p[1],p[2]+prof(a,u)-.5))
        plant(pines(),pts,seed,(.55,1.15))
    far_(R_); return R_
def far_(R_,c=None):   # valley floor and ranges behind it
    c=c if c is not None else R_.at(150); m,t,n,p=nodes('mfar'); g=n.new('ShaderNodeNewGeometry'); sp=n.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Position'],sp.inputs[0]); Mt=_math(t); q=Mt('MULTIPLY_ADD',nse(t,.006,8,g.outputs['Position'],.66),420,Mt('SUBTRACT',sp.outputs[2],210)); t.links.new(ramp(t,Mt('DIVIDE',Mt('ADD',q,200),1000),[(.05,(.030,.055,.022)),(.34,(.045,.070,.035)),(.42,(.17,.15,.13)),(.60,(.26,.24,.23)),(.68,(.75,.78,.84))]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=1; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=14; t.links.new(nse(t,.03,10,g.outputs['Position'],.7),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); haze(m,5200,AIRM,.92)
    A=np.linspace(0,2*pi,260); r_=np.r_[np.linspace(150,900,18),np.linspace(950,5200,64)]; X,Y=np.outer(r_,np.cos(A))+c[0],np.outer(r_,np.sin(A))+c[1]; Z=np.array([[-175+20*noise.noise((x*.004,y*.004,1))+ss((d-700)/1900)*1150*(.10+max(0,.42+.85*noise.multi_fractal((x*.00062,y*.00062,2.7),.9,2.1,8)-.95*.5)*.62) for x,y in zip(xr,yr)] for d,xr,yr in zip(r_,X,Y)]); o=grid('mfar',X,Y,m); o.data.vertices.foreach_set('co',np.stack([X,Y,Z],-1).ravel()); o.data.update(); return o
def signpost(p,rz,kind='curve',k=1.0):   # yellow diamond or arrow board; drawn shapes, no real sign copied
    e=empty('sign'); e.location=p; e.rotation_euler=(0,0,rad(rz)); yl=flat('sy',(.90,.52,.015),.5); bk=flat('sbk',(.012,.012,.013),.6); st=flat('sst',(.34,.35,.36),.5,.6); cyl((0,.05,-.6),(0,.05,2.6*k),.04,st,e)
    if kind=='chev': box((0,0,1.9*k),(.72*k,.03,.90*k),yl,e,.01); [mesh('cv',[(-.16*k,-.02,(1.9+.34*a)*k),(.04*k,-.02,(1.9+.34*a)*k),(.24*k,-.02,1.9*k),(.04*k,-.02,1.9*k)],[(0,1,2,3)],bk,e) for a in(-1,1)]; return e
    o=box((0,0,2.25*k),(.98*k,.03,.98*k),yl,e,.03); o.rotation_euler=(0,pi/4,0); z0=2.25*k
    if kind=='steep':   # a lorry on a slope
        mesh('sl',[(-.46*k,-.02,z0+.06*k),(.46*k,-.02,z0-.24*k),(-.46*k,-.02,z0-.24*k)],[(0,1,2)],bk,e); q=empty('tk'); q.parent=e; q.location=(0,-.022,z0+.02*k); q.rotation_euler=(0,rad(18),0); box((-.07*k,0,.12*k),(.32*k,.006,.20*k),bk,q); box((.16*k,0,.08*k),(.10*k,.006,.13*k),bk,q); [cyl((x*k,-.004,0),(x*k,.004,0),.035*k,bk,q,20) for x in(-.17,-.06,.16)]
    else: tube([(-.14*k,-.03,z0-.34*k),(-.14*k,-.03,z0+.02*k),(-.05*k,-.03,z0+.16*k),(.12*k,-.03,z0+.18*k)],.045*k,bk,e,24); mesh('ah',[(.34*k,-.03,z0+.18*k),(.10*k,-.03,z0+.34*k),(.10*k,-.03,z0+.02*k)],[(0,1,2)],bk,e)
    return e
# ---------- driving
def drive(C,R_,f,a,u=-2.0,yaw=0,roll=0,dz_=0,spin=True,jit=1):   # put the car at s=a; returns the matrix from car to world
    t=f/FPS; C.e.location=R_.at(a,u,.012+dz_+.006*sin(t*27)*jit); q=M.Rotation(rad(R_.head(a)),4,'Z')@M.Rotation(math.atan(R_.g),4,'X')@M.Rotation(rad(yaw),4,'Z')@M.Rotation(rad(roll+.25*sin(t*19)*jit),4,'Y'); C.e.rotation_mode='XYZ'; C.e.rotation_euler=q.to_euler('XYZ',C.e.rotation_euler); key(C.e,f,'location','rotation_euler')
    if spin is not None:
        for i,w in enumerate(C.wheels): w.rotation_euler=((-a/.33 if spin is True or i<2 else spin),0,0); key(w,f,'rotation_euler')
    return M.LocRotScale(C.e.location,C.e.rotation_euler.to_quaternion(),None)
def drv(t,rf=(.25,-.60,.45),lf=(.51,-.58,.45),la=None,ra=None,look=(0,0,0),tor=(0,0,0),lean=(0,0,0),curl=.75,x=.38,y=.16,z=.575,el=None,rt=(-.06,-.8,.35)):   # like sit(), with each foot placed
    o=np.array((x,y,z-RHZ)); L=lambda p:tuple(np.array(p,float)-o); la=la or (x+.165,-.27,.93); ra=ra or (x-.165,-.27,.93)
    return body((-13+lean[0],lean[1],lean[2]),(4+tor[0],tor[1],tor[2]),(6+look[0],look[1],look[2]),L(la),L(ra),L(lf),L(rf),curl=curl,kn=[(.22,-3,2.4),(-.22,-3,2.4)],el=el or [(.55,.1,.3+RHZ-.2),(-.55,.1,.3+RHZ-.2)],toes=[(.06,-.8,.35),rt]),M.Translation(o)
class Controls:   # three pedals, stick and handbrake inside the car
    def __init__(K,C):
        e=C.e; al=flat('pal',(.50,.52,.54),.3,.8); bk=flat('pbk',(.02,.02,.022),.55); rb=flat('prb',(.035,.035,.04),.8); rd=flat('hbr',(.70,.03,.02),.35); K.P={}
        for nm,x,w in(('clutch',.52,.085),('brake',.335,.105),('gas',.215,.060)):
            p=empty(nm); p.parent=e; p.location=(x,-.80,.80); tube([(0,0,0),(0,.02,-.14),(0,.055,-.27)],.011,al,p,16); h=.075 if nm!='gas' else .15; q=box((0,.066,-.29),(w,.018,h),bk,p,.006); [box((0,.077,-.29+(i-1.5)*h/4.4),(w*.84,.006,h/9),al if nm=='brake' else rb,p,.002) for i in range(4)]; K.P[nm]=p
        g=K.g=empty('gear'); g.parent=e; g.location=(0,-.40,.55); cyl((0,0,0),(0,.01,.17),.009,al,g); bpy.ops.mesh.primitive_uv_sphere_add(radius=.030,location=(0,.012,.190),segments=32,ring_count=20); o=bpy.context.object; o.data.materials.append(bk); bpy.ops.object.shade_smooth(); o.parent=g; o.scale=(1,1,1.15); bpy.ops.mesh.primitive_cone_add(radius1=.075,radius2=.014,depth=.10,location=(0,-.40,.60),vertices=32); o=bpy.context.object; o.data.materials.append(flat('boot_',(.03,.03,.033),.8)); o.parent=e; bpy.ops.object.shade_smooth()
        h=K.h=empty('hb'); h.parent=e; h.location=(0,.06,.60); tube([(0,0,0),(0,-.10,.012),(0,-.16,.020)],.013,al,h,16); tube([(0,-.14,.018),(0,-.30,.036)],.021,bk,h,16); cyl((0,-.30,.036),(0,-.318,.038),.012,rd,h,20); soft_((0,.03,.575),(.09,.22,.05),bk,e,.02); K.btn=rd
    def pedal(K,f,nm,a): K.P[nm].rotation_euler=(rad(-a),0,0); key(K.P[nm],f,'rotation_euler')   # a: degrees pressed
    def gear(K,f,x,y): K.g.rotation_euler=(rad(-y),rad(x),0); key(K.g,f,'rotation_euler')   # y>0 forward
    def hand(K,f,a): K.h.rotation_euler=(rad(-a),0,0); key(K.h,f,'rotation_euler'); A=rad(a); q=lambda d,z:np.array((0,.06-d*cos(A)+(-z*sin(A))*-1*0,.60+d*sin(A)+z*cos(A))); return q   # q(d,z): a point d along the lever
def cabin_(e=1,col=(1,.90,.76)): C.ws.hide_render=True; [setattr(o,'hide_render',True) for o in C.win.values()]; lamp((.25,-.75,1.40),8*e,.35,(54,0,12),col,C.e); lamp((-.55,-.3,1.38),5*e,.35,(35,-30,0),(.78,.88,1),C.e); [setattr(PB(bpy.data.materials[n]).inputs['Emission Strength'],'default_value',v) for n,v in(('scr',.03),('dial',.15))]; [setattr(PB(bpy.data.materials[n]).inputs['Base Color'],'default_value',(.010,.012,.015,1)) for n in('scr','dial')]
def wsmoke(C,F,pts,n=9,v=7,size=(.25,1.3),life=.8,col=(.72,.72,.74),al=.55,on=lambda t:1,seed=2):   # smoke streaming from the wheels (car space)
    R=random.Random(seed); S=[cloudmat(i,col,1.0,al) for i in range(4)]
    for j,p in enumerate(pts):
        for i in range(n):
            o=cloud(0,1,mat=S[(i+j)%4]); o.parent=C.e; a=R.uniform(.8,1.2); dx=R.gauss(0,.25)+(.5 if p[0]>0 else -.5)*.7
            for f in range(-1,F+2):
                u=((f/FPS+life*i/n)%life)/life; q=(size[0]+(size[1]-size[0])*u)*a*min(1,u*8)*min(1,(1-u)*2.4)*on(f/FPS-u*life*.5); o.location=(p[0]+dx*u,p[1]+v*u*life,p[2]+.9*u); o.scale=(q+1e-4,q+1e-4,1); key(o,f,'location','scale')
            for c in curves(o):
                K=c.keyframe_points
                for k0,k1 in zip(K,list(K)[1:]): k0.interpolation='CONSTANT' if (c.data_path=='location' and c.array_index==1 and k1.co.y<k0.co.y) else 'LINEAR'
# ---------- the brake system, as if made of glass. Pedal top left, pipe down the right, disc below. Seen from -Y.
class Hydra:
    def __init__(H,F,bub=0,bx=None,seed=3):
        H.F=F; gl=veil('hgl',(.62,.80,1.0),.16,.9); st=flat('hst',(.50,.52,.55),.28,.9); dk=flat('hdk',(.045,.048,.055),.45,.5); H.fl=veil('hfl',(1.0,.33,.0),.88,.45); rub=flat('hrb',(.02,.02,.022),.7)
        H.x0,H.x1,H.z,H.r=-1.05,.95,1.55,.34; cyl((H.x0,0,H.z),(H.x1,0,H.z),H.r+.05,gl,None,48); [cyl((x-.05,0,H.z),(x+.05,0,H.z),H.r+.10,st,None,48) for x in(H.x0,H.x1)]
        bpy.ops.mesh.primitive_cylinder_add(radius=H.r,depth=1,vertices=48,rotation=(0,pi/2,0)); H.f=bpy.context.object; bpy.ops.object.transform_apply(rotation=True); H.f.data.materials.append(H.fl); bpy.ops.object.shade_smooth_by_angle()
        H.p=empty('pist'); cyl((-.10,0,0),(.06,0,0),H.r-.01,st,H.p,48); cyl((-.06,0,0),(-.02,0,0),H.r+.005,rub,H.p,48); cyl((-1.56,0,0),(-.08,0,0),.075,st,H.p,24)
        P=[(H.x1,0,H.z),(1.28,0,H.z-.02),(1.42,0,H.z-.22),(1.42,0,.3),(1.42,0,-.55),(1.34,0,-.74),(1.10,0,-.78),(.80,0,-.78)]; tube(P,.085,gl,None,60); tube(P,.060,H.fl,None,60)
        pv=H.pd=empty('hpd'); pv.location=(-2.25,0,2.95); tube([(0,0,0),(-.02,0,-.7),(.05,0,-1.40)],.07,dk,pv,20); box((-.06,0,-1.48),(.12,.55,.50),dk,pv,.03); [box((-.135,0,-1.62+.11*i),(.03,.46,.05),rub,pv,.01) for i in range(4)]; cyl((0,-.14,0),(0,.14,0),.11,dk,pv,28)
        # disc, pads, caliper
        d=H.d=empty('disc'); d.location=(0,0,-1.75); H.dm,t,n,p=nodes('dsc'); p.inputs['Base Color'].default_value=(.42,.43,.45,1); p.inputs['Metallic'].default_value=.85; p.inputs['Roughness'].default_value=.34; p.inputs['Emission Color'].default_value=(1,.13,.012,1); p.inputs['Emission Strength'].default_value=0; bpy.ops.mesh.primitive_torus_add(major_radius=.80,minor_radius=.30,major_segments=96,minor_segments=4,rotation=(0,pi/2,0)); o=bpy.context.object; bpy.data.objects.remove(o)
        cyl((-.07,0,0),(.07,0,0),1.15,H.dm,d,96); cyl((-.10,0,0),(.16,0,0),.50,st,d,48); cyl((-.12,0,0),(.24,0,0),.20,dk,d,32)
        for i in range(30): a=2*pi*i/30+(i%3)*.03; r_=.66+.15*(i%3); [cyl((x*.071,r_*cos(a),r_*sin(a)),(x*.0745,r_*cos(a),r_*sin(a)),.034,dk,d,14) for x in(-1,1)]
        for i in range(5): a=2*pi*i/5; cyl((.16,.34*cos(a),.34*sin(a)),(.24,.34*cos(a),.34*sin(a)),.05,st,d,12)
        H.pads=[]; pm,t,n,p=nodes('padm'); H.pm=pm; p.inputs['Base Color'].default_value=(.10,.09,.085,1); p.inputs['Roughness'].default_value=.9; p.inputs['Emission Color'].default_value=(1,.15,.02,1); p.inputs['Emission Strength'].default_value=0
        for sg in(-1,1): e=empty('pad'); e.location=(0,0,0); box((sg*.17,-.05,-.86),(.14,.66,.42),pm,e,.02); box((sg*.27,-.05,-.86),(.06,.70,.46),st,e,.02); H.pads.append((e,sg))
        red=flat('hcal',(.62,.030,.020),.32,.2,coat=1); H.ps=empty('cps'); cyl((.30,0,-.78),(.46,0,-.78),.17,st,H.ps,36); cyl((.44,0,-.78),(.80,0,-.78),.20,H.fl,None,36); cyl((.42,0,-.78),(.84,0,-.78),.235,gl,None,36); box((0,.10,-.43),(1.10,.62,.20),red,None,.05); box((-.46,.10,-.74),(.20,.62,.52),red,None,.05); box((.60,.33,-.74),(.50,.16,.52),red,None,.05)
        R=random.Random(seed); H.B=[]; bm,t,n,p=nodes('hbb'); n.clear(); lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.45; Mt=_math(t); a=Mt('ADD',Mt('MULTIPLY',Mt('POWER',lw.outputs['Facing'],1.4),.95),.16); em=n.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.97,.90,1); em.inputs[1].default_value=1.7; tr=n.new('ShaderNodeBsdfTransparent'); x=n.new('ShaderNodeMixShader'); t.links.new(a,x.inputs[0]); t.links.new(tr.outputs[0],x.inputs[1]); t.links.new(em.outputs[0],x.inputs[2]); ou=n.new('ShaderNodeOutputMaterial'); t.links.new(x.outputs[0],ou.inputs[0])
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=24,ring_count=14); sp=bpy.context.object; sp.data.materials.append(bm); bpy.ops.object.shade_smooth(); sp.location=(0,0,-90)
        for i in range(bub):
            o=bpy.data.objects.new('bb',sp.data); s.collection.objects.link(o); w=R.random(); r=R.uniform(.035,.115); a=R.uniform(0,6.28); q=(H.r-r-.02)*R.random()**.5; H.B.append((o,'c',R.random(),q*cos(a),q*sin(a),r,R.uniform(0,1),R.uniform(0,6)))
        for i in range(bub//2): o=bpy.data.objects.new('bp',sp.data); s.collection.objects.link(o); H.B.append((o,'p',i/(bub//2),0,0,R.uniform(.022,.046),R.uniform(0,1),R.uniform(0,6)))
        pp=np.array([keys(x_,[(i/7,np.array(q)) for i,q in enumerate(P)]) for x_ in np.linspace(0,1,80)]); H.path=pp
    def set(H,f,push=0,close=0,spin=0,heat=0,bub=0):   # push 0-1: piston travel; close 0-1: pads; bub 0-1: how many bubbles are there
        t=f/FPS; px=H.x0+.35+1.0*push; H.p.location=(px,0,H.z); key(H.p,f); L=H.x1-px-.06; H.f.location=(px+.06+L/2,0,H.z); H.f.scale=(L,1,1); key(H.f,f,'location','scale'); a=math.atan((1.0*push)/1.40); H.pd.rotation_euler=(0,-a,0); key(H.pd,f,'rotation_euler')
        for e,sg in H.pads: e.location=(sg*.085*(1-close),0,0); key(e,f)
        H.ps.location=(.085*(1-close),0,0); key(H.ps,f); H.d.rotation_euler=(spin,0,0); key(H.d,f,'rotation_euler')
        for m,k in((H.dm,1.15),(H.pm,.45)): q=PB(m).inputs['Emission Strength']; q.default_value=k*heat; q.keyframe_insert('default_value',frame=f)
        for o,kd,w,y,z,r,th,ph in H.B:
            k=ss((bub-th*.9)/.10)
            if kd=='c': sq=1-.45*push; o.location=(px+.06+r+(L-2*r)*((w+.02*sin(t*3+ph))%1),y,H.z+z+.02*sin(t*5+ph)); o.scale=(r*k*sq,r*k*(.6+.4*sq),r*k*(.6+.4*sq))
            else: q=H.path[int(((w-t*.10)%1)*79)]; o.location=q; o.scale=(r*k,)*3
            key(o,f,'location','scale')
def lab(bg=((.030,.045,.070),(.10,.14,.19))):   # a plain dark room for the see-through parts
    c=_t.nodes.new('ShaderNodeTexCoord'); q=_t.nodes.new('ShaderNodeSeparateXYZ'); _t.links.new(c.outputs['Window'],q.inputs[0]); _t.links.new(ramp(_t,q.outputs[1],[(0,bg[0]),(.5,bg[1]),(1,bg[0])]),BG.inputs[0]); BG.inputs[1].default_value=1; lamp((-3.5,-5,4),420,2.5,(50,0,-35),(1,.95,.88)); lamp((4,-3,1),260,2.2,(80,0,55),(.70,.85,1)); lamp((0,4,3),240,2,(-60,0,180),(.8,.9,1))
# ---------- lorry
def lorry(col=(.05,.16,.34),box_=(.72,.72,.70)):   # a long-nosed lorry, 15 m, drives toward -Y
    L=Car(); e=L.e=empty('lorry'); pt=flat('lpt',col,.30,.1,coat=1); bx=rough('lbx',tuple(c*.86 for c in box_),box_,1.2,.45,.05); bk=flat('lbk',(.018,.018,.02),.6); ch=flat('lch',(.62,.63,.65),.2,1); gl=flat('lgl',(.02,.03,.04),.06,coat=1); rb=flat('lrb',(.016,.016,.017),.85); hl=flat('lhl',(1,.96,.86),.1,em=5); am=flat('lam',(1,.35,.02),.3,em=2)
    soft_((0,-5.3,1.45),(1.75,2.0,1.35),pt,e,.16); soft_((0,-3.65,2.05),(2.35,1.5,2.5),pt,e,.14); soft_((0,-2.5,2.35),(2.35,1.2,3.1),pt,e,.14); soft_((0,-4.38,2.72),(2.05,.10,.72),gl,e,.05,(-10,0,0)); [soft_((x*1.17,-3.75,2.65),(.05,.85,.68),gl,e,.03) for x in(-1,1)]; box((0,-6.32,1.45),(1.2,.06,1.1),ch,e,.03); [box((x,-6.36,1.45),(.035,.03,1.0),bk,e) for x in np.linspace(-.5,.5,11)]; soft_((0,-6.45,.62),(2.4,.35,.42),ch,e,.08)
    for x in(-1,1): soft_((x*.98,-5.75,1.05),(.55,1.3,.42),pt,e,.16); soft_((x*.95,-6.42,1.12),(.34,.10,.24),hl,e,.05); cyl((x*1.28,-2.9,.9),(x*1.28,-2.9,4.35),.085,ch,e,20); soft_((x*1.45,-4.35,2.55),(.10,.16,.62),ch,e,.04); cyl((x*.95,-2.9,.72),(x*.95,-4.2,.72),.30,ch,e,28)
    [box((x,-2.95,3.93),(.16,.08,.06),am,e) for x in(-.8,-.4,0,.4,.8)]; box((0,2.9,2.55),(2.5,10.6,2.7),bx,e,.04); [box((x*1.26,2.9,z),(.03,10.6,.10),ch,e) for x in(-1,1) for z in(1.22,3.88)]; [box((x*1.257,-2.2+.62*i,2.55),(.012,.02,2.55),flat('lrv',(.50,.50,.49),.5),e) for x in(-1,1) for i in range(17)]; box((0,2.0,1.02),(1.1,12,.25),bk,e); L.wheels=[]
    for y in(-5.55,-1.9,-.8,6.3,7.4):
        for x in(-1,1):
            w=empty('lw'); w.parent=e; w.location=(x*1.04,y,.52); bpy.ops.mesh.primitive_torus_add(major_radius=.36,minor_radius=.16,major_segments=44,minor_segments=14,rotation=(0,pi/2,0)); o=bpy.context.object; o.scale=(1.15,1,1); o.data.materials.append(rb); bpy.ops.object.shade_smooth(); o.parent=w; cyl((x*-.10,0,0),(x*.10,0,0),.27,ch,w,32); cyl((x*.09,0,0),(x*.17,0,0),.10,ch,w,20); [cyl((x*.10,.18*cos(a),.18*sin(a)),(x*.125,.18*cos(a),.18*sin(a)),.022,bk,w,8) for a in np.linspace(0,2*pi,9)[:-1]]; L.wheels.append(w)
    return L
# ---------- the escape ramp: gravel climbing straight on (-Y) while the road bends away downhill to the right (-X)
UP=.13
def rpx(y): d=max(0,-y-6); return -d*d/150.   # where the main road goes
def rz_(x,y):   # ground height
    d=max(0,-y); g=ss((x+5.2-.0)/2.2) if y<0 else 0; up=UP*d; dn=-GR*d; w=ss((x-max(rpx(y)+4.9,-9))/max(1.5,(-4.2-max(rpx(y)+4.9,-9)))) if y<-4 else 1; n=noise.fractal((x*.09,y*.09,2),1,2.1,5)
    base=dn+(up-dn)*w if y<0 else -GR*y*-1*-1; base=base if y<0 else GR*y
    if x>6.5: base+=(x-6.5)*.42*ss((x-6.5)/4)+n*1.3*ss((x-6.5)/3)
    if x<rpx(y)-5.5: q=rpx(y)-5.5-x; base-=.62*q*ss(q/3)+n*ss(q/3)*.8
    return base
def rampland(F=0,trees=True,peb=True):
    m=landmat(); X,Y=np.meshgrid(np.r_[np.linspace(-90,-16,30),np.linspace(-15.5,14,90),np.linspace(15,60,20)],np.r_[np.linspace(-130,-40,46),np.linspace(-39.4,30,112),np.linspace(32,70,14)]); o=grid('rland',X,Y,m); Z=np.array([[rz_(x,y)-.05 for x,y in zip(a,b)] for a,b in zip(X,Y)]); o.data.vertices.foreach_set('co',np.stack([X,Y,Z],-1).ravel()); o.data.update()
    def rib(fx0,fx1,z,mt,y0,y1,nx=2,nm='rr',zf=None):
        ys=np.arange(y0,y1,.8); v=[(fx0(y)+(fx1(y)-fx0(y))*i/(nx-1),y,(zf or (lambda x,y:(-GR*max(0,-y) if y<0 else GR*y)))(fx0(y)+(fx1(y)-fx0(y))*i/(nx-1),y)+z) for y in ys for i in range(nx)]; return mesh(nm,v,[(j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1) for j in range(len(ys)-1) for i in range(nx-1)],mt,None,True)
    asp=haze(rough('rasp',(.060,.060,.064),(.125,.120,.116),1.1,.85,.35),MD,AIRM,.9); yl=haze(flat('my',(.72,.46,.03),.6),MD,AIRM,.9); wl=haze(flat('mw',(.66,.66,.63),.6),MD,AIRM,.9); rib(lambda y:rpx(y)-4.6,lambda y:rpx(y)+4.6,.03,asp,-64,66); [rib(lambda y,q=q:rpx(y)+q-.06,lambda y,q=q:rpx(y)+q+.06,.045,yl,-64,66) for q in(-.14,.14)]; rib(lambda y:rpx(y)-4.0,lambda y:rpx(y)-3.88,.045,wl,-64,66); rib(lambda y:3.88,lambda y:4.0,.045,wl,2,66)
    gv,t,n,p=nodes('gravel'); g=n.new('ShaderNodeNewGeometry').outputs['Position']; vo=n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=17; t.links.new(g,vo.inputs['Vector']); sx=n.new('ShaderNodeSeparateXYZ'); t.links.new(vo.outputs['Color'],sx.inputs[0]); t.links.new(ramp(t,sx.outputs[0],[(0,(.23,.20,.17)),(.5,(.42,.38,.33)),(1,(.64,.59,.52))]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=1; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=.06; b.invert=True; t.links.new(vo.outputs['Distance'],b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); haze(gv,MD,AIRM,.9)
    zf=lambda x,y:UP*max(0,-y)+.05*noise.noise((x*1.6,y*.9,3)) if y<0 else GR*y; rib(lambda y:-3.6+0*y,lambda y:4.4,.06,gv,-110,1.2,34,'grv',lambda x,y:zf(x,y)-(2.2 if x<-3.5 or x>4.3 else 0)); [[box((x,y,UP*max(0,-y)+.35),(.28,.28,.9),haze(rough('rpst',(.30,.06,.04),(.45,.10,.07),5,.7,.3),MD,AIRM,.9) if 0 else flat('rpo',(.80,.25,.02),.6)) for y in np.arange(-105,-6,6)] for x in(-4.0,4.9)]
    if trees: R=random.Random(5); pts=[]; [pts.append((x,y,rz_(x,y)-.4)) for x,y in [(R.uniform(10,58),R.uniform(-125,60)) for _ in range(190)]+[(rpx(y)-R.uniform(13,75),y) for y in [R.uniform(-125,60) for _ in range(150)]]+[(R.uniform(-30,30),R.uniform(-150,-113)) for _ in range(70)]]; plant(pines(),pts,3,(.6,1.15))
    R_=Path(); far_(R_,np.array((0,-60,0)))
def pebbles(F,fn,n=340,v=5,seed=3,life=.55,size=(.018,.060),drift=(0,0,0)):   # stones thrown from a moving point
    R=random.Random(seed); ms=[flat('pb%d'%i,c,.95) for i,c in enumerate(((.42,.38,.33),(.60,.55,.48),(.26,.23,.20)))]; src=[]
    for m in ms: bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1,location=(0,0,-80)); o=bpy.context.object; o.data.materials.append(m); src.append(o.data); [setattr(q,'co',q.co*(1+.35*noise.noise(q.co*1.9+V((seed,0,0))))) for q in o.data.vertices]
    for i in range(n):
        o=bpy.data.objects.new('pb',R.choice(src)); s.collection.objects.link(o); q=R.uniform(*size); o.scale=(q,)*3; te=R.uniform(-life,F/FPS); p0=fn(te,i); d=np.array((R.gauss(0,.45),R.gauss(.1,.5),R.uniform(.35,1.1)))*v*R.uniform(.4,1)+np.array(drift)
        for f in range(-1,F+2): u=f/FPS-te; on=0<u<life; o.location=p0+d*u-np.array((0,0,4.9*u*u)) if on else (0,0,-80); o.hide_render=not on; o.rotation_euler=(u*9+i,u*7,0); key(o,f,'location','rotation_euler'); o.keyframe_insert('hide_render',frame=f)
def ghost(C,col=(.25,.60,1.0),k=1.6):   # the car's skin turned to glass
    m=bpy.data.materials.new('ghost'); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; Mt=_math(t); a=Mt('ADD',Mt('MULTIPLY',lw.outputs['Facing'],.55),.07); em=n.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=k; tr=n.new('ShaderNodeBsdfTransparent'); x=n.new('ShaderNodeMixShader'); t.links.new(a,x.inputs[0]); t.links.new(tr.outputs[0],x.inputs[1]); t.links.new(em.outputs[0],x.inputs[2]); o=n.new('ShaderNodeOutputMaterial'); t.links.new(x.outputs[0],o.inputs[0])
    for ob in [C.hull]+[c for c in C.e.children if c.type=='MESH' and c.data.materials and c.data.materials[0].name.split('.')[0] in('paint','lgt')]: ob.data.materials.clear(); ob.data.materials.append(m)
    return m
