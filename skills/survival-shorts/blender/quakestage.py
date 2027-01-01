"""A dining room that shakes: doorway, bookcase, strong table, hanging lamp, window; things that fall, bounce and come to rest; a brick front; an old mud brick house. Used by earthquake.py."""
import bmesh
_f=open(os.path.join(HERE,'firestage.py')).read(); exec(cutout(_f,'def paper(','def burnt(')); exec(cutout(_f,'def planks(','class House')); exec(cutout(_f,'def ball(','YD=(')); exec(cutout(_f,'def bed(','class Room'))
_h=open(os.path.join(HERE,'house_fire.py')).read(); exec(cutout(_h,'def farrow(','def moon(')); exec(cutout(_h,'def cross(','C0=')); exec(cutout(open(os.path.join(HERE,'avalanche.py')).read(),'def blend(','gone=lambda'))
_sh=open(os.path.join(HERE,'shaft.py')).read(); exec(cutout(_sh,'def lying(','def twin()')); exec(cutout(_sh,'def sparks(','def dust('))
YB,HC=2.0,2.5   # the back wall, the ceiling
def quiver(t,a=0): return sin(t*19.5+a)*.6+sin(t*31+a*2.3)*.4
def shake(R_,F,k=lambda t:1):   # the whole room moves, and everyone in it
    for f in range(-1,F+2): t=f/FPS; q=k(t); R_.location=(.040*q*quiver(t),.022*q*quiver(t,1.7),.016*q*quiver(t,3.1)); R_.rotation_euler=(rad(.5)*q*quiver(t,.8),rad(.9)*q*quiver(t,2.2),rad(.4)*q*quiver(t,4)); key(R_,f,'location','rotation_euler')
# ---------- falling things: released at te from p with speed v, they bounce on z=zf and lie flat
def fall(o,te,p,v,F,zf=.03,spin=(5,3,2),r0=(0,0,0),e=.30,ymin=None,xmax=None):
    N=4; dt=1/(FPS*N); p=list(p); v=list(v); r=list(r0); w_=list(spin); t=-1/FPS; rest=False; T_=[]
    for f in range(-1,F+2):
        o.location=p; o.rotation_euler=r; key(o,f,'location','rotation_euler')
        for _ in range(N):
            if t>=te and not rest:
                v[2]-=9.8*dt
                for a in range(3): p[a]+=v[a]*dt; r[a]+=w_[a]*dt
                if p[2]<zf and v[2]<0:
                    p[2]=zf; v[2]*=-e; v[0]*=.55; v[1]*=.55; w_=[x*.45 for x in w_]
                    if v[2]<.35: rest=True; T_=[round(r[0]/(pi/2))*(pi/2),round(r[1]/(pi/2))*(pi/2),r[2]]
            elif rest: r=[a+(b-a)*min(1,dt*18) for a,b in zip(r,T_)]; p[0]+=v[0]*dt; p[1]+=v[1]*dt; v[0]*=1-6*dt; v[1]*=1-6*dt
            t+=dt
    linear(o); return o
BOOK=((.42,.06,.05),(.06,.16,.34),(.75,.55,.16),(.07,.25,.17),(.72,.68,.58),(.30,.10,.24),(.82,.34,.08),(.10,.11,.13))
def bookmat(i): c=BOOK[i%8]; return bpy.data.materials.get('bk%d'%(i%8)) or flat('bk%d'%(i%8),c,.55)
def book(i,R,par=None):   # a closed book: cover and paper
    w_,d,h=R.uniform(.028,.055),R.uniform(.15,.19),R.uniform(.20,.28); o=box((0,0,0),(w_,d,h),bookmat(i),par,.003); pg=bpy.data.materials.get('pages') or flat('pages',(.80,.76,.66),.9); box((0,-.004,0),(w_*.72,d-.002,h*1.004),pg,o); return o,w_,h
