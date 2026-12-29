"""Tornado country: a spinning funnel under a dark cloud base, fields, a highway with an overpass and a ditch, flying boards, wind in the grass. Used by tornado.py."""
AIRC=(.36,.40,.33); HB=110.
def storm(sun=(58,0,28),e=2.6,low=(.50,.54,.42),top=(.10,.125,.12)):   # bright strip at the horizon, dark above, low warm sun from the camera's side
    c=_t.nodes.new('ShaderNodeTexCoord'); q=_t.nodes.new('ShaderNodeSeparateXYZ'); _t.links.new(c.outputs['Generated'],q.inputs[0]); _t.links.new(ramp(_t,q.outputs[2],[(0,low),(.06,low),(.32,top)]),BG.inputs[0]); BG.inputs[1].default_value=.95
    bpy.ops.object.light_add(type='SUN',rotation=[rad(a) for a in sun]); l=bpy.context.object.data; l.energy=e; l.angle=.12; l.color=(1,.93,.80)
def _math(t): 
    def f(op,a,b=None,c=None):
        q=t.nodes.new('ShaderNodeMath'); q.operation=op
        for i,x in enumerate((a,b,c)):
            if x is None: continue
            if hasattr(x,'links'): t.links.new(x,q.inputs[i])
            else: q.inputs[i].default_value=x
        return q.outputs[0]
    return f
def funnel_mat(F,spin,k,seed,dark,al):
    m=bpy.data.materials.new('funnel'); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); Mt=_math(t); a=n.new('ShaderNodeAttribute'); a.attribute_name='sw'; r=n.new('ShaderNodeVectorRotate'); r.rotation_type='Z_AXIS'; t.links.new(a.outputs['Vector'],r.inputs['Vector'])
    for f in(-1,F+1): r.inputs['Angle'].default_value=-spin*f/FPS; r.inputs['Angle'].keyframe_insert('default_value',frame=f)
    for q in(t.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if hasattr(t.animation_data.action,'layers') else t.animation_data.action.fcurves): [setattr(p,'interpolation','LINEAR') for p in q.keyframe_points]
    mp=n.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(seed*3.7,seed,0); t.links.new(r.outputs[0],mp.inputs[0]); no=nse(t,k,9,mp.outputs[0],.62); col=ramp(t,no,[(.30,tuple(c*.35*dark for c in(.17,.165,.15))),(.52,tuple(c*dark for c in(.20,.195,.175))),(.72,tuple(c*dark for c in(.50,.49,.43)))])
    g=n.new('ShaderNodeNewGeometry'); d=n.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; t.links.new(g.outputs['Normal'],d.inputs[0]); d.inputs[1].default_value=(-.45,-.85,.25); lt=Mt('MULTIPLY_ADD',d.outputs['Value'],.42,.62); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; t.links.new(col,mx.inputs[6]); t.links.new(lt,mx.inputs[7]); e=n.new('ShaderNodeEmission'); t.links.new(mx.outputs[2],e.inputs[0]); e.inputs[1].default_value=1.15
    lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; f_=Mt('SUBTRACT',1,lw.outputs['Facing']); z=n.new('ShaderNodeAttribute'); z.attribute_name='fade'; q=Mt('MULTIPLY_ADD',Mt('SUBTRACT',no,.5),1.5,Mt('MULTIPLY',f_,1.9)); A=Mt('MULTIPLY',ramp(t,q,[(.18,(0,)*3),(.75,(1,)*3)]),Mt('MULTIPLY',z.outputs['Fac'],al)); tr=n.new('ShaderNodeBsdfTransparent'); x=n.new('ShaderNodeMixShader'); t.links.new(A,x.inputs[0]); t.links.new(tr.outputs[0],x.inputs[1]); t.links.new(e.outputs[0],x.inputs[2]); o=n.new('ShaderNodeOutputMaterial'); t.links.new(x.outputs[0],o.inputs[0]); return m
