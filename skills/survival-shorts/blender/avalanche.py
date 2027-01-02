"""An avalanche right behind you: outrun it or go sideways? 36 shots.  python avalanche.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
ST=dict(A=0,B=1.28,C=2.4,D=3.6,E=5.2,F=6.64,G=7.9,H=8.72,I=10.85,J=12.48,K=14.1,L=15.6,M=17.28,N=18.7,O=20.68,P=22.32,Q=24.6,R=26.94,S=28.1,T=29.34,U=30.86,V=32.4,W=33.9,X=35.5,Y=37.6,Z=40.22,a=42.24,b=43.8,c=45.97,d=48.64,e=51.0,f=52.52,g=53.5,h=54.2,i=54.8,j=55.7,end=57.8)
_k=list(ST); FRAMES={k:round(ST[_k[i+1]]*30)-round(ST[k]*30) for i,k in enumerate(_k[:-1])}
SHOT=sys.argv[1]; BLEND='ava.blend' if SHOT in 'aef' else 'leo.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
for _f in('air.py','icestage.py','carstage.py','stormstage.py','snowstage.py'): exec(open(os.path.join(HERE,_f)).read())
F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; after=lambda:None; hero.parent=None
YEL=((.78,.44,.012),(.020,.028,.050),(.05,.16,.30)); MAG=((.40,.025,.24),(.030,.032,.042),(.62,.60,.54)); GRN=((.05,.28,.13),(.05,.05,.055),(.45,.10,.04))
ON=snowrig(*(MAG if BLEND=='ava.blend' else YEL),packc=(.02,.15,.17) if BLEND=='leo.blend' else (.10,.10,.12)) if SHOT not in 'bc' else None
bpy.data.objects['shoes'].data.materials[0]=flat('boot',(.035,.028,.024),.7)
RC=lambda e=.62:glow('redf',(.95,.02,.01),e); GC=lambda e=.5:glow('grn',(.03,.70,.14),e); BC=lambda e=.75:glow('blu',(.04,.34,1),e)
def farrow(mat,l=1.0):
    bpy.ops.mesh.primitive_cylinder_add(radius=.075*l,depth=l*.62,location=(0,0,l*.31),vertices=28); a=bpy.context.object; bpy.ops.mesh.primitive_cone_add(radius1=.20*l,depth=l*.40,location=(0,0,l*.80),vertices=36); b=bpy.context.object; a.select_set(True); b.select_set(True); bpy.context.view_layer.objects.active=b; bpy.ops.object.join(); b.data.materials.clear(); b.data.materials.append(mat); bpy.ops.object.shade_smooth_by_angle(); s.cursor.location=(0,0,0); bpy.ops.object.origin_set(type='ORIGIN_CURSOR'); b.rotation_mode='QUATERNION'; b.visible_shadow=False; return b
def go(Pm,f,on=None): put(Pm[0],f,Pm[1]); on=on or (ON if rig==hero else None); (on(Pm[0],Pm[1],f) if on else None)
def blend(A,B,w):   # ease one pose into another, bone by bone
    P=type(A[0])()
    for n in bones.keys(): A[0].get(n); B[0].get(n); P.set(n,P.par(n)@A[0].b[n].lerp(B[0].b[n],w))
    return P,A[1].lerp(B[1],w)
gone=lambda f:(go((stand(0)[0],M.Translation((0,0,-300))),f),expr(f))
def dash(t,x,y,h=0,v=1.9,lean=16,k=1,ph0=0,z=None): return run(t,x,y,(hz(x,y) if z is None else z)+.0,h,v,lean,k,ph0)
def bst(t,*a,z=None,**kw): P,m=stand(t,*a,**kw); return P,M.Translation((0,0,(hz(kw.get('x',0),kw.get('y',0)) if z is None else z)))@m
def person(blend,look): g=guest(blend); who(g); on=snowrig(*look,packc=(.12,.13,.15),r=g); K=[c for c in g.children if c.name.split('.')[0]=='shoes'][0]; K.data.materials[0]=flat('boot2',(.035,.028,.024),.7); who(hero); return g,on
class Crack:   # a dark gap that runs along a path on the snow and opens
    def __init__(C_,path,te,v,w,hf=hz,seed=1,col=(.012,.035,.085),up=.03):
        R=random.Random(seed); C_.p=[(x,y,hf(x,y)+up) for x,y in path]; d=[0]
        for a,b in zip(C_.p,C_.p[1:]): d.append(d[-1]+math.dist(a[:2],b[:2]))
        C_.d=d; C_.w=[w*R.uniform(.55,1.25) for _ in C_.p]; C_.te,C_.v=te,v; n=len(C_.p); m=flat('gapm',col,1); C_.o=mesh('gap',[p for p in C_.p for _ in(0,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],m); C_.o.visible_shadow=False
    def set(C_,t):
        co=[]; n=len(C_.p)
        for i,(x,y,z) in enumerate(C_.p):
            a,b=C_.p[max(0,i-1)],C_.p[min(n-1,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy)+1e-9; g=ss((t-C_.te-C_.d[i]/C_.v)/.25)*(1+.5*max(0,t-C_.te)); w_=C_.w[i]*g; co+=[(x-dy/L*w_,y+dx/L*w_,z+SL*dx/L*w_),(x+dy/L*w_,y-dx/L*w_,z-SL*dx/L*w_)]
        C_.o.data.vertices.foreach_set('co',np.array(co,float).ravel()); C_.o.data.update()
def zig(p0,p1,n,j,seed=1): R=random.Random(seed); return [(p0[0]+(p1[0]-p0[0])*i/n+R.gauss(0,j)*(0<i),p0[1]+(p1[1]-p0[1])*i/n+R.gauss(0,j)*(0<i)) for i in range(n+1)]
def slabs_(x0,x1,y0,y1,d,fn,F,seed=1,th=.55,keep=lambda x,y:True):   # the broken sheet: big plates that slide. fn(t,i,x,y)->(dx,dy,dz,tilt)
    R=random.Random(seed); m=bpy.data.materials.get('blockm') or (blocks(),bpy.data.materials['blockm'])[1]; O=[]; nx,ny=int((x1-x0)/d),int((y1-y0)/d); J={(i,j):(x0+i*d+R.uniform(-.28,.28)*d,y0+j*d+R.uniform(-.28,.28)*d) for i in range(nx+1) for j in range(ny+1)}
    for i in range(nx):
        for j in range(ny):
            q=[J[i,j],J[i+1,j],J[i+1,j+1],J[i,j+1]]; cx,cy=sum(a for a,_ in q)/4,sum(b for _,b in q)/4
            if not keep(cx,cy): continue
            cz=hz(cx,cy); k=.965; v=[((a-cx)*k,(b-cy)*k,hz(cx+(a-cx)*k,cy+(b-cy)*k)-cz+h) for h in(.0,-th) for a,b in q]; o=mesh('plate',v,[(0,1,2,3),(7,6,5,4)]+[(e_,4+e_,4+(e_+1)%4,(e_+1)%4) for e_ in range(4)],m); b=o.modifiers.new('b','BEVEL'); b.width=.05; b.segments=2; o['c']=(cx,cy); O.append(o); tl=(R.gauss(0,1),R.gauss(0,1),R.gauss(0,.6))
            for f in range(-1,F+2): t=f/FPS; dx,dy,dz,ti=fn(t,len(O),cx,cy); X,Y=cx+dx,cy+dy; o.location=(X,Y,hz(X,Y)+dz+.02); o.rotation_euler=[rad(a*ti) for a in tl]; key(o,f,'location','rotation_euler')
            linear(o)
    return O
def buried(la=None,ra=None,t=0,look=(0,0,0),c=(0,.32,-1.25),rz=18,j=0,tilt=-12):   # held in the snow, knees bent, seen from the front
    w=.006*j; P=body((0,0,0),(16,0,0),look,la or (.44,-.26+w*sin(t*31),1.10),ra or (-.40,-.10,1.02),(.17,-.34,ANK+.34),(-.18,-.02,ANK+.18),curl=.5,el=[(.42,-.3,TOP-.62),(-.42,-.3,TOP-.62)] if la and la[0]<.2 else None,kn=[(.3,-2.5,.9),(-.3,-2.5,.7)],toes=[(.1,-.5,-.85),(-.1,-.3,-.9)]); return P,M.Translation(c)@M.Rotation(rad(rz),4,'Z')@M.Rotation(rad(tilt),4,'Y')@M.Translation((0,0,-1.0))
def grave(top=lambda x:.05*sin(x*2.3),hs=((0,-1.22,.55,.98),),D_=3.0,W=3.4,bk=.72):   # snow sawn open around someone
    def hole(x,z): return any(((x-a)/(rx*(1+.16*noise.noise((x*3,z*3,1)))))**2+((z-b)/(rz_*(1+.10*noise.noise((x*3,z*3,7)))))**2<1 for a,b,rx,rz_ in hs)
    cutface(W=W,D_=D_,hole=hole,top=top,name='cutf'); cutface(W=W,D_=D_,top=top,y=bk,layers=[(0,(.30,.45,.68)),(.3,(.15,.29,.54)),(1,(.06,.14,.32))],name='cutb'); snowtop(0,14,W,top)
    for a,b,rx,rz_ in hs:
        for i in range(46): an=2*pi*i/46; r=1.0+.05*sin(i*5); o=lump((a+rx*r*cos(an),.18+.24*((i*3)%5)/5,b+rz_*r*sin(an)),.085+.05*((i*7)%5)/5,(i,i*2,i*3)); o.visible_shadow=False
def under_light(e=1.0): world_col((.42,.62,.95),.55*e); lamp((-1.6,-3.4,1.4),150*e,2.2,(62,0,-24),(.86,.94,1)); lamp((2.2,-2.6,-1.8),46*e,1.5,(100,0,38),(.45,.70,1))
def flowfield(F,n,box_,v,seed=1,q=(.06,.40),c=(0,0,0),damp=None,rollk=1):   # broken snow streaming by; damp(t) -> distance factor
    R=random.Random(seed); C_=blocks(); d=V(v); 
    for i in range(n):
        o=bpy.data.objects.new('fl',R.choice(C_)); s.collection.objects.link(o); p=[R.uniform(-1,1)*b for b in box_]; k=q[0]+(q[1]-q[0])*R.random()**2.4; w_=[R.uniform(-3,3)*rollk for _ in range(3)]; sp=R.uniform(.8,1.2)
        for f in range(-1,F+2):
            t=f/FPS; u=(damp(t) if damp else t)*sp; X=[(p[a]+d[a]*u+box_[a])%(2*box_[a])-box_[a] if abs(d[a])>.3 else p[a]+.06*sin(u*3+i+a) for a in range(3)]; e_=min(1,min((box_[a]-abs(X[a]))/(.12*box_[a]) for a in range(3) if abs(d[a])>.3)) if d.length>.3 else 1; o.location=[X[a]+c[a] for a in range(3)]; o.rotation_euler=[a*u+i for a in w_]; o.scale=(k*max(.001,e_),)*3; key(o,f,'location','rotation_euler','scale')
        linear(o)
def statue(mat,n,xs):   # one body, frozen into a plain mesh, set out many times
    P,m=stand(0,.01); put(P,0,M()); s.frame_set(0); dg=bpy.context.evaluated_depsgraph_get(); v=[];q=[]
    for o in hero.children:
        if o.type!='MESH' or o.name.split('.')[0] in('lashes','brows','teeth','hair') or o.hide_render: continue
        e=o.evaluated_get(dg); me=e.to_mesh(); b=len(v); mw=e.matrix_world; v+=[tuple(mw@x.co) for x in me.vertices]; q+=[tuple(b+i for i in p.vertices) for p in me.polygons]; e.to_mesh_clear()
    b=len(v); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1); v+=[(x.co.x*.098,x.co.y*.112-.005,TOP+.175+x.co.z*.085) for x in bm.verts]; q+=[tuple(b+x.index for x in g.verts) for g in bm.faces]; bm.free()   # a woolly hat
    me=mesh('stat',v,q,mat,None,True).data; return me
# ---------- the shots
if SHOT in 'ACg':      # right behind him
    alps((54,0,66)); slope(); flanks(34,13,60,(-60,60)); peaks(down=False); V_=5.4
    if SHOT=='g': wall(F,lambda t:26-15*t,17,44,150,2,0,xmax=1.5,chunks=60)
    else: wall(F,(lambda t:4.4-V_*1.05*t) if SHOT=='A' else (lambda t:7.5-V_*1.1*t),14 if SHOT=='A' else 12,34,190,1,chunks=110,mist=20,deep_=.95,cs=(.08,.42))
    if SHOT=='g': ga=farrow(GC(),2.6)
    spray(F,lambda t:(.2*sin(t*9),1.0-V_*t+.3,hz(0,1.0-V_*t)+.12),22,.42,(0,1.2,.8),.5)
    def frame(t,f):
        k=t/T; y=.8-V_*t
        if SHOT=='A': go(dash(t,.1,y,3,2.05,20),f); scared(f,1,.85); eyes(f,0,0); camera(f,(.46-.2*k,y-1.42,hz(0,y-1.42)+.72),(-.04,y+3,hz(0,y+3)+1.25),18,-6+8*k,3.0,5)
        elif SHOT=='C': go(dash(t,.0,y,2,1.95,14),f); scared(f,1,.55+.3*sin(t*9),blink(t,.6)); eyes(f,.25*sin(t*3),0); camera(f,(.30-.18*k,y-1.55,hz(0,y)+1.50),(-.02,y-.1,hz(0,y)+1.52),30,5-8*k,2.4,3.2)
        else: x=-1.2+5.6*t; go(dash(t,x,-1.0-1.2*t,76,2.0,18),f); scared(f,.6,.5); aim_arrow(ga,f,(x+1.0,-1.2-1.2*t,hz(x+1.0,-1.2)+1.0),(1,-.10,-.05),1.15*ss(t/.12)); camera(f,(2.6+1.6*k,-8.6,hz(0,-8.6)+2.2),(1.4+1.5*k,2,hz(0,2)+1.6),21,-4+7*k,2.6,7)
elif SHOT=='B':        # what he sees over his shoulder
    alps((54,0,66)); slope(near=(0,8)); flanks(40,14,60,(-10,120)); peaks(down=False); wall(F,lambda t:12.5-8.5*t,20,50,210,3,chunks=120,mist=22,deep_=1.1,cs=(.1,.5))
    def frame(t,f): k=t/T; gone(f); y=-3.2*t; camera(f,(.5*sin(t*6),y,hz(0,y)+1.55+.07*abs(sin(t*11))),(1.2-2.4*k,24,hz(0,24)+5.5),19,-9+16*k,4.0,8)
elif SHOT=='D':        # the size of it
    alps((54,0,64)); slope(near=(0,-30)); peaks(down=False); R=random.Random(4); forest([(R.choice((-1,1))*R.uniform(34,120),R.uniform(-150,60)) for _ in range(110)],4); wall(F,lambda t:34-26*t,27,74,240,4,chunks=90,mist=22,cs=(.3,1.4)); r_=farrow(RC(),13)
    def frame(t,f): k=t/T; y=-30-5.5*t; go(dash(t,2,y,2,1.9,18),f); expr(f); yf=34-26*t; aim_arrow(r_,f,(-15,yf-7,hz(-15,yf-7)+8),(0,-1,-SL),1.0*ss((t-.35)/.25)); camera(f,(32-3*k,-50-4*k,hz(32,-50)+15),(-3,-10-10*k,hz(0,-10)+6),21,-5+7*k,1.6,11)
elif SHOT=='E':        # it gains
    alps((54,0,64)); slope(W=700,y0=-900); flanks(26,18,70,(-80,60)); peaks(up=False); V_=5.4; Y=lambda t:7.5-10.0*t; wall(F,Y,14,30,190,5,deep_=1.2,chunks=120,mist=20,cs=(.08,.30)); r_=farrow(RC(),2.0); spray(F,lambda t:(0,1.2-V_*t,hz(0,1.2-V_*t)+.12),22,.42,(0,1.2,.8),.5)
    def frame(t,f): k=t/T; y=1-V_*t; go(dash(t,0,y,0,2.05,20),f); scared(f,1,.8); eyes(f,0,0); aim_arrow(r_,f,(2.0,Y(t)-.4,hz(2,Y(t)-.4)+2.7),(0,-1,-SL),1.0*ss((t-.35)/.2)); camera(f,(8.0-.8*k,y-2.6,hz(8,y-2.6)+1.5),(0,y+1.7,hz(0,y+1.7)+1.9),20,-5+8*k,3,8)
elif SHOT=='F':        # through the forest
    alps((54,0,64)); slope(); peaks(down=False); R=random.Random(7); Y=lambda t:6.5-26*t; wall(F,Y,15,44,190,6,chunks=100,mist=20,cs=(.2,1.0)); pts=[(R.uniform(-15,15),-15+22*i/26+R.uniform(-.6,.6)) for i in range(26)]; tr=forest(pts,7,(.75,1.15)); R2=random.Random(8); D_=[(R2.uniform(-28,28),R2.uniform(.35,.6),R2.uniform(.6,1)) for _ in tr]
    snowbits([((6.5-y)/26+.02,(x,y,hz(x,y)+4),16,5,(0,-6,3),1.4) for x,y in pts],F,7,(.03,.14))
    for o,(x,y),(sw,tm,v_) in zip(tr,pts,D_):
        e0=tuple(o.rotation_euler)
        for f in range(-1,F+2): u=max(0,f/FPS-(6.5-y)/26+.03); q=clamp(u/tm)**1.6; o.rotation_euler=(e0[0]-rad(-(82+16*v_)*q),e0[1]+rad(sw)*q,e0[2]*0+.0); yy=y-13*v_*max(0,u-.12); o.location=(x+sw*.03*u*4,yy,hz(x,yy)-.25+1.1*ss(u/.4)); key(o,f,'location','rotation_euler')
    def frame(t,f): k=t/T; gone(f); camera(f,(10.5-1.5*k,-25,hz(10,-25)+9.0),(-1.0,-6,hz(0,-6)+3.6),22,-5+9*k,3.2,9)
elif SHOT=='G':        # one trunk
    alps((54,0,64)); slope(); peaks(down=False); flanks(26,9,40,(-20,50)); wall(F,lambda t:8.5-20*t,13,30,150,7,chunks=90,mist=18); bk=rough('bark',(.055,.036,.024),(.17,.115,.075),7,.95,1.2); wd=rough('inner',(.52,.33,.16),(.74,.53,.30),9,.8,.5); TE=.33; zb_=hz(0,2)
    def trunk(z0,z1,jag,up): 
        n=40; v=[];q=[]; 
        for i,u in enumerate(np.linspace(0,1,14)):
            for j in range(n): a=2*pi*j/n; r=.30*(1-.012*(z0+(z1-z0)*u))*(1+.07*noise.noise((cos(a)*4,sin(a)*4,(z0+(z1-z0)*u)*.8))); jg=.32*abs(noise.noise((cos(a)*5,sin(a)*5,3.3)))+.14*(j%3==0); z=z0+(z1-z0)*u; z=z+(jg if(jag=='t' and i==13) else -jg if(jag=='b' and i==0) else 0); v.append((r*cos(a),r*sin(a),z))
        q=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(13) for j in range(n)]; o=mesh('trk',v,q,bk,up,True); e=13*n if jag=='t' else 0; c=mesh('core',[(x*.96,y*.96,z) for x,y,z in v[e:e+n]]+[(0,0,(z1 if jag=='t' else z0)+(.10 if jag=='t' else -.1))],[(j,(j+1)%n,n) for j in range(n)],wd,up); return o
    b0=empty('tb'); b0.location=(0,2,zb_-.2); trunk(0,1.5,'t',b0); b1=empty('tt'); b1.location=(0,2,zb_+1.3); trunk(0,9,'b',b1); [cyl((0,0,1.0+.55*i),(1.3*cos(i*2.4),1.3*sin(i*2.4),1.25+.55*i),.035,bk,b1,8) for i in range(8)]
    snowbits([(TE-.02,(0,1.8,zb_+1.5),150,7,(0,-5,2.5),.25)],F,3,(.02,.10)); bits([(TE,(0,1.8,zb_+1.4),130,6,(0,-7,2.5),.2)],F,[wd],9,(.015,.075),stretch=0,shape='cone')
    def frame(t,f): k=t/T; gone(f); u=max(0,t-TE); b1.location=(.5*u,2-6.5*u,zb_+1.3+.5*u-2*u*u); b1.rotation_euler=(rad(150*u+60*u*u),rad(14*u),0); key(b1,f,'location','rotation_euler'); camera(f,(2.0-.3*k,-3.4,hz(2,-3.4)+1.0),(0,2,zb_+1.75),21,-6+9*k,2+6*exp(-abs(t-TE)*7),7)
elif SHOT=='H':        # a quiet morning, three friends
    alps((58,0,-62),4.4); slope(near=(0,0)); peaks(up=False); flanks(40,24,90,(-120,-14),5); g1,o1=person('ava.blend',MAG); g2,o2=person('gus.blend',GRN)
    def frame(t,f):
        k=t/T
        for i,(g,on,x0) in enumerate(((None,ON,1.9),(g1,o1,-.6),(g2,o2,-3.0))):
            who(g or hero); x=x0+.75*t; y=.3*sin(x*.3); go(run(t+i*.4,x,y,hz(x,y)-.10,90,.85,9,.52,i),f,on); expr(f,mouth_corner_puller=.35,eye_left_closure=blink(t,.7+i*.3),eye_right_closure=blink(t,.7+i*.3)); eyes(f,0,0)
        who(hero); camera(f,(4.6-1.3*k,6.4-.3*k,hz(4.5,6.4)+1.9),(.2+.8*k,-1.0,hz(0,0)+.75),23,-3+4*k,.9,7)
elif SHOT=='I':        # one step
    alps((56,0,-50)); slope(near=(0,0)); peaks(up=False); C1=[Crack(zig((.10,-.25),(9,1.3),40,.10,1),.62,13,.055,seed=1),Crack(zig((-.35,-.2),(-9,1.7),40,.10,2),.62,13,.055,seed=2),Crack(zig((-.1,-.45),(1.4,-6),24,.09,3),.70,9,.030,seed=3)]; snowbits([(.60,(-.05,-.22,hz(0,-.2)+.05),70,1.7,(0,-.4,1.0),.13)],F,3,(.006,.028)); snowbits([(.66+.012*i,(sg*(.3+.16*i),.1*0+.02*i,hz(sg*.16*i,.02*i)+.03),4,1.0,(0,0,.9),.08) for i in range(40) for sg in(-1,1)],F,4,(.006,.03)); per=lambda t,f:[c.set(t) for c in C1]
    def frame(t,f): k=t/T; u=min(t,.60)/.60; q=ss((t-.62)/.10); lf=.34*max(0,sin(pi*u))**.8; P=body((0,0,0),(8,0,0),(10+20*q,0,0),(.32+.12*q,-.12,.95+.15*q),(-.32-.12*q,-.05,.95+.18*q),(.14,.20,ANK),(-.10,.42-.66*ss(u),ANK+lf-.08*q),curl=.4,toes=[(.1,-1,-.4),(-.1,-1,-.38-.3*sin(pi*u))]); go((P,M.Translation((0,0,hz(0,0)-.06-.05*q+.04*exp(-abs(t-.62)*9)))),f); scared(f,.7*q,.3*q); eyes(f,0,-.3); camera(f,(1.35-.35*k,-2.15,hz(1.3,-2.15)+.62+.25*k),(-.02,.05,hz(0,0)+.34+.12*k),23,-4+6*k,1+5*exp(-abs(t-.64)*6),5)
elif SHOT=='J':        # the layers under his boot
    alps((56,0,-36)); a_=-.30; tp=lambda x:a_*x; cutface(W=4.2,D_=.60,top=lambda x:tp(x),name='slabf',layers=[(0,(.88,.93,.98)),(.4,(.70,.80,.93)),(1,(.55,.69,.88))]); sf=bpy.data.objects['slabf']; st_=snowtop(0,9,4.2,tp); cutface(W=4.2,D_=.13,top=lambda x:tp(x)-.60,name='weakf',res=(220,10),layers=[(0,(.42,.30,.36)),(.5,(.62,.44,.50)),(1,(.36,.25,.34))]); cutface(W=4.2,D_=6,top=lambda x:tp(x)-.73,name='bedf_',layers=[(0,(.42,.57,.80)),(.3,(.26,.42,.68)),(1,(.10,.20,.42))]); R=random.Random(3); gr=flat('grain',(.86,.72,.80),.35,coat=.5); G_=[]
    for i in range(900): x=R.uniform(-3.4,3.4); o=ball((0,0,0),1,gr,None,(1,1,1),8) if i==0 else bpy.data.objects.new('gn',G_[0][0].data); (s.collection.objects.link(o) if i else None); k_=R.uniform(.012,.034); o.scale=(k_,)*3; o.rotation_euler=(R.random()*3,R.random()*3,0); G_.append((o,x,tp(x)-.60-R.uniform(.01,.12),R.uniform(-.045,.0)))
    TE=.52; rd=RC(2.6); lines_=[mesh('rl',[(0,-.05,0),(sg*3.6,-.05,tp(sg*3.6)),(sg*3.6,-.05,tp(sg*3.6)-.075),(0,-.05,-.075)],[(0,1,2,3)],rd) for sg in(-1,1)]; ar=farrow(RC(),.95)
    def frame(t,f):
        k=t/T; u=max(0,t-TE); q=ss(u/.14); drop=-.075*q; sl=.32*u*u; up=min(t,TE)/TE; lf=.42*(1-ss(up))
        for o in(sf,st_): o.location=(sl,0,drop+a_*sl); key(o,f)
        for o,x,z,y in G_: o.location=(x+.10*sin(z*900)*q,y,z-.045*q*abs(sin(x*77))); (key(o,f) if f%2==0 or f<2 else None)
        for o in lines_: o.location=(0,0,-.625+drop*.6); o.scale=(clamp(u*7/3.6,1e-3,1),1,clamp(u*7/3.6,1e-3,1)); key(o,f,'location','scale')
        go((body((0,0,0),(6,0,0),(16,0,0),(.40,-.10,.98),(-.38,-.10,.98),(.15,.10,ANK),(-.12,-.18,ANK+lf),curl=.4,toes=[(.1,-1,-.38),(-.1,-1,-.38)]),M.Translation((.0+sl,.75,tp(0)+drop+a_*sl-.03+.04))@M.Rotation(rad(24),4,'Z')),f); scared(f,.6*q,.3*q); aim_arrow(ar,f,(1.75+.3*k,-.35,tp(1.75)-.25),(1,0,a_),1.0*ss((u-.45)/.2)); camera(f,(.30-.3*k,-3.7+.35*k,.50),(.0,.1,-.02),22,-4+6*k,1+3*exp(-u*5)*(u>0),7)
    for z in(0,1):
        pass
elif SHOT=='K':        # it runs across the whole slope
    alps((52,0,-60)); slope(near=(0,0)); peaks(up=False); flanks(70,40,120,(-150,60),6); pL=zig((0,7),(-62,17),90,.42,4); pR=zig((0,7),(62,12),90,.42,5); C1=[Crack(pL,.08,60,.42,seed=1,up=.12),Crack(pR,.08,60,.42,seed=2,up=.12),Crack(zig((-14,8.5),(-18,-26),40,.3,6),.45,40,.20,seed=3,up=.12),Crack(zig((17,8.0),(15,-28),40,.3,7),.45,40,.20,seed=4,up=.12)]; snowbits([(.08+abs(x)/60,(x,y,hz(x,y)+.2),3,2.2,(0,-.4,2.0),.3) for x,y in pL[::1]+pR[::1]],F,4,(.04,.20)); per=lambda t,f:[c.set(t) for c in C1]
    def frame(t,f): k=t/T; go(bst(t,.10,la=(.5,-.15,1.15),ra=(-.5,-.15,1.15),look=(0,0,30*sin(t*3)),x=0,y=1.0,rz=170),f); scared(f,1,.5); camera(f,(5-1.5*k,-13-3*k,hz(5,-13)+16+5*k),(-1,3.6,hz(0,3.6)),27,-8+13*k,1.4,11)
elif SHOT in 'LM':     # the slope lets go
    XM_=7.4 if SHOT=='M' else 40
    alps((50,0,-44 if SHOT=='L' else -60)); slope(hf=lambda x,y:sz(x,y)-.62*(np.abs(np.asarray(x))<15.5)*(np.asarray(y)<10.5)*(np.asarray(y)>-21)*(np.asarray(x)<XM_)); peaks(up=False); flanks(50,17,80,(-120,30),6); XM=7.0 if SHOT=='M' else 40; A_=1.0 if SHOT=='L' else 1.6
    sl_=lambda t,y:-(.5*A_*2.6*t*t+(.6 if SHOT=='M' else .25)*t)*(1+.10*sin(y*.7)); slabs_(-15,XM if SHOT=='M' else 15,-20,10,2.3 if SHOT=='L' else 2.1,lambda t,i,x,y:(.12*sin(i)*t,sl_(t,y)*(1+.06*sin(i*2.1)),.16*sin(t*7+i)*min(1,t),(4+9*t)*min(1,t*2+.2)),F,4); mc=lambda n:None; spray(F,lambda t:(random.Random(int(t*977)).uniform(-9,min(XM,9)),random.Random(int(t*991)).uniform(-6,9),hz(0,2)+random.Random(int(t*991)).uniform(-6,9)*0+.2),26,1.6,(0,-1,1.0),.8); R=random.Random(5); snowbits([(R.uniform(0,T),(x,y,hz(x,y)+.2),4,2.0,(0,-3,1.6),.3) for x,y in((R.uniform(-12,min(XM,12)),R.uniform(-14,9)) for _ in range(60))],F,5,(.03,.16))
    if SHOT=='M': g_,r_=farrow(GC(),2.2),farrow(RC(),3.0)
    def frame(t,f):
        k=t/T
        if SHOT=='L': y=.5+sl_(t,.5); w_=sin(t*8); go(bst(t,.26+.06*w_,la=(.62,-.10+.1*w_,1.20+.18*w_),ra=(-.62,-.10,1.20-.18*w_),look=(6,0,14*w_),tor=(14+6*w_,8*w_,0),w=.24,x=.2,y=y,rz=-20,z=hz(.2,y)+.12+.08*w_),f); scared(f,1,.7); eyes(f,0,-.2); camera(f,(2.6-.5*k,y*.85-3.9,hz(2.6,y*.85-3.9)+2.1),(0,y+.6,hz(0,y+.6)+.62),22,-7+11*k,2.6,7)
        else: x=-1.5+4.4*t; y=.5+sl_(t,.5)*.62; go(dash(t,x,y,84,2.0,16,z=hz(x,y)+.12),f); scared(f,.8,.5); aim_arrow(r_,f,(-.9,-1.9-2*k,hz(-.9,-1.9-2*k)+1.2),(0,-1,-SL),1.0*ss((t-.05)/.2)); aim_arrow(g_,f,(x+.75,y,hz(x+.75,y)+1.1),(1,0,.02),1.0*ss((t-.42)/.2)); camera(f,(3.4-.6*k,-9.6-1.6*k,hz(3.4,-9.6)+11),(.9+1.6*k,-.6-1.7*k,hz(0,-.6)+.3),24,6-9*k,1.6,10)
elif SHOT=='N':        # out of its path
    alps((54,0,64)); slope(near=(2,0)); flanks(10,30,60,(-60,40),4); R=random.Random(5); forest([(R.uniform(9,30),R.uniform(-12,34)) for _ in range(26)],5); peaks(down=False); wall(F,lambda t:24-19*t,16,30,190,8,X0=-30,xmax=-1.0,chunks=110,mist=20); spray(F,lambda t:(-1.2+4.4*min(t,1.4),0,hz(0,0)+.12),20,.42,(-1,0,.8),.5)
    def frame(t,f):
        k=t/T; u=min(t,1.35); x=-1.4+4.4*u; 
        if t<1.35: go(dash(t,x,-.2*t,84,2.0,18),f)
        else: q=ss((t-1.35)/.3); go(bst(t,.12,la=(.36,-.28,.72),ra=(-.40,-.2,1.05),look=(0,0,-62*q),tor=(20,0,-18*q),x=x,y=-.2*t,rz=84-66*q),f)
        scared(f,.8,.5); eyes(f,-.2*ss((t-1.3)/.2),0); camera(f,(4.3,-4.4,hz(4.3,-4.4)+1.5),(1.1+1.4*k,3,hz(1,3)+.95),20,-4+6*k,2.6,7)
elif SHOT=='O':        # it takes him
    alps((54,0,66)); slope(); flanks(24,14,60,(-60,60)); peaks(down=False); V_=4.6; Y=lambda t:5.6-8.2*t; wall(F,Y,13,28,190,9,chunks=150,mist=26,deep_=1.0,cs=(.08,.36)); spray(F,lambda t:(random.Random(int(t*977)).uniform(-1.6,1.6),Y(t)-1.0,hz(0,Y(t)-1)+random.Random(int(t*971)).uniform(.2,2.0)),26,1.2,(0,-4,.8),.6,.75)
    def frame(t,f):
        k=t/T; y=.8-V_*min(t,.95)-7.5*max(0,t-.95); q=ss((t-.80)/.18)
        if t<.86: go(dash(t,.05,y,3,2.0,20),f)
        else: u=t-.86; go(tumble(t,(.1,y,hz(0,y)+1.0+.5*sin(pi*min(1,u/.7))),-80*ss(u/.5),30*u,40*u,2),f)
        scared(f,1,.7+.3*q); eyes(f,0,0); camera(f,(.9-.3*k,y-3.3,hz(0,y-3.3)+1.15),(0,y+1.4,hz(0,y+1.4)+1.4),21,5-9*k,3.4+3*q,5)
elif SHOT=='P':        # inside
    world_col((.10,.24,.50),.75); lamp((1,-3,5),420,3,(28,0,10),(.92,.96,1)); lamp((-3,-2,-1),120,2,(90,0,-60),(.45,.68,1)); flowfield(F,190,(3.6,4.2,3.6),(1.2,-1.0,4.2),3,(.05,.50),(0,1.0,0)); [None for _ in range(1)]
    PF_=puffmesh(.62,True)
    for i in range(30): o=bpy.data.objects.new('pf',PF_[i%4]); s.collection.objects.link(o); R=random.Random(i); q_=R.uniform(.9,1.7); o.scale=(q_*1.4,q_,q_*.8); o.rotation_euler=(i,i*2,0); o.location=(R.uniform(-4.5,4.5),R.uniform(1.6,5.5),R.uniform(-4.5,4.5)); [(setattr(o,'location',V((o.location.x,o.location.y,(R0+3.2*f/FPS+4.5)%9-4.5))),key(o,f)) for R0 in[o.location.z] for f in range(-1,F+2)]
    snowbits([(i*.04,(random.Random(i).uniform(-1.4,1.4),-.8,random.Random(i+9).uniform(-1.6,1.2)),5,1.0,(.4,-.3,3.0),.3) for i in range(int(T/.04))],F,4,(.01,.05),0,.4); r_=farrow(RC(),1.2)
    def frame(t,f): k=t/T; go(tumble(t,(.05,.2,.0-.25*k),-14+20*sin(t*1.7),24*sin(t*1.3),20+30*t,4),f); scared(f,1,.55,blink(t,.8,1.6)); eyes(f,.1,0); aim_arrow(r_,f,(.98,-.35,.35-.3*k),(0,0,-1),1.0*ss((t-1.25)/.25)); camera(f,(.5-.7*k,-3.5+.3*k,.25),(0,.1,.0),25,-10+18*k,2.4,5)
elif SHOT=='Q':        # sinking through it
    alps((56,0,-30)); tp=lambda x:.06*sin(x*1.7)-.04*x; cutface(W=6,D_=9,top=tp,y=1.15,layers=[(0,(.72,.82,.94)),(.12,(.42,.58,.82)),(.3,(.20,.36,.64)),(.6,(.07,.16,.38))],name='cutb'); snowtop(1.15,12,6,tp); flowfield(F,330,(3.6,.62,2.0),(2.6,0,0),5,(.05,.34),(0,.62,-2.0),rollk=.8); R=random.Random(4); flowfield(F,60,(3.6,.8,.14),(3.2,0,0),6,(.08,.34),(0,.6,.06)); lamp((-1.6,-3.6,1.4),190,2.4,(66,0,-24),(.86,.94,1)); r_=farrow(RC(),1.5); spray(F,lambda t:(random.Random(int(t*977)).uniform(-2,2),.6,.15),20,.8,(1.5,0,.8),.7)
    def frame(t,f): k=t/T; z=-.45-1.75*ss(t/T*.92+.04); go(tumble(t,(-.1+.12*t,.35,z),-8+8*sin(t*2),16*sin(t*1.5)-10,14,6),f); scared(f,1,.4,blink(t,.7,1.6)); eyes(f,0,.3); aim_arrow(r_,f,(.95,-.25,z+.55),(0,0,-1),1.0*ss((t-.35)/.25)); camera(f,(.3-.4*k,-5.6+.2*k,-.55-.75*k),(0,.3,-.75-.75*k),25,-4+6*k,1.5,8)
elif SHOT in 'RSh':    # swim
    alps((50,0,-36)); slope(near=(0,0)); peaks(up=False); flanks(40,20,80,(-120,30),6); 
    V_=6.0; R=random.Random(6); C_=blocks()
    for i in range(420):   # the moving surface of the slide, carried with him, everything churning
        o=bpy.data.objects.new('sw',R.choice(C_)); s.collection.objects.link(o); x0,y0=R.gauss(0,3.4),R.uniform(-9,9); k=.08+.26*R.random()**2.6; w_=[R.uniform(-4,4) for _ in range(3)]; sp=R.uniform(-1.8,1.8); ph=R.uniform(0,6)
        if math.hypot(x0,y0)<.8: k*=.45
        for f in range(-1,F+2): t=f/FPS; y=(y0+sp*t+9)%18-9; Y_=y-V_*t; o.location=(x0,Y_,hz(x0,Y_)+.02+.16*sin(t*6+ph)); o.rotation_euler=[a*t+ph for a in w_]; key(o,f,'location','rotation_euler')
        linear(o)
    spray(F,lambda t:(random.Random(int(t*977)).uniform(-2.4,2.4),-V_*t+random.Random(int(t*971)).uniform(-1.5,3),hz(0,-V_*t+.6)+.2),24,.8,(0,-V_*.8,.25),.5); snowbits([(i*.035,(random.Random(i).uniform(-.9,.9),-V_*i*.035-.4,hz(0,-V_*i*.035-.4)+.3),7,1.9,(0,-V_,1.6),.3) for i in range(int(T/.035))],F,4,(.012,.06)); b_=farrow(BC(),1.1) if SHOT!='S' else None
    def frame(t,f):
        k=t/T; y=-V_*t; ph=t*2*pi*1.35; c_=lambda p:(.28,-.42*cos(p)-.12,TOP-.20+.55*max(-.35,sin(p))); a,b=c_(ph),c_(ph+pi); z=hz(0,y)-.62+.10*sin(t*7); P=body((0,0,10*sin(ph)),(16,0,-14*sin(ph)),(-14,0,10*sin(ph)),a,(-b[0],b[1],b[2]),(.15,.10+.26*sin(t*13),ANK+.15),(-.15,.10-.26*sin(t*13),ANK+.15),curl=.15,el=[(1.1,-.2,TOP),(-1.1,-.2,TOP)],toes=[(.1,-.3,-.9),(-.1,-.3,-.9)]); go((P,M.Translation((0,y,z))@M.Rotation(rad(4),4,'Z')@M.Rotation(rad(16),4,'X')),f)
        if SHOT=='S': pain(f,.75,.55+.3*sin(t*9)); eyes(f,0,.1); camera(f,(.62-.25*k,y-1.75,hz(0,y)+.85),(0,y-.18,hz(0,y)+.82),29,7-12*k,3.2,3.4)
        else: scared(f,.8,.65); eyes(f,0,.2); aim_arrow(b_,f,(1.05,y,hz(1.05,y)+.35),(0,0,1),1.0*ss((t-.2)/.2)); camera(f,(1.5-.4*k,y-2.7,hz(2,y-2.7)+1.65),(.1,y,hz(0,y)+.62),25,-7+12*k,3,6)
elif SHOT=='T':        # it stops
    alps((48,0,-52)); slope(near=(0,0)); peaks(up=False); flanks(50,19,80,(-140,30),6); Dp=lambda t:7.5*.24*(1-exp(-t/.24)); R=random.Random(9); C_=blocks()
    for i in range(520):
        o=bpy.data.objects.new('st',R.choice(C_)); s.collection.objects.link(o); x0,y0=R.gauss(0,5.5),R.uniform(-10,12); k=(.09+.36*R.random()**2.5)*(.42 if -1.2<x0<2.6 and -3.2<y0<1.4 else 1); w_=[R.uniform(-1,1) for _ in range(3)]; ph=[R.uniform(0,6) for _ in range(3)]
        for f in range(-1,F+2): t=f/FPS; d=Dp(max(0,t)); y=y0+1.8-d; o.location=(x0,y,hz(x0,y)+k*.12); o.rotation_euler=[a*d*1.6+b for a,b in zip(w_,ph)]; key(o,f,'location','rotation_euler')
        linear(o)
    spray(F,lambda t:(random.Random(int(t*977)).uniform(-5,5),random.Random(int(t*971)).uniform(-6,6),hz(0,random.Random(int(t*971)).uniform(-6,6))+.4),26,2.4,(0,-1.4,1.0),1.0,.5)
    def frame(t,f): k=t/T; q=exp(-t/.25); w_=q*sin(t*22); y=2.2-Dp(max(0,t)); P=body((0,0,0),(10,0,8*w_),(-20,0,0),(.24,-.30+.1*w_,TOP+.52),(-.62,-.25,TOP-.05+.1*w_),(.15,.10,ANK+.15),(-.15,-.05,ANK+.15),curl=.30,el=[(.9,-.3,TOP-.2),(-.9,-.3,TOP-.35)],toes=[(.1,-.3,-.9),(-.1,-.3,-.9)]); go((P,M.Translation((0,y,hz(0,y)-.62-.80*ss((t-.08)/.42)))),f); scared(f,1,.8); eyes(f,0,.3); camera(f,(1.4-.3*k,-1.9-.1*k,hz(1.4,-1.9)+1.75),(0,.6,hz(0,.6)+.40),23,-5+4*k,.7+7*q,8)
elif SHOT in 'UWZ':    # shut in: the snow cut open, tight around him like a mould
    alps((56,0,-30),3.0); under_light(1.3); tp=lambda x:.05*sin(x*2.3)+.04*sin(x*5.1); HD=(0,.12,-1.22); pz=lambda t:buried((.075,-.235,TOP-.02),(-.075,-.245,TOP-.035),t,(4,0,0),HD,tilt=-6) if SHOT=='Z' else buried(t=t,look=(-8,0,8),c=HD); L3=[(0,(.80,.87,.95)),(.10,(.56,.70,.88)),(.26,(.26,.43,.70)),(.55,(.10,.21,.45))]
    P0,m0=pz(0); mo=Mould(P0,m0); GP=.40 if SHOT=='U' else .035; h0=(m0@P0.get('head')).to_translation(); sd=lambda x,z:min(mo.d(x,z),(math.hypot(x-h0.x,z-h0.z-.02)-.27) if SHOT=='Z' else 9); cutface(W=6.5,D_=6.5,hole=lambda x,z:sd(x,z)<GP,top=tp,layers=L3,res=(420,330),sd=sd,lv=GP); cutface(W=6.5,D_=6.5,top=tp,y=.46,layers=[(0,(.20,.34,.58)),(.3,(.07,.16,.36))],name='cutb'); snowtop(0,16,6.5,tp); [lump((R.uniform(-4,4),R.uniform(.05,5),tp(0)+.04),R.uniform(.08,.30),(i,i,i)) for R in[random.Random(4)] for i in range(80)]; fz=[]
    if SHOT=='U':
        R=random.Random(3); n=0
        while len(fz)<620:
            x,z=R.uniform(-1.3,1.3),R.uniform(-2.7,-.12); d=mo.d(x,z)
            if .055<d<.46: k_=R.uniform(.05,.105); fz.append((lump((x,0,z),k_,(R.random()*6,)*3),x,z,R.uniform(-.02,.36),R.uniform(0,6),R.uniform(.5,1)))
    if SHOT=='Z': pk=lamp((h0.x,-.24,h0.z-.02),9,.12,(0,0,0),(.45,.85,1),kind='POINT')
    def frame(t,f):
        k=t/T
        if SHOT=='U':
            q=ss((t-.10)/.42); w_=1-q; P,m=buried(la=(.44+.10*w_*sin(t*18),-.26,1.10+.10*w_*sin(t*13)),ra=(-.42,-.10+.1*w_*sin(t*15),1.05+.10*w_*sin(t*14)),t=t,look=(-8,0,8),c=HD); go((P,m),f); scared(f,1,.5,blink(t,.9)); eyes(f,.1,.2)
            for o,x,z,y,ph,v in fz: o.location=(x+w_*(.42*sin(t*9*v+ph)+.25*x),y,z+w_*(.30*cos(t*8*v+ph))); o.rotation_euler=(ph+5*w_*v,ph*2+4*w_,0); key(o,f,'location','rotation_euler')
            camera(f,(.40-.3*k,-3.05+.2*k,-.55),(0,.2,-1.00),23,-4+6*k,.7+5*exp(-abs(t-.48)*8),7)
        elif SHOT=='W': go(buried(t=t,look=(-8+3*sin(t*3),0,8+5*sin(t*2)),c=HD,j=1.4*(1 if (t%.9)<.55 else 0)),f); pain(f,.7*(.5+.5*sin(t*7)),.2); eyes(f,0,.3); camera(f,(-.42+.35*k,-2.5+.35*k,-.55-.1*k),(0,.2,-.88),24,4-6*k,.9,6)
        else: go(pz(t),f); b=.5+.5*sin(t*3.4); expr(f,mouth_open=.10+.14*b,eye_left_closure=.85,eye_right_closure=.85,eyebrows_left_inner_up=.5,eyebrows_right_inner_up=.5); eyes(f,0,0); pk.data.energy=5+7*b; pk.data.keyframe_insert('energy',frame=f); camera(f,(.30-.25*k,-2.1+.4*k,-.38),(-.03,.1,-.62),27,-3+5*k,.6,6)
elif SHOT in 'VYi':    # face to face with it
    world_col((.10,.20,.42),.55 if SHOT=='V' else .8); lamp((-.9,-1.4,2.6),30 if SHOT=='V' else 46,.7,(32,0,-24),(.55,.78,1)); lamp((.8,-1.6,1.2),7 if SHOT=='V' else 16,.6,(80,0,28),(.40,.66,1)); CK=winterwear and None; R=random.Random(5); hc=V((0,-.02,TOP+.07)); 
    for i in range(460):
        d=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(); 
        if d.y<-.30 and abs(d.x)<.62 and abs(d.z)<.62: continue
        if SHOT!='V' and d.x>.1 and d.y<.25 and abs(d.z)<.75: continue
        rr=R.uniform(.27,.50) if SHOT=='V' else R.uniform(.38,.62); k=R.uniform(.09,.20); o=lump(tuple(hc+V((d.x*rr*1.0,d.y*rr*1.15,d.z*rr*1.1))),k,(R.uniform(0,6),R.uniform(0,6),0))
        if o.location.y<-.02 and abs(o.location.x)<.12 and abs(o.location.z-hc.z)<.17: bpy.data.objects.remove(o); continue
        if o.location.z<TOP-.05 and o.location.y>-.35: o.location.z-=.02
    if SHOT!='V': pk=lamp((0,-.19,TOP-.02),.55,.04,(0,0,0),(.55,.88,1),kind='POINT')
    G_={}; snowbits([(.1+.25*i,(R.uniform(-.2,.2),-.25,TOP+.42),5,.15,(0,0,-.2),.06) for i in range(int(T/.25))],F,3,(.002,.008),3)
    def frame(t,f):
        k=t/T; z0=0
        if SHOT=='V': P,m=stand(t,0,look=(2,0,3),tor=(0,0,0)); go((P,M()),f); scared(f,.9,.12,blink(t,.55)); q=keys(t,[(0,-.3),(.35,-.3),(.6,.32),(1.0,.32),(1.2,0),(1.6,0)]); eyes(f,q,.12*sin(t*3)); camera(f,(.10-.06*k,-1.05+.10*k,TOP+.11),(0,-.05,TOP+.07),40,-8+4*k,.5,3)
        else: q=ss(t/(.75 if SHOT=='Y' else .22)); sp=.060+.012*ss((t-1.0)/.7); la=(.30*(1-q)+sp*q,-.36*(1-q)-(.275)*q,TOP-.42*(1-q)-.075*q-.02); ra=(-la[0],la[1]-.012,la[2]-.014); P=body((0,0,0),(0,0,0),(2,0,3),la,ra,(.14,0,ANK),(-.14,0,ANK),curl=.32,el=[(.40,-.32,TOP-.62),(-.40,-.32,TOP-.62)]); go((P,M()),f); b=.5+.5*sin(t*4); expr(f,mouth_open=.12+.15*b,eyebrows_left_inner_up=.7,eyebrows_right_inner_up=.7,eye_left_closure=max(.15,blink(t,.9,1.9)),eye_right_closure=max(.15,blink(t,.9,1.9))); eyes(f,0,-.25); camera(f,(.98-.16*k,-.62-.10*k,TOP+.10),(0,-.10,TOP+.01),34,6-8*k,.7,3.4)
elif SHOT=='X':        # before it stops: hands up
    alps((52,0,-36)); slope(near=(0,0)); peaks(up=False); flanks(40,20,80,(-120,30),6); R=random.Random(6); C_=blocks(); Dp=lambda t:5.2*t-1.0*t*t if t<2.6 else 6.76
    for i in range(420):
        o=bpy.data.objects.new('sw',R.choice(C_)); s.collection.objects.link(o); x0,y0=R.gauss(0,3.2),R.uniform(-8,9); k=.08+.26*R.random()**2.6; w_=[R.uniform(-2,2) for _ in range(3)]; ph=R.uniform(0,6)
        if math.hypot(x0,y0)<.75: k*=.45
        for f in range(-1,F+2): t=f/FPS; Y_=y0-Dp(max(0,t)); o.location=(x0,Y_,hz(x0,Y_)+.02+.10*sin(t*5+ph)*(1-t/T)); o.rotation_euler=[a*Dp(max(0,t))*.4+ph for a in w_]; key(o,f,'location','rotation_euler')
        linear(o)
    spray(F,lambda t:((1 if int(t*977)%2 else -1)*random.Random(int(t*977)).uniform(1.0,2.6),-Dp(max(0,t))+random.Random(int(t*971)).uniform(-1.5,3),hz(0,-Dp(max(0,t))+.6)+.2),20,.8,(0,-3,.3),.6)
    def frame(t,f):
        k=t/T; y=-Dp(t); q=ss((t-.95)/.5); w_=(1-q)*sin(t*9); la=(.52*(1-q)+.075*q,-.40*(1-q)-.235*q,(TOP+.10*w_)*(1-q)+(TOP-.01)*q); ra=(-la[0],la[1]-.01,(TOP-.10*w_)*(1-q)+(TOP-.025)*q); P=body((0,0,0),(14,0,6*w_),(-6+8*q,0,6*w_),la,ra,(.15,.10,ANK+.15),(-.15,-.05,ANK+.15),curl=.3,el=[(.9,-.3,TOP-.35),(-.9,-.3,TOP-.35)],toes=[(.1,-.3,-.9),(-.1,-.3,-.9)]); go((P,M.Translation((0,y,hz(0,y)-.72-.10*k))@M.Rotation(rad(12),4,'X')),f); scared(f,.9*(1-q)+.4,.55*(1-q)+.1,blink(t,1.2)); eyes(f,0,0); camera(f,(1.0-.5*k,y-2.6+.35*k,hz(0,y)+1.05),(0,y,hz(0,y)+.66),29,-5+8*k,2.6-1.6*k,4.5)
elif SHOT in 'ad':     # a: she digs. d: far away, a helicopter
    alps((54,0,-46)); slope(near=(0,0)); peaks(up=False,seed=.0); flanks(50,20,80,(-140,-8),6)
    if SHOT=='a':
        rubble((0,0),(6,6),260,3,(.06,.26),keep=lambda x,y:math.hypot(x-.15,y+1.25)>.55); [lump((.35+R.gauss(0,.35),-1.25+R.gauss(0,.22),hz(.35,-1.25)+.02+abs(R.gauss(0,.12))),R.uniform(.10,.22),(R.random()*6,)*3) for R in[random.Random(8)] for _ in range(46)]; sh=shovel(); sn=ball((0,0,0),1,bpy.data.materials['blockm'],None,(1,1,1),20); g=(.12,-1.20); PH=lambda t:(t*1.45+.2)%1; [lump((-.95+R.gauss(0,.3),-.9+R.gauss(0,.35),hz(-.95,-.9)+.12+abs(R.gauss(0,.1))),R.uniform(.09,.2),(R.random()*6,)*3) for R in[random.Random(2)] for _ in range(40)]
        snowbits([((i+.62)/1.45-.2/1.45,(-.3,-1.1,hz(0,-1.1)+.85),42,1.4,(-2.6,.5,1.2),.12) for i in range(4)],F,3,(.015,.08),7)
        def frame(t,f):
            k=t/T; u=PH(t); q=ss(u/.35)*(1-ss((u-.45)/.3)); up=ss((u-.40)/.22)*(1-ss((u-.80)/.2)); z0=hz(0,-.45); la=(.14-.05*up,-.68+.06*up,.72-.08*q+.13*up); ra=(-.13,-.36-.04*up,.98-.05*q+.03*up); P,m=stand(t,.26+.08*q,la,ra,(26,0,-10*up),(46-14*up,0,-26*up),w=.20,curl=.85,x=0,y=-.35); m=M.Translation((0,0,z0))@m; go((P,m),f); pain(f,.35,.3); eyes(f,0,-.3)
            h1=m@P.get('hand_l').to_translation(); h2=m@P.get('hand_r').to_translation(); d=V((.50-.1*up,-.50,-.70+(.30 if os.environ.get('WIDE') else .62)*up)).normalized(); sh.location=(h1+h2)/2+V((0,-.05,-.02))+d*.12; sh.rotation_quaternion=(-d).to_track_quat('Z','Y'); key(sh,f,'location','rotation_quaternion'); hide([sn]); camera(f,(1.5-.4*k,-2.9+.2*k,hz(1.5,-2.9)+1.35),(-.05,-.75,hz(0,-.75)+.66),25,-5+8*k,1.9,6)
    else:
        WD=os.environ.get('WIDE') and not os.environ.get('CAM2'); H_,rt=heli(); rubble((0,0),(14,12),320,3,(.10,.6)); 
        def frame(t,f): k=t/T; gone(f) if 0 else go(bst(t,.02,la=(.20,-.30,1.50),ra=(-.40,-.10,.95),look=(-8,0,0),x=-.9,y=-2.2,rz=8),f); expr(f); H_.location=(9-3.2*t,-78+17*t,hz(0,-40)+17+.6*t); H_.scale=(1.2,)*3; H_.rotation_euler=(rad(-7),rad(5),rad(196)); key(H_,f,'location','rotation_euler'); rt.rotation_euler=(0,0,t*34); key(rt,f,'rotation_euler'); camera(f,(.5-.4*k,3.8-.3*k,hz(.4,3.8)+1.9),(2.2-1.5*k,-60,hz(0,-60)+(27 if not WD else 18-2*k)),29+4*k if not WD else 27,-3+4*k,1,9)
elif SHOT in 'bc':     # ten people
    alps((52,0,-40)); [setattr(o,'hide_render',False) for o in[]]; m1=flat('lit',(.02,.42,.10),.45,em=.12,emc=(.02,.75,.15)); m2=flat('snowman',(.30,.38,.52),.8); me=statue(m1,10,None); src=[o for o in bpy.data.objects if o.name=='stat'][0]; src.hide_render=True; hide(HERO); fl=lambda x,y:.10*np.sin(np.asarray(x)*.6)*np.sin(np.asarray(y)*.5)+.14*np.maximum(np.asarray(y)-3,0); slope(hf=fl); peaks(down=False,up=True); O=[]; XY=[(x*.86,y) for y,xs in((0,(-1,0,1)),(1.3,(-1.5,-.5,.5,1.5)),(2.6,(-1,0,1))) for x in xs]; lost={4} if SHOT=='b' else {0,2,3,4,6,7,9}; order=sorted(lost)
    for i,(x,y) in enumerate(XY):
        z=float(fl(x,y))+y*.72; (lump((x,y+.12,z-.47),(.92,.9,.75),(0,0,i)) if y>1 else None)
        for lit in(1,0):
            o=bpy.data.objects.new('fig',me if lit else (me2:=me.copy())); s.collection.objects.link(o); o.location=(x,y,z-.02); o.rotation_euler=(0,0,rad(-x*5))
            if not lit: o.data.materials.clear(); o.data.materials.append(m2)
            for f in range(-1,F+2):
                t=f/FPS; pop=ss((t-.04*i)/.22) if SHOT=='b' else 1; off=(i in lost) and t>(1.15 if SHOT=='b' else .45+.16*order.index(i) if i in order else 9); fall=ss((t-(1.15 if SHOT=='b' else .45+.16*order.index(i))-.15)/.7) if i in lost else 0; vis=(lit and not off) or (not lit and off); o.scale=(1,1,max(1e-3,pop)) if vis else (1e-4,)*3; o.location.z=z-.02-1.95*fall*(not lit); key(o,f,'location','scale')
            for c_ in curves(o):
                if c_.data_path=='scale': [setattr(kp,'interpolation','CONSTANT') for kp in c_.keyframe_points if i in lost]
    snowbits([((1.15 if SHOT=='b' else .45+.16*j)+.05,(XY[i][0],XY[i][1]-.1,.9+XY[i][1]*.75),40,1.2,(0,-.3,.8),.25) for j,i in enumerate(order)],F,3,(.012,.05))
    def frame(t,f): k=t/T; camera(f,(.9-.8*k,-5.4+.4*k,2.0),(.0,1.3,1.62),25,-3+4*k,.9,9)
elif SHOT=='e':        # a friend with a beacon
    alps((54,0,-52)); slope(near=(0,0)); peaks(up=False); flanks(40,20,80,(-120,-10),6); rubble((0,0),(7,7),300,4,(.08,.42),keep=lambda x,y:math.hypot(x,y)>.5); bc=beacon()
    def frame(t,f):
        k=t/T; w_=.02*sin(t*6); sw=9*sin(t*2.6); P,m=stand(t,.08,(.10+w_,-.50,TOP-.30),(-.36,-.14,1.0),(20,0,sw*.4),(14,0,sw),w=.18,curl=.75,x=0,y=0,rz=6); m=M.Translation((0,0,hz(0,0)))@m; go((P,m),f); expr(f,eyebrows_left_down=.6,eyebrows_right_down=.6,mouth_open=.18,eye_left_closure=blink(t,.7),eye_right_closure=blink(t,.7)); eyes(f,.1,-.5); h=m@P.get('hand_l'); c=h.to_translation()+h.to_quaternion()@V((0,.085,0))+V((-.01,-.035,.035)); bc.location=c; bc.rotation_quaternion=(M.Rotation(rad(16+sw),4,'Z')@M.Rotation(rad(-32),4,'X')).to_quaternion(); key(bc,f,'location','rotation_quaternion'); camera(f,(.50-.22*k,-1.62+.12*k,hz(0,0)+1.40),(.03,-.22,hz(0,0)+1.36),31,-5+7*k,1.3,4)
elif SHOT=='f':        # light
    alps((40,0,-10),4.6); world_col((.22,.45,.85),.9); R=random.Random(4); TE=.10; mk=lambda u:.12+.62*u
    for i in range(230): a=R.uniform(0,2*pi); z=R.uniform(-.1,1.15); r=.62+.16*z+R.uniform(0,.28); lump((r*cos(a),r*sin(a),z),R.uniform(.10,.24),(R.random()*6,)*3)
    sh=shovel(); FRB=[(lump((.5*cos(i*2.4)*(i/16)**.5,.5*sin(i*2.4)*(i/16)**.5,.98),.26,(i,i,i)),i) for i in range(16)]; lamp((0,-.2,-.3),5,.4,(180,0,0),(.5,.75,1)); snowbits([(TE+.05*j,(R.uniform(-.3,.3),R.uniform(-.3,.3),.9),9,1.5,(0,.3,-.6),.3) for j in range(5)],F,5,(.006,.022),6)
    def frame(t,f):
        k=t/T; q=ss((t-TE)/.22)
        for o,i in FRB: a=i*2.4; r=.5*(i/16)**.5; o.location=((r+1.5*q)*cos(a),(r+1.5*q)*sin(a),.98+.6*q); o.scale=(.26*(1-.55*q),)*3; key(o,f,'location','scale')
        h=ss((t-.30)/.35); P=body((0,0,0),(46,0,0),(22,0,0),(.34,-.22,.70),(-.10,-.62-.16*h,.96-.42*h),(.22,.35,ANK+.1),(-.22,.30,ANK+.1),curl=.18,kn=[(.4,-2.5,.6),(-.4,-2.5,.6)]); m=M.Translation((.05,.62,.72)); go((P,m),f); h_=(m@P.get('hand_l')); h_=h_.to_translation()+h_.to_quaternion()@V((0,.08,0)); expr(f,mouth_open=.35,mouth_corner_puller=.6,eyebrows_left_up=.7,eyebrows_right_up=.7); eyes(f,0,-.5); sh.rotation_quaternion=V((0,0,-1)).rotation_difference(V((.12,-.85,.35))); sh.location=h_-sh.rotation_quaternion@V((0,0,.20)); key(sh,f,'location','rotation_quaternion'); camera(f,(.04,.0,-.35),(.03,.07,1.5),21,-8+14*k,1.6,5)
elif SHOT=='j':        # when the snow moves
    alps((54,0,66)); slope(near=(0,0)); flanks(34,13,60,(-40,70)); peaks(down=False); wall(F,lambda t:31-15.5*t,18,46,210,1,chunks=110,mist=22); C1=[Crack(zig((0,3.0),(14,4.6),44,.14,1),.15,22,.13,seed=1,up=.05),Crack(zig((0,3.0),(-14,4.2),44,.14,2),.15,22,.13,seed=2,up=.05)]; per=lambda t,f:[c.set(t) for c in C1]
    def frame(t,f):
        k=t/T; q=ss((t-.35)/.3)*(1-ss((t-1.45)/.2)); y=.2-5.4*max(0,t-1.55)
        w_=ss((t-1.38)/.32); a=(bst(t,.05+.05*q,la=(.36,-.18,1.0+.1*q),ra=(-.36,-.18,1.0+.1*q),look=(-6*q,0,66*q),tor=(6,0,30*q),x=.1,y=.2) if w_<1 else None); b=(dash(t,.1,y,3,2.05,20*ss((t-1.45)/.3)) if w_>0 else None); go(blend(a,b,w_) if a and b else a or b,f)
        scared(f,.4+.6*q if t<1.5 else 1,.25+.5*ss((t-.5)/.3),blink(t,.25)); eyes(f,.15*q,0); camera(f,(.75-.25*k,y-2.0+.15*k,hz(0,y-2.0)+1.0),(0,y+4,hz(0,y+4)+1.45),20,4-6*k,1.6+1.8*k,5)
s.cycles.transparent_max_bounces=10
for f in range(-1,F+2): frame(f/FPS,f)
after(); render(F,per)