def bookcase(F,par,x=.15,ang=lambda t:0,loose=True,w=1.0,h=2.05,seed=3,zf=.03,y=None,rz=0,thr=(8,32)):   # hinge on its front foot; ang(t) degrees toward the lens; books leave as it tips
    R=random.Random(seed); wd=bpy.data.materials.get('casew') or rough('casew',(.20,.105,.050),(.30,.165,.080),3,.5,.2); d=.30; y=YB-d-.02 if y is None else y; e=empty('case'); e.parent=par; e.location=(x,y,0); B_=[]
    [box((sx*(w/2-.015),d/2,h/2),(.03,d,h),wd,e,.004) for sx in(-1,1)]; box((0,d-.008,h/2),(w-.05,.012,h-.02),wd,e); ZS=[.06,.47,.88,1.29,1.70,h-.016]; [box((0,d/2,z),(w-.055,d-.012,.028),wd,e,.003) for z in ZS]
    for z in ZS[:-1]:
        u=-w/2+.05
        while u<w/2-.09:
            if R.random()<.16: u+=R.uniform(.05,.13); continue
            o,bw,bh=book(R.randrange(8),R,None); o.parent=par; B_.append((o,V((u+bw/2,d/2-.02+R.uniform(-.01,.02),z+.014+bh/2)),rad(R.uniform(-3,3)),R.uniform(*thr),z)); u+=bw+.003
    RZ=M.Rotation(rad(rz),4,'Z')
    mat=lambda t:M.Translation((x,y,0))@RZ@M.Rotation(rad(ang(t)),4,'X')
    for f in range(-1,F+2): e.rotation_euler=(rad(ang(f/FPS)),0,rad(rz)); key(e,f,'rotation_euler')
    for o,q,tl,th,z in B_:
        te=next((i/120 for i in range(-4,F*4+8) if ang(i/120)>=th),None) if loose else None; n=F if te is None else min(F,int(te*FPS)); m0=mat(0)
        if te is not None:
            p1=mat(te)@q; p0=mat(te-.02)@q; v=(p1-p0)/.02; v=v+(RZ.to_3x3()@V((R.gauss(0,.35),-R.uniform(.5,1.9),R.uniform(.1,.9)))); r=(mat(te)@M.Rotation(tl,4,'Y')).to_euler(); fall(o,te,p1,v,F,zf+R.uniform(0,.05),(R.uniform(-2,10),R.gauss(0,5),R.gauss(0,4)),r)
            for f in range(-1,min(F+1,int(te*FPS))+1): m=mat(f/FPS)@M.Translation(q)@M.Rotation(tl,4,'Y'); o.location=m.to_translation(); o.rotation_euler=m.to_euler(); key(o,f,'location','rotation_euler')
        else:
            for f in range(-1,F+2): m=mat(f/FPS)@M.Translation(q)@M.Rotation(tl+.03*quiver(f/FPS,z*9+q.x*20),4,'Y'); o.location=m.to_translation(); o.rotation_euler=m.to_euler(); key(o,f,'location','rotation_euler')
    return e
tip=lambda te,d=.75,a0=4,a1=84:(lambda t:a0*.5*(1+quiver(t))*(t<te)+(a0+(a1-a0)*min(1,max(0,(t-te)/d))**2.2 if t>=te else 0))   # rocks, then goes over
def table(par,x=.95,y=.1,w=1.35,d=.85,h=.76,col=((.36,.19,.085),(.50,.285,.135))):
    m=bpy.data.materials.get('oak') or rough('oak',*col,2.2,.38,.15); e=empty('tab'); e.parent=par; e.location=(x,y,0); box((0,0,h-.025),(w,d,.05),m,e,.010); [box((sx*(w/2-.07),sy*(d/2-.07),(h-.05)/2),(.085,.085,h-.05),m,e,.006) for sx in(-1,1) for sy in(-1,1)]; [box((0,sy*(d/2-.07),h-.10),(w-.2,.03,.10),m,e) for sy in(-1,1)]; [box((sx*(w/2-.07),0,h-.10),(.03,d-.2,.10),m,e) for sx in(-1,1)]; e['h']=h; return e
def chair(par,x,y,rz=0):
    m=bpy.data.materials.get('chw') or rough('chw',(.055,.060,.065),(.085,.09,.095),3,.5,.1); e=empty('ch'); e.parent=par; e.location=(x,y,0); e.rotation_euler=(0,0,rad(rz)); box((0,0,.45),(.42,.42,.035),m,e,.008); [box((sx*.18,sy*.18,.22),(.035,.035,.44),m,e) for sx in(-1,1) for sy in(-1,1)]; [box((sx*.18,.18,.70),(.035,.03,.52),m,e) for sx in(-1,1)]; [box((0,.18,z),(.36,.022,.07),m,e,.004) for z in(.68,.90)]; return e