def twister(F,p=(0,120),r0=8,r1=46,spin=2.6,v=(0,0),H=HB,lean=(16,6),dark=1.0,dustn=34,ceil=True,seed=0,deb=26,dcol=(.27,.215,.145)):   # returns the empty that carries it
    e=empty('tw'); nz_,na=64,72
    for f in(-1,F+1): e.location=(p[0]+v[0]*f/FPS,p[1]+v[1]*f/FPS,0); key(e,f)
    linear(e)
    for sh,(kr,sp_,sc,al) in enumerate(((1.0,1.0,2.3,.95),(1.32,.72,1.8,.50),(1.75,.5,1.5,.28))):
        co=[];sw=[];fd=[]
        for i in range(nz_+1):
            u=i/nz_; z=H*u; r=(r0*(1-.25*sin(pi*min(1,u*2.2)))+(r1-r0)*u**2.6+r1*1.6*max(0,(u-.86)/.14)**2)*kr; cx,cy=lean[0]*(u**1.6)+2.2*sin(u*7),lean[1]*u**1.5+1.5*cos(u*6)
            for j in range(na): a=2*pi*j/na; b=a+u*5.0; co.append((cx+r*cos(a),cy+r*sin(a),z)); sw.append((cos(b),sin(b),u*3.2)); fd.append(min(1,u*14+.35)*(1 if u<.93 else max(0,1-(u-.93)/.07)))
        q=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nz_) for j in range(na)]; o=mesh('fun',co,q,funnel_mat(F,spin*sp_,sc,seed+sh,dark,al),e,True); a=o.data.attributes.new('sw','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.array(sw,'f').ravel()); a=o.data.attributes.new('fade','FLOAT','POINT'); a.data.foreach_set('value',np.array(fd,'f')); o.visible_shadow=False; o.visible_diffuse=False
    if ceil: cloudbase(F,(lean[0],lean[1]),e,H,r1)
    R=random.Random(seed+3)
    for i in range(dustn):   # the dirty skirt around the foot
        o=cloud(i,1,dcol,.80*dark,.85); o.parent=e; a0=R.uniform(0,6.28); rr=r0*R.uniform(.7,2.0); h=R.uniform(.05,.75)*r0; sz=r0*R.uniform(1.5,2.9); w_=spin*R.uniform(.35,.6)
        for f in range(-1,F+2): a=a0+w_*f/FPS; o.location=(rr*cos(a),rr*sin(a),h+.12*r0*sin(a*2+i)); o.scale=(sz,sz,1); key(o,f,'location','scale')
    M_=boardmats()
    for i in range(deb):
        o=box((0,0,0),(R.uniform(1.0,3.6),R.uniform(.25,1.3),.10),M_[i%len(M_)],e); a0=R.uniform(0,6.28); u=R.random()**1.3*.62; rr=(r0*1.25+(r1-r0)*u**2.6)*R.uniform(1.0,1.5); w_=spin*R.uniform(.55,.85); s_=[R.uniform(-5,5) for _ in range(3)]
        for f in range(-1,F+2): t=f/FPS; a=a0+w_*t; o.location=(rr*cos(a)+lean[0]*u**1.6,rr*sin(a)+lean[1]*u**1.5,2+u*H*.8+2*sin(a+i)); o.rotation_euler=[x*t for x in s_]; key(o,f,'location','rotation_euler')
    return e
def cloudbase(F,c=(0,0),par=None,H=HB,r1=46):
    m=bpy.data.materials.new('cbase'); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); g=objtex(t); mp=n.new('ShaderNodeMapping'); t.links.new(g,mp.inputs[0])
    for f in(-1,F+1): mp.inputs['Rotation'].default_value=(0,0,-.10*f/FPS); mp.inputs['Rotation'].keyframe_insert('default_value',frame=f)
    e=n.new('ShaderNodeEmission'); t.links.new(ramp(t,nse(t,.012,9,mp.outputs[0],.60),[(.32,(.030,.036,.036)),(.50,(.085,.098,.092)),(.68,(.20,.22,.19))]),e.inputs[0]); o=n.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],o.inputs[0]); haze(m,900,(.50,.54,.42),.95)
    v=[];q=[];nr,na=40,72
    for i in range(nr+1):
        r=10+1800*(i/nr)**2.2
        for j in range(na): a=2*pi*j/na; v.append((c[0]+r*cos(a),c[1]+r*sin(a),H*1.02-26*exp(-(r/(r1*2.4))**2)+7*noise.noise((r*.012*cos(a),r*.012*sin(a),1))*min(1,r/90)))
    q=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nr) for j in range(na)]; b=mesh('cbase',v,q,m,par,True); b.visible_shadow=b.visible_diffuse=False; return b
_bm=[]
def boardmats():
    if not _bm: _bm.extend([rough('bd1',(.16,.10,.055),(.34,.235,.14),6,.85,.3),rough('bd2',(.30,.27,.22),(.50,.46,.39),5,.85,.3),flat('bd3',(.50,.50,.48),.6),flat('bd4',(.22,.05,.035),.6)])
    return _bm
