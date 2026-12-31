"""A house cut open like a doll's house: a hallway on fire at -X, a bedroom at +X, the door between them in the wall x=0; flames, a sinking smoke layer, the street outside at night. Used by house_fire.py."""
import bmesh
_sh=open(os.path.join(HERE,'shaft.py')).read(); exec(cutout(_sh,'def lying(','def twin()'))
FCOL=((1,.60,.075),(1,.27,.006),(.72,.045,.000)); HC=2.45   # flame colours, ceiling height
def nightworld(c=(.020,.030,.060),k=1.0,ex=0.0): world_col(c,k); s.view_settings.exposure=ex
# ---------- flames: tongues that rise, sway and die, soft at the edges
_fl={}
def flamemesh(k=2.1,dim=1.0):
    K_=(k,dim)
    if K_ in _fl: return _fl[K_]
    m=bpy.data.materials.new('flm'); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); o=n.new('ShaderNodeOutputMaterial'); g=n.new('ShaderNodeTexCoord').outputs['Object']; sp=n.new('ShaderNodeSeparateXYZ'); t.links.new(g,sp.inputs[0]); oi=n.new('ShaderNodeObjectInfo'); v=n.new('ShaderNodeVectorMath'); v.operation='ADD'; t.links.new(g,v.inputs[0]); t.links.new(oi.outputs['Location'],v.inputs[1]); ns=nse(t,3.4,3,v.outputs[0],.65)
    a=n.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; t.links.new(ns,a.inputs[0]); a.inputs[1].default_value=.55; t.links.new(sp.outputs[2],a.inputs[2]); c=ramp(t,a.outputs[0],[(.22,FCOL[0]),(.52,FCOL[1]),(1.0,FCOL[2])]); e=n.new('ShaderNodeEmission'); t.links.new(c,e.inputs[0]); e.inputs[1].default_value=k
    lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.42; b=n.new('ShaderNodeMath'); b.operation='MULTIPLY_ADD'; t.links.new(ns,b.inputs[0]); b.inputs[1].default_value=1.0; t.links.new(lw.outputs['Facing'],b.inputs[2]); d=n.new('ShaderNodeMath'); d.operation='MULTIPLY_ADD'; t.links.new(sp.outputs[2],d.inputs[0]); d.inputs[1].default_value=.30; t.links.new(b.outputs[0],d.inputs[2]); al=ramp(t,d.outputs[0],[(.62,(.85*dim,)*3),(1.08 if 0 else 1.0,(0,)*3)]); tr=n.new('ShaderNodeBsdfTransparent'); mx=n.new('ShaderNodeMixShader'); t.links.new(al,mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(e.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'; L_=[]
    for q in range(5):
        v_=[];nr,na=22,16
        for i in range(nr):
            u=i/(nr-1); r=.30*sin(pi*min(.5,u*1.7+.14))**.8*(1-u)**.80*(1+.22*sin(u*9+q))+.003; ox=.55*u*noise.noise((u*2.4,q*3.1,1)); oy=.55*u*noise.noise((u*2.4,q*3.1,9)); r*=1+.35*noise.noise((u*3.2,q*5.0,4))
            for j in range(na): an=2*pi*j/na; w_=1+.30*noise.noise((cos(an)*1.2,sin(an)*1.2,u*3+q*7)); v_.append((ox+r*w_*cos(an),oy+r*w_*sin(an),u))
        o=mesh('flm_',v_,[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nr-1) for j in range(na)],m,None,True); o.hide_render=True; L_.append(o.data)
    _fl[K_]=L_; return L_
def blaze(F,area,n=40,h=(.6,1.5),seed=1,lean_=(0,0),k=2.1,par=None,on=None,dim=1.0,zf=None,xmax=None):   # xmax: a wall no flame may reach through. area=(x0,x1,y0,y1,z). on(t)->0..1 how strong
    R=random.Random(seed); S_=flamemesh(k,dim); x0,x1,y0,y1,z0=area
    for i in range(n):
        o=bpy.data.objects.new('fl',S_[i%5]); s.collection.objects.link(o); o.parent=par; o.visible_shadow=False; o.visible_diffuse=False; x,y=R.uniform(x0,x1),R.uniform(y0,y1); H_=h[0]+(h[1]-h[0])*R.random()**1.4; lf=R.uniform(.42,.75); u0=R.random(); ph=R.uniform(0,6.28); z_=z0+(zf(x,y) if zf else 0)
        for f in range(-1,F+2):
            t=f/FPS; c=u0+t/lf; u=c%1; N=int(c); q=(on(t) if on else 1)*min(1,u*4)*min(1,(1-u)*2.2)**.7; jx=.10*sin(N*2.3+ph); o.location=(x+jx+lean_[0]*u*.4,y+.10*cos(N*3.1+ph)+lean_[1]*u*.4,z_+H_*.42*u); o.rotation_euler=(rad(-34*lean_[1])+.14*sin(t*7+ph),rad(34*lean_[0])+.14*cos(t*6+ph),ph+N*1.7); w_=H_*(.80-.30*u); o.location.x=min(o.location.x,xmax-.45*w_*q-.16*H_*(.55+.75*u)*q) if xmax is not None else o.location.x; o.scale=(w_*q+1e-4,w_*q+1e-4,H_*(.55+.75*u)*q+1e-4); key(o,f,'location','rotation_euler','scale')
        linear(o)
def rollover(F,area,z,n=26,seed=3,d=(1,0),L_=(.7,1.5),on=None,k=1.9,xmax=None):   # flames running along the underside of a ceiling
    R=random.Random(seed); S_=flamemesh(k,.9); x0,x1,y0,y1=area; a=math.atan2(d[1],d[0])
    for i in range(n):
        o=bpy.data.objects.new('flr',S_[i%5]); s.collection.objects.link(o); o.visible_shadow=False; o.visible_diffuse=False; lf=R.uniform(.6,1.0); u0=R.random(); H_=R.uniform(*L_); x,y=R.uniform(x0,x1),R.uniform(y0,y1); ph=R.uniform(0,6)
        for f in range(-1,F+2): t=f/FPS; u=(u0+t/lf)%1; q=(on(t) if on else 1)*min(1,u*4)*min(1,(1-u)*2.5); o.location=(x+d[0]*u*.9,y+d[1]*u*.9,z-.16-.05*sin(t*5+ph)); o.rotation_euler=(0,rad(86+8*sin(t*4+ph)),a); o.location.x=min(o.location.x,xmax-H_*1.15*(.6+.7*u)*q) if xmax is not None else o.location.x; o.scale=(H_*.50*q+1e-4,H_*1.0*q+1e-4,H_*(.6+.7*u)*q+1e-4); key(o,f,'location','rotation_euler','scale')
        linear(o)
def flicker(p,e,size,rot,F,seed=0,col=(1,.40,.10),amp=.38,on=None,kind='AREA',sy=None):   # the light a fire throws
    o=lamp(p,e,size,rot,col,sy=sy,kind=kind)
    for f in range(-1,F+2): t=f/FPS; o.data.energy=e*(on(t) if on else 1)*(1+amp*noise.noise((t*5,seed+3.3,0))+.5*amp*noise.noise((t*12,seed+8.1,0))); o.data.keyframe_insert('energy',frame=f)
    return o
def embers(F,box_,c,n=60,seed=3,v=(0,0,1.2),size=(.005,.014)):
    R=random.Random(seed); m=flat('ember',(1,.35,.05),.5,em=9,emc=(1,.30,.04)); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); b=bpy.context.object; b.data.materials.append(m); b.hide_render=True
    for i in range(n):
        o=bpy.data.objects.new('emb',b.data); s.collection.objects.link(o); o.visible_shadow=False; p=[R.uniform(-1,1)*q for q in box_]; u0=R.random(); lf=R.uniform(.9,1.8); k=R.uniform(*size); ph=R.uniform(0,6)
        for f in range(-1,F+2): t=f/FPS; u=(u0+t/lf)%1; o.location=[c[a]+p[a]+v[a]*(u-.5)*lf+.10*sin(t*5+ph+a*2) for a in range(3)]; o.scale=(k*min(1,u*8)*min(1,(1-u)*4)+1e-5,)*3; key(o,f,'location','scale')
        linear(o)