def pendant(par,x=.95,y=.1,L=.80,on=1.8):   # hangs from its empty; turn it to swing it
    e=empty('pend'); e.parent=par; e.location=(x,y,HC); bk=flat('pblk',(.02,.02,.022),.4); cyl((0,0,0),(0,0,-L),.006,bk,e,8); cyl((0,0,0),(0,0,-.025),.05,bk,e,20); bpy.ops.mesh.primitive_cone_add(radius1=.24,radius2=.05,depth=.20,end_fill_type='NOTHING',location=(0,0,-L-.08),vertices=40); o=bpy.context.object; o.parent=e; o.data.materials.append(flat('shade',(.80,.30,.07),.35)); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.006; bpy.ops.object.shade_smooth_by_angle(); ball((0,0,-L-.12),.048,glow('bulb',(1,.80,.48),on*5),e,(1,1,1),24); lamp((0,0,-L-.22),10*on,.08,(0,0,0),(1,.80,.52),e,kind='POINT'); return e
def swingp(e,F,a=24,ph=0): [(setattr(e,'rotation_euler',(rad(a*.6)*sin(f/FPS*4.1+ph+1),rad(a)*sin(f/FPS*3.5+ph),0)),key(e,f,'rotation_euler')) for f in range(-1,F+2)]
def picture(par,x,z,w,h,i=0,F=0,te=None,y=YB-.02):
    e=empty('pic'); e.parent=par; box((0,0,-h/2),(w,.022,h),flat('pfr%d'%(i%3),((.06,.05,.045),(.55,.40,.18),(.66,.64,.60))[i%3],.4),e,.004); box((0,-.013,-h/2),(w-.07,.004,h-.07),rough('pim%d'%i,BOOK[i%8],BOOK[(i*3+2)%8],2.2+i,.7,0),e)
    if te is not None: fall(e,te,(x,y,z),(.1,-.5,0),F,.06,(1.5,.6,.4))
    else: [(setattr(e,'location',(x,y,z)),setattr(e,'rotation_euler',(0,rad(5)*quiver(f/FPS,i),0)),key(e,f,'location','rotation_euler')) for f in range(-1,F+2)]
    return e
def vase(par,col=(.05,.28,.34),k=1): o=lathe_([(0,.045),(.03,.06),(.10,.085),(.17,.075),(.22,.040),(.27,.035),(.30,.050)],flat('vase%s'%(col,),col,.15,coat=.6),k); o.parent=par; return o
def lathe_(P,m,k=1,n=36): v=[(r*cos(2*pi*j/n)*k,r*sin(2*pi*j/n)*k,(z-.15)*k) for z,r in P for j in range(n)]; q=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]; return mesh('lth',v,q+[tuple(range(n-1,-1,-1))],m,None,True,.004)
def plate(par): o=lathe_([(.14,.0),(.140,.06),(.145,.09),(.165,.13)],flat('plate',(.80,.80,.78),.15,coat=.5)); o.parent=par; return o
def tv(par): e=empty('tv'); e.parent=par; bk=flat('tvb',(.012,.012,.014),.25,coat=.3); box((0,0,.40),(1.02,.045,.60),bk,e,.008); box((0,-.0235,.40),(.98,.002,.56),flat('tvs',(.02,.03,.045),.08,coat=1),e); box((0,0,.05),(.08,.05,.12),bk,e); box((0,0,.01),(.44,.22,.02),bk,e,.005); return e
def tablelamp(par): e=empty('tl'); e.parent=par; cyl((0,0,0),(0,0,.02),.075,flat('tlb',(.62,.45,.20),.3,.7),e,28); cyl((0,0,.02),(0,0,.30),.016,bpy.data.materials['tlb'],e,16); bpy.ops.mesh.primitive_cone_add(radius1=.17,radius2=.11,depth=.22,end_fill_type='NOTHING',location=(0,0,.38),vertices=36); o=bpy.context.object; o.parent=e; o.data.materials.append(flat('tlsh',(.86,.76,.58),.8,em=.7,emc=(1,.78,.50))); return e
def shards(par,F,te,c,half,v=(0,-2.4,.4),n=90,seed=2,zf=.01,size=(.03,.13)):   # a pane gone to pieces; c centre, half (x,z)
    R=random.Random(seed); m=bpy.data.materials.get('shd') or flat('shd',(.62,.82,.84),.05,coat=1,em=.10,emc=(.7,.95,1)); O=[]
    for i in range(n):
        s_=R.uniform(*size); a=[R.uniform(0,6.28) for _ in range(1)][0]; P=[(s_*R.uniform(.5,1)*cos(a+k*2.1),0,s_*R.uniform(.5,1)*sin(a+k*2.1)) for k in range(3)]; o=mesh('sh',P,[(0,1,2)],m,par,False,.004); p=(c[0]+R.uniform(-1,1)*half[0],c[1],c[2]+R.uniform(-1,1)*half[1]); fall(o,te+R.uniform(0,.05),p,(v[0]+R.gauss(0,.7),v[1]*R.uniform(.35,1.3),v[2]+R.gauss(0,.7)),F,zf,tuple(R.gauss(0,8) for _ in range(3)),(0,0,0),.2); O.append(o)
        for f in range(-1,F+2): o.hide_render=f/FPS<te; o.keyframe_insert('hide_render',frame=f)
    return O