# ---------- the land
LAND=[True,True]
def hgt(x,y,bridge=None,ditch=None):
    bridge=LAND[0] if bridge is None else bridge; ditch=LAND[1] if ditch is None else ditch
    ax=abs(x); top=5.3*clamp((ax-7)/8); emb=clamp((top-max(0,abs(y)-6)/2)/5.3)*5.3 if bridge else 0; d=-1.25*exp(-abs((x-10.2)/1.55)**3) if ditch else 0
    return max(emb,0) if emb>.02 else d+.05*noise.noise((x*.35,y*.35,0))*clamp((ax-6)/2)
def land(bridge=True,ditch=True,road=True,col0=(.055,.075,.020),col1=(.17,.155,.055),D=420):
    LAND[:]=[bridge,ditch]; m,t,n,p=nodes('field'); g=n.new('ShaderNodeNewGeometry').outputs['Position']; t.links.new(ramp(t,nse(t,.22,9,g,.68),[(.32,col0),(.52,tuple((a+b)/2 for a,b in zip(col0,col1))),(.70,col1)]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=1; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.9; b.inputs['Distance'].default_value=.06; t.links.new(nse(t,7,6,g,.7),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); haze(m,D,AIRC,1)
    xs=np.unique(np.r_[np.linspace(-46,-16,16),np.linspace(-16,16,110),np.linspace(16,46,16)]); ys=np.unique(np.r_[np.linspace(-70,-22,24),np.linspace(-22,22,70),np.linspace(22,70,24)]); X,Y=np.meshgrid(xs,ys); o=grid('land',X,Y,m); Z=np.array([[hgt(x,y,bridge,ditch)-.04 for x in xs] for y in ys]); o.data.vertices.foreach_set('co',np.stack([X,Y,Z],-1).ravel()); o.data.update()
    a,b2,c=46,70,3000; mesh('far',[(-c,-c,-.05),(c,-c,-.05),(c,c,-.05),(-c,c,-.05),(-a,-b2,-.05),(a,-b2,-.05),(a,b2,-.05),(-a,b2,-.05)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    if road:
        r=haze(rough('hwy',(.060,.060,.062),(.115,.113,.108),1.4,.85,.3),D,AIRC,1); mesh('hwy',[(-5.4,-900,0),(5.4,-900,0),(5.4,900,0),(-5.4,900,0)],[(0,1,2,3)],r); yl=haze(flat('hy',(.62,.42,.04),.6),D,AIRC,1); wl=haze(flat('hw',(.62,.62,.60),.6),D,AIRC,1); [box((q,0,.004),(.11,1800,.006),yl) for q in(-.13,.13)]; [box((q,0,.004),(.12,1800,.006),wl) for q in(-3.9,3.9)]
    return m
def overpass():
    con=haze(rough('ocon',(.25,.24,.22),(.42,.405,.375),.7,.92,.5),500,AIRC,1); dk=haze(rough('ogird',(.15,.15,.145),(.25,.245,.235),1.1,.9,.3),500,AIRC,1); st=haze(flat('orail',(.40,.41,.42),.5,.5),500,AIRC,1)
    box((0,0,5.85),(36,11.4,.42),con); [box((0,y,5.05),(34,.42,1.2),dk) for y in(-4.6,-2.76,-.92,.92,2.76,4.6)]; [box((0,sy*5.7,6.35),(36,.22,.95),con) for sy in(-1,1)]; [box((0,sy*5.72,5.70),(36,.10,.16),dk) for sy in(-1,1)]
    for x in(-6.3,6.3): [cyl((x,y,-.5),(x,y,4.0),.42,con,None,28) for y in(-4,0,4)]; box((x,0,4.2),(1.0,10.6,.55),con,None,.03)
    for sx in(-1,1):
        q=[(sx*7.0,-6,.02),(sx*7.0,6,.02),(sx*14.2,6,hgt(14.2,0)+.02),(sx*14.2,-6,hgt(14.2,0)+.02)]; mesh('slab',q,[(0,1,2,3)],con); box((sx*15.2,0,4.95),(1.6,12,1.4),con)
        [tube([(sx*7.0,y,.035),(sx*14.2,y,hgt(14.2,0)+.035)],.018,dk,None,4) for y in(-3,0,3)]
    dr=haze(rough('oroad',(.07,.07,.072),(.12,.118,.11),1.2,.9,.3),500,AIRC,1); box((0,0,6.08),(300,10.8,.05),dr)
    for sx in(-1,1): mesh('fill',[(sx*17.5,-6,5.35),(sx*17.5,6,5.35),(sx*200,6,5.6),(sx*200,-6,5.6),(sx*17.5,-17,-.1),(sx*200,-17,-.1),(sx*17.5,17,-.1),(sx*200,17,-.1)],[(0,1,2,3),(0,3,5,4),(1,6,7,2)],bpy.data.materials['field'])
_gp=[]
def grass(F,c,R_=(5,5),n=None,h=.34,wind=(1,0),keep=lambda x,y:True,dens=520,col=((.045,.075,.015),(.12,.125,.030),(.30,.25,.085)),hf=None,seed=1):   # patches of real blades, bent and shaken by the wind
    if not _gp:
        m,t,nn,p=nodes('blade'); g=nn.new('ShaderNodeObjectInfo').outputs['Random']; a=nn.new('ShaderNodeAttribute'); a.attribute_name='rv'; t.links.new(ramp(t,a.outputs['Fac'],[(0,col[0]),(.55,col[1]),(1,col[2])]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=.7
        for k in range(3):
            r=np.random.default_rng(k); N=dens; x,y=r.uniform(-.55,.55,(2,N)); H_=h*r.uniform(.5,1.35,N); an=r.uniform(0,6.28,N); lx,ly=(wind[0]*r.uniform(.25,.8,N)+r.normal(0,.14,N))*H_,(wind[1]*r.uniform(.25,.8,N)+r.normal(0,.14,N))*H_; w_=.006+.004*r.random(N); dx,dy=np.cos(an)*w_,np.sin(an)*w_; z0=np.zeros(N)
            P=np.stack([np.stack([x-dx,y-dy,z0],1),np.stack([x+dx,y+dy,z0],1),np.stack([x+lx*.4+dx*.7,y+ly*.4+dy*.7,H_*.6],1),np.stack([x+lx*.4-dx*.7,y+ly*.4-dy*.7,H_*.6],1),np.stack([x+lx,y+ly,H_*.95],1)],1).reshape(-1,3); q=[]
            for i in range(N): b=i*5; q+=[(b,b+1,b+2,b+3),(b+3,b+2,b+4)]
            me=bpy.data.meshes.new('gp'); me.from_pydata(P.tolist(),[],q); me.materials.append(m); at=me.attributes.new('rv','FLOAT','POINT'); at.data.foreach_set('value',np.repeat(r.random(N),5).astype('f')); _gp.append(me)
    r=random.Random(seed); hf=hf or hgt
    for x in np.arange(c[0]-R_[0],c[0]+R_[0],.85):
        for y in np.arange(c[1]-R_[1],c[1]+R_[1],.85):
            x_,y_=x+r.uniform(-.2,.2),y+r.uniform(-.2,.2)
            if not keep(x_,y_): continue
            o=bpy.data.objects.new('g',r.choice(_gp)); s.collection.objects.link(o); z=hf(x_,y_); sx,sy=(hf(x_+.3,y_)-hf(x_-.3,y_))/.6,(hf(x_,y_+.3)-hf(x_,y_-.3))/.6; o.location=(x_,y_,z-.05); q=r.uniform(.8,1.25); o.scale=(q,q,q)
            for f in range(-1,F+2,2): t=f/FPS; a=.10*sin(t*15+x_*1.7+y_*.9)+.07*sin(t*23+x_*3.1); o.rotation_euler=(math.atan(sy)-a*wind[1],-math.atan(sx)+a*wind[0],0); key(o,f,'rotation_euler')
def blow(F,c,bx,v,n=40,kinds='bls',seed=1,size=1,spin=7,far=None):   # things carried by the wind through a box; b boards, l leaves and straw, s shingles
    R=random.Random(seed); M_=boardmats(); lf=bpy.data.materials.get('leaf') or flat('leaf',(.16,.14,.04),.8); V0=V(v); sp_=V0.length; d=V0.normalized(); L=2*max(bx); cc=V(c); a=d.orthogonal().normalized(); b=d.cross(a)
    ab=[abs(d[i]) for i in range(3)]; L=2*(bx[0]*ab[0]+bx[1]*ab[1]+bx[2]*ab[2])
    for i in range(n):
        k=kinds[i%len(kinds)]
        o=box((0,0,0),{'b':(R.uniform(.5,1.5)*size,R.uniform(.08,.18)*size,.026*size),'l':(R.uniform(.03,.10),R.uniform(.012,.04),.003),'s':(.30*size,.22*size,.012)}[k],lf if k=='l' else M_[R.randrange(4)]); o.rotation_mode='QUATERNION'; o.visible_shadow=k!='l'
        off=V([R.uniform(-1,1)*bx[q] for q in range(3)]); off-=d*off.dot(d); s0=R.uniform(0,L); w_=R.uniform(.8,1.25); ax=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(); wr=R.uniform(.5,1)*spin*(1.8 if k=='l' else 1); ph=R.uniform(0,6)
        for f in range(-1,F+2): t=f/FPS; u=(s0+sp_*w_*t)%L; o.location=cc+off+d*(u-L/2)+a*.25*sin(t*6+ph)+b*.2*sin(t*5+ph*2); o.rotation_quaternion=Q(ax,wr*t+ph); key(o,f,'location','rotation_quaternion')
        for q in curves(o):
            if q.data_path!='location': continue
            K=q.keyframe_points
            for k0,k1 in zip(K,list(K)[1:]):
                if abs(k1.co.y-k0.co.y)>L*.4*max(.2,abs(d[q.array_index])) and abs(d[q.array_index])>.2: k0.interpolation='CONSTANT'
                else: k0.interpolation='LINEAR'
def dustwind(F,c,bx,v,n=14,size=3.2,col=(.42,.37,.28),al=.30,seed=4):   # low dust streaming past
    R=random.Random(seed); d=V(v).normalized(); sp_=V(v).length; L=2*(bx[0]*abs(d.x)+bx[1]*abs(d.y)+.01)
    for i in range(n):
        o=cloud(i,1,col,.7,al); off=V((R.uniform(-1,1)*bx[0],R.uniform(-1,1)*bx[1],R.uniform(0,bx[2]))); off-=d*off.dot(d); s0=R.uniform(0,L); sz=size*R.uniform(.7,1.4)
        for f in range(-1,F+2): u=((s0+sp_*f/FPS)%L); k=min(1,u/L*5)*min(1,(L-u)/L*5); o.location=V(c)+off+d*(u-L/2); o.scale=(sz*k+1e-4,sz*k*.7+1e-4,1); key(o,f,'location','scale')
        for q in curves(o):
            K=q.keyframe_points
            for k0,k1 in zip(K,list(K)[1:]): k0.interpolation='CONSTANT' if q.data_path=='location' and abs(k1.co.y-k0.co.y)>L*.4*max(.2,abs(d[q.array_index]) if q.array_index<3 else 1) and abs(d[q.array_index])>.2 else 'LINEAR'
def under(e=420,x=3.0,z=2.8,y=-1.5): lamp((x,y,z),e,2.4,(0,-98,0),(.97,1,.90))   # sky light reaching in under the bridge
# ---------- people in the wind
def run(t,x=0,y=0,z=0,rz=0,v=1.55,lean=13,k=1,ph0=0):   # a real running cycle on the spot; move it with x, y
    ph=t*2*pi*v+ph0; H=TOP/1.62; g=lambda p:(-.40*sin(p)*k*H,ANK+.30*max(0,cos(p))**1.3*k*H); yl,zl=g(ph); yr,zr=g(ph+pi); bob=.045*abs(cos(ph))*k; dz=.07*k
    P=body((4,0,9*sin(ph)*k),(lean,0,-12*sin(ph)*k),(-lean*.5,0,0),(.24*H,-.16+.30*sin(ph)*k,(1.02+.14*max(0,sin(ph+pi)))*H-dz),(-.24*H,-.16-.30*sin(ph)*k,(1.02+.14*max(0,sin(ph)))*H-dz),(.085,yl,zl+dz-bob),(-.085,yr,zr+dz-bob),curl=.75,el=[(.6,.9,.8),(-.6,.9,.8)],toes=[(.04,-1,-.38-1.0*max(0,sin(ph))*0-.5*max(0,cos(ph))),(-.04,-1,-.38-.5*max(0,-cos(ph)))])
    return P,M.Translation((x,y,z-dz+bob))@M.Rotation(rad(rz),4,'Z')
def crouch(t,x,y,z,rz=0,slope=0,la=None,ra=None,look=(0,0,0),tor=(24,0,0),j=1):   # knees deep, feet on the slab
    dz=.47; la=la or (.17,-.36,.98-dz+.55); ra=ra or (-.17,-.36,.98-dz+.55); w=.012*j
    return body((14,0,0),(tor[0]+2*sin(t*9)*j,tor[1],tor[2]+2*sin(t*7)*j),look,(la[0]+w*sin(t*17),la[1],la[2]),(ra[0]+w*sin(t*15),ra[1],ra[2]),(.17,-.10,ANK+dz),(-.17,.02,ANK+dz),curl=.6,toes=[(.12,-1,-.38),(-.12,-1,-.38)]),M.Translation((x,y,z-dz))@M.Rotation(rad(rz),4,'Z')
def prone(t,x,y,z,rz=0,cover=1,j=1,look=(6,0,0)):   # face down, hands over the back of the head
    w=.008*j; H=TOP; la=(.30*(1-cover)+.055*cover,-.10*(1-cover)+.13*cover+w*sin(t*19),(H-.25)*(1-cover)+(H+.03)*cover); ra=(-la[0],la[1]+.02,la[2]-.05*cover)
    P=body((0,0,1.5*sin(t*11)*j),(0,0,2*sin(t*9)*j),look,la,ra,(.16,.02,ANK+.03),(-.13,.02,ANK+.03),curl=.25,el=[(.75,.02,H-.02),(-.75,.02,H-.02)],kn=[(.3,-2.5,.5),(-.3,-2.5,.5)],toes=[(.25,-.35,-.95),(-.25,-.35,-.95)])
    return P,M.Translation((x,y,z+.135))@M.Rotation(rad(rz),4,'Z')@M.Rotation(rad(90),4,'X')@M.Translation((0,0,-.95))
def tumble(t,p,rx=0,ry=0,rz=0,seed=0):   # carried by the wind, loose arms and legs
    j=lambda a,q=.10:q*nz(t,2.6,a+seed)
    P=body((0,0,0),(-8+10*nz(t,2,1),8*nz(t,2,2),0),(-8,0,14*nz(t,2,3)),(.55+j(1),-.05+j(2),1.35+j(3)),(-.55+j(4),.05+j(5),1.30+j(6)),(.26+j(7),-.22+j(8),ANK+.22+j(9)),(-.24+j(10),.12+j(11),ANK+.12+j(12)),curl=.3,toes=[(.1,-.6,-.8),(-.1,-.6,-.8)])
    return P,M.Translation(p)@M.Rotation(rad(rz),4,'Z')@M.Rotation(rad(ry),4,'Y')@M.Rotation(rad(rx),4,'X')@M.Translation((0,0,-.98))
def trailer(x,y,rz=0,col=(.50,.49,.44),parts=False):   # a small mobile home; parts=True gives loose walls and roof
    e=empty('mh'); e.location=(x,y,0); e.rotation_euler=(0,0,rad(rz)); w_=rough('mhw',tuple(c*.8 for c in col),col,2,.7,.15); rf=flat('mhr',(.30,.30,.29),.5,.3); st=flat('mhs',(.10,.22,.24),.5); wn=glow('mhl',(1,.70,.36),1.5); fr=flat('mhf',(.62,.62,.60),.5); dk=flat('mhd',(.05,.05,.05),.8); O={}
    def grp(n): g=empty(n); g.parent=e; O[n]=g; return g
    b=grp('base'); box((0,0,.55),(11,3.6,.16),dk,b); [box((q,sy*1.6,.25),(.3,.3,.55),dk,b) for q in(-4.6,-1.6,1.6,4.6) for sy in(-1,1)]; box((0,0,.68),(10.9,3.5,.08),rough('mhfl',(.12,.08,.05),(.2,.14,.09),3,.8,.2),b)
    f=grp('front'); box((0,-1.8,1.9),(11,.09,2.5),w_,f); box((0,-1.86,.95),(11,.03,.32),st,f); [(box((q,-1.86,2.1),(1.5,.05,1.0),fr,f),box((q,-1.885,2.1),(1.32,.03,.84),wn,f)) for q in(-3.8,3.6)]; box((-.4,-1.86,1.72),(.95,.05,2.05),st,f); [box((-.4,-2.1-.28*k,.55-.18*k),(1.2,.3,.12),dk,f) for k in range(3)]
    k_=grp('back'); box((0,1.8,1.9),(11,.09,2.5),w_,k_); l=grp('left'); box((-5.5,0,1.9),(.09,3.6,2.5),w_,l); r=grp('right'); box((5.5,0,1.9),(.09,3.6,2.5),w_,r); q=grp('roof'); mesh('mhroof',[(-5.7,-2.0,3.15),(5.7,-2.0,3.15),(5.7,2.0,3.15),(-5.7,2.0,3.15),(-5.7,0,3.65),(5.7,0,3.65)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(3,2,1,0)],rf,q); O['e']=e; return O