# ---------- smoke
_sm={}
def smokemesh(col=(.035,.033,.035),al=.8,warm=.0):
    K_=(col,al,warm)
    if K_ in _sm: return _sm[K_]
    m=bpy.data.materials.new('smk'); m.use_nodes=True; t=m.node_tree; n=t.nodes; p=PB(m); g=n.new('ShaderNodeTexCoord').outputs['Object']; ns=nse(t,2.4,3,g,.7); t.links.new(ramp(t,ns,[(.3,tuple(c*.55 for c in col)),(.7,tuple(c*1.7 for c in col))]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=1; p.inputs['Specular IOR Level'].default_value=0; p.inputs['Emission Color'].default_value=(1,.32,.08,1); p.inputs['Emission Strength'].default_value=warm
    lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; a=n.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; t.links.new(ns,a.inputs[0]); a.inputs[1].default_value=.7; t.links.new(lw.outputs['Facing'],a.inputs[2]); t.links.new(ramp(t,a.outputs[0],[(.45,(al,)*3),(.95,(0,)*3)]),p.inputs['Alpha']); L_=[]
    for k in range(4):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=bpy.context.object; o.hide_render=True; me=o.data; me.materials.append(m)
        for v in me.vertices: v.co*=.82+.30*abs(noise.noise(v.co*1.6+V((k*7,0,0))))*2+.16*abs(noise.noise(v.co*3.6+V((0,k*5,0))))*2
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); L_.append(me)
    _sm[K_]=L_; return L_
def smokelayer(F,area,lev,top=HC,n=60,seed=2,r=(.30,.55),drift=(.25,0),mats=None):   # area=(x0,x1,y0,y1); lev(t): height of its underside
    R=random.Random(seed); S_=mats or smokemesh(); x0,x1,y0,y1=area
    for i in range(n):
        o=bpy.data.objects.new('smk',S_[i%4]); s.collection.objects.link(o); o.visible_shadow=False; x,y=R.uniform(x0,x1),R.uniform(y0,y1); q=R.uniform(*r); h=R.random(); ph=R.uniform(0,6.28);
        for f in range(-1,F+2):
            t=f/FPS; L=lev(t); th=max(0,top-L); X=x0+(x-x0+drift[0]*t)%(x1-x0); e_=min(1,(X-x0)/.25,(x1-X)/.25); k=q*min(1,th/(q*1.1)+.001)*max(.02,e_); o.location=(X,clamp(y+drift[1]*t+.10*sin(t*1.3+ph),y0,y1),L+k*.55+max(0,th-k*1.1)*h+.03*sin(t*2+ph)); o.rotation_euler=(ph+t*.5,t*.4,ph); o.scale=(k*1.25+1e-4,k+1e-4,k*.72+1e-4); key(o,f,'location','rotation_euler','scale')
        linear(o)
def smokejet(F,p,d,n=30,life=1.4,size=(.08,.6),v=1.1,spread=.25,seed=4,rise=.5,mats=None,on=None,w=(0,0,0)):   # smoke pushing out of a gap; w: half-width of the gap
    R=random.Random(seed); S_=mats or smokemesh(); d=V(d).normalized()
    for i in range(n):
        o=bpy.data.objects.new('smj',S_[i%4]); s.collection.objects.link(o); o.visible_shadow=False; a=V((R.gauss(0,spread),R.gauss(0,spread),R.gauss(0,spread))); lf=life*R.uniform(.8,1.2); u0=i/n; q=V([R.uniform(-1,1)*c for c in w]); ph=R.uniform(0,6)
        for f in range(-1,F+2): t=f/FPS; u=(u0+t/lf)%1; k=(size[0]+(size[1]-size[0])*u**.8)*min(1,u*7)*min(1,(1-u)*2.2)*(on(t-u*lf) if on else 1); o.location=V(p)+q+(d+a*u)*v*lf*u+V((0,0,rise*u*u*lf)); o.rotation_euler=(ph+t,ph,t*.7); o.scale=(k+1e-4,k*.9+1e-4,k*.8+1e-4); key(o,f,'location','rotation_euler','scale')
        linear(o)
# ---------- the house
def paper(name,c0,c1,w=.22):   # wallpaper with soft vertical stripes
    m,t,n,p=nodes(name); g=n.new('ShaderNodeNewGeometry').outputs['Position']; q=n.new('ShaderNodeSeparateXYZ'); t.links.new(g,q.inputs[0]); a=n.new('ShaderNodeMath'); t.links.new(q.outputs[0],a.inputs[0]); t.links.new(q.outputs[1],a.inputs[1]); b=n.new('ShaderNodeMath'); b.operation='PINGPONG'; b.inputs[1].default_value=w/2; t.links.new(a.outputs[0],b.inputs[0]); c=n.new('ShaderNodeMath'); c.operation='DIVIDE'; c.inputs[1].default_value=w/2; t.links.new(b.outputs[0],c.inputs[0]); t.links.new(ramp(t,c.outputs[0],[(.46,c0),(.54,c1)]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=.85; return m
def burnt(name='burnt',c=(.30,.22,.15),lo=.35,hi=.62):   # charred paint
    m,t,n,p=nodes(name); g=n.new('ShaderNodeNewGeometry').outputs['Position']; x=nse(t,1.3,6,g,.72); t.links.new(ramp(t,x,[(lo,(.010,.009,.008)),((lo+hi)/2,(.05,.028,.016)),(hi,c)]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=.9; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.6; b.inputs['Distance'].default_value=.02; t.links.new(nse(t,18,4,g,.7),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); return m
def planks(name='planks',c0=(.16,.085,.040),c1=(.27,.155,.075),plane='xy',sx=1.4,sy=.12): return tiles(name,c0,c1,sx,sy,(.03,.016,.008),.42,.5,.004,plane)
class House: pass
def door(par=None,mat=None,w=.90,h=2.05,th=.045,knob=(.72,.55,.24)):   # hinge at the origin, swings about z; the leaf runs along +Y; +X is the bedroom side
    e=empty('hng'); e.parent=par; d=mat or rough('dwood',(.42,.36,.28),(.50,.44,.35),3,.45,.12); box((0,w/2,h/2),(th,w,h),d,e,.004); pn=[(zc,hh) for zc,hh in((.55,.72),(1.45,.86))]
    for sx in(-1,1):
        for zc,hh in pn:
            for yc in(.25,.65): box((sx*(th/2+.002),yc,zc),(.010,.29,hh),d,e,.004); box((sx*(th/2+.007),yc,zc),(.010,.22,hh-.08),d,e,.004)
    b=brushed('brass',knob,.28); r=empty('knb'); r.parent=e; r.location=(0,w-.075,1.0); cyl((-.075,0,0),(.075,0,0),.011,b,r,14); [ball((sx*.078,0,0),.031,b,r,(.75,1,1),32) for sx in(-1,1)]; [cyl((sx*(th/2),0,0),(sx*(th/2+.008),0,0),.033,b,r,24) for sx in(-1,1)]; return e
def swing(D,f,a): D.rotation_euler=(0,0,rad(a)); key(D,f,'rotation_euler')   # a>0 swings toward the bedroom... leaf from +Y to -X/+X
def ball(p,r,mat,par=None,sc=(1,1,1),seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p,segments=seg,ring_count=seg//2); o=bpy.context.object; o.scale=[r*x for x in sc]; o.data.materials.append(mat); bpy.ops.object.shade_smooth(); o.parent=par; return o
def stick(o,P,m,bone,f):
    m=m if isinstance(m,M) else M.Translation(m); w=m@P.get(bone)@REST[bone].inverted(); l,q,_=w.decompose(); o.rotation_mode='QUATERNION'; o.location=l; o.rotation_quaternion=q; key(o,f,'location','rotation_quaternion')
YD=(-.45,.45)   # where the doorway is along y
def house(cut=True,char=1,hall=True,room=True,upper=True,fur=True,win=True,back=1.7,front=-1.7,hx=-3.4,rx=4.0,doorx=True,wallc=((.20,.27,.33),(.25,.33,.39)),wnd=None,ceil=True):
    H=House(); H.b=back; wm=paper('wpr',*wallc); hm=burnt('hallw') if char else rough('hallw',(.55,.47,.36),(.60,.52,.40),2,.8,.1); cl=rough('ceil',(.50,.49,.47),(.56,.55,.53),2,.9,.1); hc=burnt('hallc',(.25,.20,.15),.45,.75) if char else cl; fl=planks(); wt=flat('trimw',(.62,.60,.56),.45); cutm=flat('cutm',(.055,.045,.040),.9); studs=rough('stud',(.42,.27,.13),(.55,.37,.19),4,.8,.3); T_=.14; y0=front if not cut else front
    D_=back-front; yc=(back+front)/2
    if room: box((rx/2+.02,yc,-.06),(rx,D_,.12),fl); H.bw=box((rx/2,back+.05,HC/2),(rx+.3,.10,HC),wm); box((rx/2,back-.008,.07),(rx,.02,.14),wt)
    if hall: box((hx/2,yc,-.06),(-hx,D_,.12),burnt('hallf',(.18,.10,.05),.38,.7) if char else fl); box((hx/2,back+.05,HC/2),(-hx+.02,.10,HC),hm); box((hx-.05,yc,HC/2),(.10,D_,HC),hm)
    if ceil: (box((rx/2,yc,HC+.06),(rx+.2,D_,.12),cl) if room else None); (box((hx/2,yc,HC+.06),(-hx,D_,.12),hc) if hall else None)
    # right wall with the window
    if room:
        if win:
            wy0,wy1,wz0,wz1=wnd or (-.55,.55,.85,2.0); [box((rx+.06,a,b),(.12,c,d),wm) for a,b,c,d in(((front+wy0)/2,HC/2,wy0-front,HC),((back+wy1)/2,HC/2,back-wy1,HC),((wy0+wy1)/2,wz0/2,wy1-wy0,wz0),((wy0+wy1)/2,(HC+wz1)/2,wy1-wy0,HC-wz1))]; zm=(wz0+wz1)/2; ym=(wy0+wy1)/2; [box((rx+.05,a,b),(.10-.006*i_,c,d),wt,None,.004) for i_,(a,b,c,d) in enumerate(((ym,wz0,wy1-wy0+.12,.06),(ym,wz1,wy1-wy0+.12,.06),(wy0,zm,.06,wz1-wz0),(wy1,zm,.06,wz1-wz0),(ym,zm,wy1-wy0,.035),(ym,zm,.03,wz1-wz0)))]; H.win=(wy0,wy1,wz0,wz1)
        else: box((rx+.06,yc,HC/2),(.12,D_,HC),wm)
    # the wall between, with a doorway; its cut edge faces the lens
    a,b=YD
    for sx,m in((-1,hm),(1,wm)):
        for y_,z_,dy,dz in(((front+a)/2,HC/2,a-front,HC),((back+b)/2,HC/2,back-b,HC),((a+b)/2,(HC+2.08)/2,b-a,HC-2.08)): box((sx*.05,y_,z_),(.04,dy,dz),m)
    [box((0,a-.05-.0,HC/2),(.06,.10,HC),studs),box((0,b+.05,HC/2),(.06,.10,HC),studs),box((0,front+.05,HC/2),(.062,.10,HC),studs)]
    for sx in(-1,1): [box((sx*.078,q,1.05),(.018,.075,2.12),wt,None,.004) for q in(a-.03,b+.03)]; box((sx*.078,0,2.11),(.024,1.05,.075),wt,None,.004)
    H.door=door(); H.door.location=(0,b-.005,.012); H.door.rotation_euler=(0,0,pi)
    if upper:   # what the saw went through: joists, the roof above, the storey below
        for q in range(int(hx*2.2),int(rx*2.2)+1): box((q/2.2,yc,HC+.24),(.05,D_,.24),studs)
        box(((hx+rx)/2,yc,HC+.40),(rx-hx+.3,D_,.06),planks('rf',(.10,.06,.03),(.15,.09,.05))); sh=rough('shing',(.050,.045,.050),(.085,.075,.080),6,.9,.6)
        for q in range(int(hx*2.2),int(rx*2.2)+1): box((q/2.2,yc,-.26),(.05,D_,.26),studs)
        box(((hx+rx)/2,yc,-.42),(rx-hx+.3,D_,.05),cl)
    if fur and room: H.bed=bed(3.05,.55)
    H.wt,H.wm,H.hm,H.fl,H.studs=wt,wm,hm,fl,studs; return H
def bed(x=3.0,y=.5,rz=0,open_=1,col=(.30,.07,.06)):   # headboard at +Y
    e=empty('bed'); e.location=(x,y,0); e.rotation_euler=(0,0,rad(rz)); wd=rough('bedw',(.13,.07,.035),(.20,.11,.055),3,.5,.2); sh=rough('sheet',(.66,.66,.64),(.72,.72,.70),4,.9,.3); bl=rough('blank',tuple(c*.8 for c in col),col,8,.95,.6)
    box((0,0,.22),(1.30,2.02,.14),wd,e,.02); [box((sx*.60,sy*.95,.08),(.07,.07,.16),wd,e) for sx in(-1,1) for sy in(-1,1)]; box((0,1.03,.62),(1.38,.06,.90),wd,e,.02); soft_((0,0,.39),(1.26,1.96,.22),sh,e,.07); [soft_((sx*.31,.74,.55),(.52,.34,.13),sh,e,.055,(14,0,0)) for sx in(-1,1)]
    X,Y=np.meshgrid(np.linspace(-.70,.70,40),np.linspace(-1.02,.28,36)); o=grid('blk',X,Y,bl); z=np.array([[(.525+.022*noise.noise((x_*3,y_*3,1))+.014*noise.noise((x_*9,y_*7,2))) if abs(x_)<.60 else .525-.30*((abs(x_)-.60)/.10)**1.0 for x_ in X[0]] for y_ in Y[:,0]]); o.data.vertices.foreach_set('co',np.stack([X,Y,z],-1).ravel()); o.data.update(); o.parent=e; return e
class Room: pass
def stand_(x,y,h=.55):   # bedside table with a lamp
    wd=bpy.data.materials.get('bedw') or rough('bedw',(.13,.07,.035),(.20,.11,.055),3,.5,.2); box((x,y,h/2),(.42,.38,h),wd,None,.012); return h
def towel(p,L=.9,col=(.62,.60,.55),seed=1,mat=None,r=.075):   # a rolled towel along Y at the foot of the door
    m=mat or rough('towel%d'%seed,tuple(c*.82 for c in col),col,22,.95,.9); n=60; v=[];
    for i in range(n):
        u=i/(n-1)
        for j in range(20): a=2*pi*j/20; k=r*(1+.16*noise.noise((u*5,cos(a)*1.3,sin(a)*1.3+seed))+.07*noise.noise((u*14,cos(a)*3,sin(a)*3+seed)))*(.55+.45*min(1,min(u,1-u)*12)); v.append((k*1.05*cos(a),(u-.5)*L,k*.82*sin(a)+.02*noise.noise((u*3,seed,0))))
    o=mesh('twl',v,[(i*20+j,i*20+(j+1)%20,(i+1)*20+(j+1)%20,(i+1)*20+j) for i in range(n-1) for j in range(20)],m,None,True); o.location=p; return o
def fronthouse(F,fires=(),col=(.40,.38,.34)):   # the same house from the street: two storeys, windows; fires=[(ix,iz,on)] burn in those windows
    e=empty('fh'); w_=tiles('clap',tuple(c*.92 for c in col),col,9,.16,tuple(c*.45 for c in col),.75,0,.012,'xz'); wt=flat('trimw2',(.70,.69,.66),.5); rf=rough('rfs',(.030,.032,.040),(.060,.062,.072),7,.9,.8); dk=flat('dkgl',(.012,.018,.030),.06,coat=1); W=8.4; WX=(-2.9,0,2.9); WZ=(1.45,4.25); O={}
    box((0,4,2.85),(W,8,5.7),w_,e); mesh('gab',[(-W/2-.4,-.45,5.6),(W/2+.4,-.45,5.6),(0,-.45,8.5),(-W/2-.4,8.4,5.6),(W/2+.4,8.4,5.6),(0,8.4,8.5)],[(0,2,5,3),(2,1,4,5)],rf,e,False,.14); mesh('gabf',[(-W/2,0,5.7),(W/2,0,5.7),(0,0,8.35)],[(0,1,2)],w_,e); box((0,-.02,5.66),(W+.1,.10,.16),wt,e)
    for ix,x in enumerate(WX):
        for iz,z in enumerate(WZ):
            if ix==1 and iz==0: box((x,-.03,1.05),(1.0,.08,2.1),flat('fdoor',(.20,.035,.030),.4),e,.01); [box((x+sx*.56,-.05,1.08),(.12,.10,2.2),wt,e) for sx in(-1,1)]; box((x,-.05,2.2),(1.24,.12,.12),wt,e); box((x,-.8,.10),(2.0,1.6,.20),flat('stp',(.25,.25,.25),.9),e); continue
            g=box((x,-.012,z),(1.10,.03,1.40),dk,e); O[ix,iz]=g; [box((x+a,-.05,z+b),(c,.07-.005*i_,d),wt,e) for i_,(a,b,c,d) in enumerate(((0,.74,1.36,.12),(0,-.74,1.36,.12),(-.61,0,.12,1.5),(.61,0,.12,1.5),(0,0,1.1,.045),(0,0,.045,1.4)))]
    for j,(ix,iz,on) in enumerate(fires):
        g=O[ix,iz]; m,t,n,p=nodes('wf%d'%j); q=n.new('ShaderNodeNewGeometry').outputs['Position']; mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.5,1,.8); t.links.new(q,mp.inputs[0]); [(setattr(mp.inputs['Location'],'default_value',(0,j*3,-1.9*f/FPS)),mp.inputs['Location'].keyframe_insert('default_value',frame=f)) for f in range(-1,F+2)]; t.links.new(ramp(t,nse(t,1.6,4,mp.outputs[0],.65),[(.34,(.16,.012,.0)),(.50,(1,.17,.012)),(.66,(1,.55,.12))]),p.inputs['Emission Color']); p.inputs['Base Color'].default_value=(.01,.01,.01,1); g.data.materials.clear(); g.data.materials.append(m)
        for f in range(-1,F+2): p.inputs['Emission Strength'].default_value=2.4*on(f/FPS); p.inputs['Emission Strength'].keyframe_insert('default_value',frame=f)
        x,z=WX[ix],WZ[iz]; flicker((x,-.7,z),230,1.1,(90,0,0),F,j,on=on); blaze(F,(x-.42,x+.42,-.10,.02,z-.25),13,(.7,1.7),j+2,(0,-.35),on=on); smokejet(F,(x,-.15,z+.6),(0,-.25,1),16,2.0,(.25,1.5),1.7,.2,j+5,.5,on=on,w=(.4,0,0),mats=smokemesh((.045,.04,.042),.75,.03))
    return e,O
def lawn(snow=False): m=rough('grass',(.012,.030,.010),(.030,.060,.018),3,.95,.9); X,Y=np.meshgrid(np.linspace(-60,60,60),np.linspace(-50,60,60)); grid('lawn',X,Y,m); box((0,-6.0,.01),(1.3,9,.03),flat('path',(.20,.19,.18),.9)); box((0,-15,.012),(120,7,.02),rough('road',(.018,.018,.020),(.035,.035,.038),6,.6,.3))
def phone():   # a plain phone, screen toward +Y... no words, a lit screen
    e=empty('ph'); soft_((0,0,0),(.074,.0085,.152),flat('phb',(.015,.016,.02),.25,.4),e,.004); box((0,.0048,0),(.066,.001,.140),glow('phs',(.55,.78,1),1.6),e); e.rotation_mode='QUATERNION'; return e
def torch_(): # flashlight, shines along +Z
    e=empty('tor'); cyl((0,0,-.08),(0,0,.06),.017,flat('torb',(.03,.03,.035),.35,.6),e,24); cyl((0,0,.055),(0,0,.095),.026,flat('torb2',(.03,.03,.035),.35,.6),e,24); cyl((0,0,.0955),(0,0,.0965),.022,glow('torg',(1,.93,.78),16),e,24); l=lamp((0,0,.11),60,.02,(180,0,0),(1,.93,.80),e,kind='SPOT'); l.data.spot_size=rad(30); l.data.spot_blend=.6; e.rotation_mode='QUATERNION'; return e
def cutpeople(mat): pass