class Rm: pass
def room(F,k=lambda t:1,dw=-1.25,wn=1.60,wall=((.36,.45,.38),(.40,.49,.42)),hall=True,light=1.0,pics=True,front=-3.2,x0=-2.7,x1=2.7,ceil=True):   # dw doorway centre, wn window centre (None: none)
    H=Rm(); H.e=R_=empty('room'); hero.parent=R_; wm=rough('wallq',*wall,1.2,.85,.05); wt=flat('trimw',(.74,.72,.67),.45); H.wm=wm; H.wt=wt; yc=(YB+front)/2; D_=YB-front; box(((x0+x1)/2,yc,-.06),(x1-x0,D_,.12),planks('floorq',(.25,.145,.070),(.36,.22,.115)),R_)
    if ceil: box(((x0+x1)/2,yc,HC+.05),(x1-x0,D_,.10),rough('ceilq',(.66,.65,.62),(.70,.69,.66),2,.9,.05),R_)
    [box((x+sx*.05,yc,HC/2),(.10,D_,HC),wm,R_) for x,sx in((x0,-1),(x1,1))]
    X=[(x0,x1,0,HC)]; op=[]
    if dw is not None: op.append((dw-.45,dw+.45,0,2.05))
    if wn is not None: op.append((wn-.50,wn+.50,.95,2.05))
    xs=x0
    for a,b,z0,z1 in sorted(op):
        box(((xs+a)/2,YB+.06,HC/2),(a-xs,.12,HC),wm,R_); box(((a+b)/2,YB+.06,(HC+z1)/2),(b-a,.12,HC-z1),wm,R_); z0 and box(((a+b)/2,YB+.06,z0/2),(b-a,.12,z0),wm,R_); xs=b
    box(((xs+x1)/2,YB+.06,HC/2),(x1-xs,.12,HC),wm,R_); [box(((a+b)/2,YB-.008,.06),(b-a,.02,.12),wt,R_) for a,b in((x0,(dw if dw is not None else 9)-.5),((dw if dw is not None else -9)+.5,x1)) if b-a>.1 and b<9]
    if dw is not None:
        H.fr=[box((dw+sx*.485,YB-.012,1.05),(.085,.03,2.10),wt,R_,.004) for sx in(-1,1)]+[box((dw,YB-.014,2.10),(1.07,.034,.09),wt,R_,.004)]; [box((dw+sx*.445,YB+.06,1.02),(.012,.13,2.05),wt,R_) for sx in(-1,1)]
        if hall: hm=rough('hallq',(.62,.52,.38),(.66,.56,.42),1.5,.9,.05); box((dw,YB+1.5,HC/2),(2.4,.1,HC),hm,R_); [box((dw+sx*1.0,YB+.8,HC/2),(.1,1.4,HC),hm,R_) for sx in(-1,1)]; box((dw,YB+.8,-.06),(2.4,1.5,.12),bpy.data.materials['floorq'],R_); lamp((dw,YB+.8,2.4),26*light,.6,(0,0,0),(1,.86,.66),R_); picture(R_,dw+.05,1.75,.46,.6,1,F,y=YB+1.43)
    if wn is not None:
        H.pane=box((wn,YB+.05,1.5),(1.0,.008,1.1),glass('gq',(.92,.97,.97),.06),R_); [box((wn+a,YB-.004,1.5+b),(c,.05,d),wt,R_,.004) for a,b,c,d in((0,.57,1.14,.07),(0,-.57,1.20,.08),(-.535,0,.07,1.14),(.535,0,.07,1.14),(0,0,.035,1.1))]; box((wn,YB+7,2.6),(16,.1,9),glow('skyq',(.55,.74,1),1.25)); g_=rough('bushq',(.05,.12,.03),(.12,.22,.06),5,.95,1); RR=random.Random(4); [ball((wn+RR.uniform(-3,3),YB+4.5+RR.uniform(0,1),RR.uniform(.3,1.5)),RR.uniform(.6,1.1),g_,None,(1,.6,1),20) for _ in range(9)]; lamp((wn,YB+.35,1.6),95*light,1.1,(-78,0,0),(.86,.94,1),R_)
    world_col((.55,.60,.66),.42*light); lamp((-1.3,-3.0,2.0),150*light,1.5,(64,0,-24),(1,.95,.88)); lamp((1.9,-2.6,1.4),75*light,1.2,(74,0,40),(.80,.90,1)); box((-.1,-.55,.006),(2.3,1.7,.012),rough('rugq',(.30,.07,.05),(.42,.13,.08),7,.95,.6),R_,.004); s.view_settings.exposure=.30
    if pics: picture(R_,-.55,1.95,.30,.40,2,F)
    shake(R_,F,k); return H
def grit(F,evs,col=(.72,.70,.65),seed=5,size=(.004,.017)): bits(evs,F,[flat('grit',col,.9)],seed,size,stretch=.05)
def puff(F,te,p,n=8,size=1.0,col=(.62,.58,.52),al=.35):
    for i in range(n):
        o=cloud(i,1,col,1.7,al*.62); an=6.283*i/n+.4
        for f in range(-1,F+2): v=max(0,f/FPS-te); d=1-exp(-v*2.8); o.location=(p[0]+d*cos(an)*.9*size,p[1]+d*.6*sin(an)*size,p[2]+.1+.6*size*(1-exp(-v*1.5))*(.4+.6*abs(sin(i*2.2)))); q=size*(.25+(1-exp(-v*3)))*max(0,1-v*.30) if v>0 else 0; o.scale=(q+1e-4,q+1e-4,1); key(o,f,'location','scale')
def waist(z0=.45,o=None):   # dress() takes high-waisted trousers for a top; sort again by how low each piece reaches
    me=(o or bpy.data.objects['clothes']).data; I=islands(me); n=len(me.vertices); z=np.zeros(n*3); me.vertices.foreach_get('co',z); z=z[2::3]; up=np.zeros(n,'f')
    for i in set(I): q=I==i; up[q]=1 if z[q].min()>z0 else 0
    [a.data.foreach_set('value',up) for a in me.attributes if a.name.split('.')[0]=='up']
# ---------- poses
def stagger(t,x=0,y=0,rz=0,k=1,look=(0,0,0),dz=.10,la=None,ra=None): q=quiver(t); return stand(t,dz+.03*q*k,la or (.56+.06*q,-.22,1.04+.10*sin(t*7)),ra or (-.56+.06*q,-.20,1.06-.10*sin(t*7+1)),look=look,tor=(9+5*q*k,7*sin(t*8)*k,6*sin(t*6)*k),w=.27,curl=.18,x=x+.03*q*k,y=y,rz=rz,pel=(0,5*sin(t*8+.6)*k,0))
def duck(t,x,y,rz=0,j=1,look=(26,0,0),z=.0):   # crouched, both arms over the back of the head
    kw=dict(look=look,tor=(38,0,0),j=j); P,_=crouch(t,x,y,z,rz,**kw); h=P.get('head').to_translation(); q=P.get('head').to_quaternion(); up=q@V((0,1,0)); bk=q@V((0,0,-1)); w_=.008*j; c=h+up*.10+V((0,.075,.03)); dz=.47
    return body((14,0,0),(38+2*sin(t*9)*j,0,2*sin(t*7)*j),look,(c.x+.055+w_*sin(t*17),c.y,c.z),(c.x-.055+w_*sin(t*15),c.y+.02,c.z-.02),(.17,-.10,ANK+dz),(-.17,.02,ANK+dz),curl=.25,el=[(.60,-.30,h.z+.05),(-.60,-.30,h.z+.05)],toes=[(.12,-1,-.38),(-.12,-1,-.38)]),M.Translation((x,y,z-dz))@M.Rotation(rad(rz),4,'Z')
# ---------- outside
def front(F,x1=3.2,H_=6.2):   # a brick house front with a door and windows; the parapet is what comes down
    e=empty('front'); br=tiles('brq',(.33,.095,.055),(.44,.15,.085),.24,.085,(.42,.38,.33),.9,.5,.012,'xz'); wt=flat('trimw',(.74,.72,.67),.45); dk=flat('dkgl',(.03,.045,.06),.06,coat=1)
    op=[(-.50,.50,0,2.15),(-2.5,-1.4,.9,2.2),(1.4,2.5,.9,2.2),(-.55,.55,3.3,4.7),(-2.5,-1.4,3.3,4.7),(1.4,2.5,3.3,4.7)]; XS=sorted({-x1,x1,*[a for o in op for a in o[:2]]}); ZS=sorted({0,H_,*[z for o in op for z in o[2:]]})
    for a,b in zip(XS,XS[1:]):
        for z0,z1 in zip(ZS,ZS[1:]):
            if not any(o[0]<=a+1e-6 and b-1e-6<=o[1] and o[2]<=z0+1e-6 and z1-1e-6<=o[3] for o in op): o_=box(((a+b)/2,.12,(z0+z1)/2),(b-a,.24,z1-z0),br,e); me=o_.data; c=o_.location.copy(); [setattr(v,'co',v.co+c) for v in me.vertices]; o_.location=(0,0,0)
    O=[]
    for a,b,z0,z1 in op[1:]: O.append(box(((a+b)/2,.10,(z0+z1)/2),(b-a,.02,z1-z0),dk,e)); [box((a_,.03,z_),(c_,.10,d_),wt,e,.005) for a_,z_,c_,d_ in(((a+b)/2,z0,b-a+.16,.10),((a+b)/2,z1,b-a+.10,.09),(a,(z0+z1)/2,.07,z1-z0),(b,(z0+z1)/2,.07,z1-z0),((a+b)/2,(z0+z1)/2,.04,z1-z0),((a+b)/2,(z0+z1)/2,b-a,.04))]
    [box((sx*.53,.0,1.08),(.10,.12,2.2),wt,e,.005) for sx in(-1,1)]; box((0,.0,2.2),(1.2,.14,.12),wt,e,.005); box((0,1.9,1.1),(1.6,.1,2.4),rough('hallq',(.42,.34,.24),(.48,.39,.28),1.5,.9,.05),e); box((0,1,-.02),(1.4,2.2,.06),planks(),e); [box((sx*.72,1,1.2),(.08,1.7,2.5),bpy.data.materials['hallq'],e) for sx in(-1,1)]; lamp((0,1,2.2),14,.5,(0,0,0),(1,.85,.65),e); box((0,-.55,.06),(1.7,1.1,.14),flat('step',(.40,.39,.37),.9),e,.01); box((0,-.02,H_+.06),(2*x1+.2,.5,.14),wt,e,.01)
    g=rough('lawnq',(.045,.085,.020),(.10,.155,.045),4,.95,.9); X,Y=np.meshgrid(np.linspace(-30,30,60),np.linspace(-30,1,40)); grid('lw',X,Y,g); box((0,-5.5,.012),(1.5,9,.03),rough('pth',(.36,.34,.31),(.44,.42,.38),3,.9,.4)); g2=rough('bushq',(.03,.075,.02),(.07,.14,.04),6,.95,1); [ball((x,-.5,.35),.52,g2,None,(1.2,.8,.9),24) for x in(-2.7,-1.7,1.7,2.7)]; return e,O,br
def bricks(F,par,te,n=46,c=(0,-.7),sp=(.75,.5),z0=6.0,seed=3,mat=None,d=.9,zf=.05):
    R=random.Random(seed); m=mat or rough('brk1',(.34,.095,.055),(.46,.16,.09),6,.95,.5)
    for i in range(n): k=1 if R.random()<.75 else R.uniform(1.6,2.6); o=box((0,0,0),(.215*k**.5,.10*k**.5,.065*k),m,par,.006); t0=te+R.random()**1.4*d; fall(o,t0,(c[0]+R.gauss(0,sp[0]),c[1]+R.gauss(0,sp[1])*.6,z0+R.uniform(-.3,.5)),(R.gauss(0,.5),-R.uniform(.1,1.0),0),F,zf+R.uniform(0,.10),tuple(R.gauss(0,5) for _ in range(3)),tuple(R.uniform(0,3) for _ in range(3)),.22); [(setattr(o,'hide_render',f/FPS<t0-.02),o.keyframe_insert('hide_render',frame=f)) for f in range(-1,F+2)]
def adobe(F,te=None,gone_=False):   # thick mud brick walls round a timber door frame; te: when they start to go
    e=empty('adb'); m=rough('mud1',(.30,.19,.105),(.44,.30,.18),2.0,.97,1.0); tb=rough('timb',(.10,.060,.035),(.17,.105,.060),4,.85,.5); R=random.Random(6); cw,ch,d=.50,.28,.42
    [box((sx*.56,0,1.08),(.16,.30,2.16),tb,e,.012) for sx in(-1,1)]; box((0,0,2.24),(1.62,.32,.17),tb,e,.012); box((0,0,.03),(1.3,.34,.08),tb,e)
    for row in range(11):
        for col in range(-6,6):
            x=(col+.5+(row%2)*.5)*cw; z=(row+.5)*ch
            if abs(x)<.64+cw*.4 and z<2.34: 
                if abs(x)<.64+.10: continue
            o=box((0,0,0),(cw-.006,d,ch-.006),m,e,.022)
            if te is None: o.location=(x,0,z); continue
            t0=te+max(0,(3.1-z))*.20+abs(x)*.05+R.uniform(0,.22); fall(o,t0,(x,0,z),(R.gauss(0,.5)+.25*x,-R.uniform(.2,1.5)*(1 if R.random()<.7 else -1),R.uniform(0,.3)),F,ch*.45+max(0,R.gauss(.06,.16)),(R.gauss(0,3),R.gauss(0,2),R.gauss(0,2)),(0,0,0),.10)
    for i in range(7): x=-2.7+i*.9; o=cyl((0,-.75,0),(0,1.8,0),.075,tb,e,14); (setattr(o,'location',(x,.5,2.95)) if te is None else (setattr(o,'rotation_mode','XYZ'),fall(o,te+.28+R.uniform(0,.2),(x,.5,2.95),(R.gauss(0,.3),-.4,0),F,.35+R.uniform(0,.2),(R.gauss(0,.25),R.gauss(0,.5),R.gauss(0,.5)),(pi/2,0,0),.1)))
    return e
def dryland():
    l=day(25,(52,0,46),4.2); l.color=(1,.86,.66); fill(.8,(66,0,-20),(.85,.90,1)); m=haze(rough('dry',(.34,.22,.11),(.47,.33,.18),.9,.97,.7),160,(.72,.66,.56),.9) or bpy.data.materials['dry']; m=bpy.data.materials['dry']; X,Y=np.meshgrid(np.linspace(-120,120,140),np.linspace(-20,220,140)); o=grid('dryl',X,Y,m); z=np.array([[(max(0,(y_-28)/40)*(5.5+6*noise.noise((x_*.022,y_*.02,2)))+.05*noise.noise((x_*.8,y_*.8,1))) for x_ in X[0]] for y_ in Y[:,0]]); o.data.vertices.foreach_set('co',np.stack([X,Y,z],-1).ravel()); o.data.update()
