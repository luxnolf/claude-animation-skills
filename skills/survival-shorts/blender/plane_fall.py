"""plane fall, 22 shots, A..V.  python plane_fall.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
FRAMES=dict(A=46,B=41,C=54,D=89,E=64,F=62,G=94,H=97,I=44,J=75,K=71,L=82,M=84,N=65,O=65,P=99,Q=92,R=119,S=56,T=36,U=71,V=50)
SHOT=sys.argv[1]; BLEND='airman.blend' if SHOT in 'RSTU' else 'hero2.blend'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'air.py')).read()); F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS
RED=(.62,.045,.018)
if SHOT in 'ABCDEFGHIJKNOPV': dress(RED)
def at(z,x=0,y=0,f0=None,v=0):   # ground z below, drifting closer
    for f in(-1,F+1): world.location=(x,y,z+v*f/FPS); key(world,f)
    for c in curves(world): [setattr(k,'interpolation','LINEAR') for k in c.keyframe_points]
if SHOT=='A':      # out of the door, the plane already leaving
    day(150,(48,0,150)); ground(20700); at(-2600,600,2200,v=30); flutter(F); streaks(F,34,38,(3.5,3.5,5),al=.35); pl=smallplane(); rush([(0,900,-900,2600,-420),(1,700,900,3200,-300),(2,500,-100,1900,-700)],F,12)
    def frame(t,f):
        k=t/T; pl.location=(-3.6-1.5*t,9+9.0*t,3.6+4.2*t+1.2*t*t); pl.rotation_euler=(rad(-4),rad(9-3*t),rad(168)); key(pl,f,'location','rotation_euler')
        r=-38+62*t; a=t*7.5; put(arch(t,(-28,0,14*sin(t*5)),.9,1.6,la=(.05,-.45*sin(a),.25*cos(a)),ra=(-.05,.45*sin(a+.6),.25*cos(a+.6)),tor=(-10,6*sin(t*6),10*sin(t*4)),legs=.8),f,flip((0,0,-.10*t),205+16*t,r,14*sin(t*3+.4))); scared(f,1,.95); eyes(f,.1,0); camera(f,(.9-.1*k,-3.5+.2*k,-.25),(-.25,0,.28+.15*k),29,-6+5*k,2.2,5.6)
elif SHOT=='B':    # face, screaming, the drop behind him
    day(0); ground(16099); at(-2300,700,-900,v=40); flutter(F,.02,v=12); streaks(F,22,46,(1.8,1.2,3),r=.002,off=(0,1.6,0))
    def frame(t,f): k=t/T; put(arch(t,(-74,4*sin(t*6),6*sin(t*4)),1,1.5,tor=(-20,0,0)),f,flip((0,0,0),0,-2,4*sin(t*4))); scared(f,1,.75+.25*sin(t*17),blink(t,.62)); eyes(f,.12*sin(t*6),-.25*ss((t-.3)/.3)); camera(f,(.40-.1*k,-1.86+.22*k,.42),(0,-.70,.10),40,10-8*k,2.4,3.2)
elif SHOT=='C':    # from above: how far it is
    day(0); ground(18400); at(-2400,300,300,v=70); flutter(F); streaks(F,40,46,(2.4,2.4,5),r=.003); rush([(0,520,-420,380,-1100),(1,460,380,-260,-1000),(3,360,60,560,-800)],F,95)
    def frame(t,f): k=t/T; put(arch(t,(-20,0,0),1,1.3),f,flip((0,0,-.8*ss(t/T)),200+14*k,2,5*sin(t*3))); scared(f,1,.6); eyes(f,0,0); camera(f,(.5,-.9+.2*k,3.3+.4*k),(0,.1,-.5-.8*k),30,-12+18*k,2,5.6)
elif SHOT=='D':    # straight down: lake on one side, forest on the other
    day(0); ground(25299); at(-3300,60,0,v=170); flutter(F); streaks(F,26,46,(2.4,2.4,5),r=.0028,al=.4)
    def frame(t,f):
        k=ss(t/T); lk=keys(t,[(0,0),(.5,0),(1.0,34),(1.55,30),(2.1,-34),(2.7,-30),(3,-10)]); put(arch(t,(-2,lk*.2,lk),1,1.1),f,flip((0,.05,0),180,0,-lk*.25)); scared(f,.8,.4); eyes(f,0,0); camera(f,(0,-.25,4.7-.7*k),(0,.0,0),26,0,1.4,6)
elif SHOT=='E':    # clouds tear past
    day(60); ground(16099); at(-1900,900,1500,v=110); flutter(F,.034); streaks(F,70,62,(3,3,5),r=.0032); rush([(0,26,-13,20,-22),(1,34,15,28,-48),(2,22,-9,12,-62),(3,40,-20,36,-84),(0,30,14,18,-100),(1,24,-4,26,-128),(2,14,5.5,7,-38),(3,12,-6,6,-104)],F,58)
    def frame(t,f): k=t/T; put(arch(t,(-52,0,5*sin(t*5)),1,1.6),f,flip((0,0,.12*sin(t*3)),-62+10*k,-8+5*sin(t*4),7*sin(t*3.1))); scared(f,.9,.55); eyes(f,0,0); camera(f,(-.35+.2*k,-3.5+.3*k,.35-.3*k),(0,0,.04),33,7-10*k,2.4,5)
elif SHOT=='F':    # cheeks and jacket shaking
    day(20); ground(13799); at(-1500,500,-500,v=110); flutter(F,.03,v=15); streaks(F,34,62,(1.8,1.2,3),r=.002,off=(0,2.2,0)); rush([(1,30,-14,26,-40),(2,26,12,22,-70),(0,30,2,30,-120)],F,58)
    def frame(t,f):
        k=t/T; put(arch(t,(-74,0,-8+5*sin(t*4)),1,1.8,tor=(-20,0,0)),f,flip((0,0,0),28,0,5*sin(t*4))); b=blink(t,.5,1.45); fl=.5+.5*sin(t*52); face(0,{**fear(.75,.45+.12*fl),'mouth-retraction':.35+.4*fl,'mouth-corner-puller':.35*(1-fl),'eye-left-closure':max(b,.18),'eye-right-closure':max(b,.18),'eye-left-opened-up':.2,'eye-right-opened-up':.2},f); eyes(f,.05,-.2); camera(f,(.62-.12*k,-1.60+.16*k,.30),(.30,-.60,.12),46,-9+7*k,2.6,3.2)
elif SHOT=='G':    # it goes calm: he floats
    day(0); ground(17250); at(-1700,-300,900,v=26); flutter(F,.02); streaks(F,30,30,(3,3,5),r=.0026,al=.35); rush([(0,300,-320,520,-190),(1,360,340,640,-260),(2,260,40,820,-120),(3,300,-560,200,-240)],F,14)
    def frame(t,f): k=ss(t/T); q=ss(t/.9); a=rad(-70+75*k); put(arch(t,(-52,0,10*sin(t*1.6)),1,1.2-.75*q),f,flip((0,0,.05*sin(t*2)),0,-3,4*sin(t*1.7))); scared(f,.9-.45*q,.6-.4*q,blink(t,1.1,2.4)); eyes(f,.12*sin(t*2.2),0); camera(f,(3.0*sin(a),-3.0*cos(a),.55-.35*k),(0,-.05,.02),34,4-6*k,1,5)
elif SHOT=='H':    # two forces, the same size
    day(90); ground(16099); at(-1500,1100,2600,v=20); flutter(F,.02); up=glow('up',(.02,.42,.85),.9); red=glow('red',(.85,.015,.01),.55); dn=[arrow(red,.62) for _ in range(3)]; ua=[arrow(up,.62) for _ in range(3)]; rush([(0,40,-24,46,-16),(2,46,22,60,-6),(1,30,4,52,-30)],F,2.2)
    def frame(t,f):
        k=ss(t/T); put(arch(t,(-48,0,4*sin(t*2)),1,.7),f,flip((0,0,.03*sin(t*3)),-88,0,3*sin(t*2))); scared(f,.45,.15,blink(t,1.3,2.6)); eyes(f,0,0)
        for i,x in enumerate((-.52,0,.52)):
            a=ss((t-.12-.1*i)/.3)*(1+.2*exp(-8*max(0,t-.4-.1*i))*sin(max(0,t-.4)*22)); b=ss((t-1.25-.1*i)/.3)*(1+.2*exp(-8*max(0,t-1.55-.1*i))*sin(max(0,t-1.5)*22)); w=.04*sin(t*5+i)
            aim_arrow(ua[i],f,(x,-.05,-1.02+w+.0*b),(0,0,1),1.15*a); aim_arrow(dn[i],f,(x,-.05,1.12-w),(0,0,-1),1.15*b)
        camera(f,(.5-.7*k,-4.3+.4*k,.18),(0,0,.0),33,-2+3*k,.8,6)
elif SHOT=='I':    # spread flat
    day(0); ground(17250); at(-1400,200,200,v=60); flutter(F); streaks(F,34,46,(2.6,2.6,5),r=.003); rush([(1,300,-300,240,-520),(3,260,240,-60,-600)],F,70)
    def frame(t,f): u=keys(t,[(0,0),(.25,-.05),(.62,1.12),(.9,.97),(1.5,1.02)]); k=t/T; put(arch(t,(-26,0,0),u,1.2,legs=clamp(u,0,1.1)),f,flip((0,0,0),188,3,4*sin(t*4))); scared(f,.5,.2); eyes(f,0,0); camera(f,(.9-.3*k,-1.9,2.7+.2*k),(0,0,-.1),32,10-6*k,1.6,5)
elif SHOT=='J':    # head first, like a dart
    day(30); ground(13799); at(-1250,300,1500,v=190); flutter(F,.03,v=16); streaks(F,95,86,(2.6,2.6,5),r=.0032,L=.3); rush([(0,28,-13,20,-30),(1,30,14,24,-72),(2,26,-10,16,-112),(3,34,16,30,-160),(0,22,-3,22,-206)],F,84)
    def frame(t,f):
        u=ss((t-.15)/.6); k=t/T; j=lambda a:.02*nz(t,8,a)
        la=np.array((.74,.3,1.62))*(1-u)+np.array((.24+j(1),.12,.86))*u; ra=la*np.array((-1,1,1)); lg=lambda s_:tuple(np.array((s_*.38,.5,.33))*(1-u)+np.array((s_*.09+j(5+s_),.03,.10))*u); p=body((0,0,0),(-14*(1-u),0,3*sin(t*5)),(-32+20*u,0,0),la,ra,lg(1),lg(-1),curl=.2,el=[(1.4,.9,1.0),(-1.4,.9,1.0)],kn=[(.3,-2.5,.4),(-.3,-2.5,.4)],toes=[(.05,.35,-.95),(-.05,.35,-.95)])
        put(p,f,flip((0,0,-.35*u+.2*k),-60+14*k,76*u,0+8*sin(t*2.4))); scared(f,.8,.3); eyes(f,0,0); camera(f,(-.6+.4*k,-3.5+.2*k,-.9+.35*k),(0,0,.0),32,-10+16*k,2.8,5)
elif SHOT=='K':    # his eyes on the lake as it grows
    day(200,(42,0,200)); ground(11959,wave=.9); hide(HERO); streaks(F,30,90,(2.2,2.2,5),r=.003,off=(0,0,-6),al=.4)
    def frame(t,f): k=t/T; h=1700*max(0,1-k)**1.1+60; world.location=(190+210*k,-120+60*k,-h); key(world,f); camera(f,(0,0,0),(.05+.05*sin(t*2),.40-.18*k,-1),24,-14+26*k,2.4,8)
elif SHOT=='N':    # no time left
    day(0); ground(5979); at(-420,-1300,900,v=120); flutter(F,.03,v=15); streaks(F,34,70,(1.8,1.2,3),r=.0022,off=(0,1.6,0))
    def frame(t,f): k=ss(t/T); put(arch(t,(-66+18*ss((t-.9)/.25)-16*ss((t-1.55)/.25),0,8*sin(t*3)),1,1.7,tor=(-20,0,0)),f,flip((0,0,0),-10,-6,5*sin(t*4))); b=blink(t,.45); scared(f,1,.25+.65*ss((t-1.0)/.3),b); eyes(f,.05*sin(t*5),-.2); camera(f,(-.42+.2*k,-1.90+.5*k,.36-.1*k),(-.10,-.72,.10),40,-7+9*k,2.6,3)
# plane fall, second half: the lake test, the forest, 1944
def water(col=(.012,.075,.095),R_=9,n=240,wave=.5):   # a lake you can hit: fine grid in the middle, plain water beyond
    global WAT,WX,WY,WR; m,t,q,p=nodes('water'); p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=.07; p.inputs['IOR'].default_value=1.33; g=q.new('ShaderNodeNewGeometry').outputs['Position']; at=q.new('ShaderNodeAttribute'); at.attribute_name='foam'; k=q.new('ShaderNodeMath'); k.operation='MULTIPLY_ADD'; t.links.new(nse(t,5,9,g,.72),k.inputs[0]); k.inputs[1].default_value=1.6; sb=q.new('ShaderNodeMath'); sb.operation='SUBTRACT'; sb.inputs[1].default_value=1.0; t.links.new(at.outputs['Fac'],sb.inputs[0]); t.links.new(sb.outputs[0],k.inputs[2])
    t.links.new(ramp(t,k.outputs[0],[(.25,col),(.45,(.16,.34,.38)),(.7,(.80,.88,.90))]),p.inputs['Base Color']); t.links.new(ramp(t,k.outputs[0],[(.25,(.07,)*3),(.6,(.6,)*3)]),p.inputs['Roughness']); b=q.new('ShaderNodeBump'); b.inputs['Strength'].default_value=wave; b.inputs['Distance'].default_value=.10; t.links.new(nse(t,1.6,7,g,.6),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); haze(m,9000)
    xs=np.linspace(-1,1,n); xs=np.sign(xs)*np.abs(xs)**1.7*R_; WX,WY=np.meshgrid(xs,xs); WR=np.hypot(WX,WY); WAT=grid('wat',WX,WY,m); WAT.data.attributes.new('foam','FLOAT','POINT'); a,b_=R_,60000; me=bpy.data.meshes.new('wf'); me.from_pydata([(-b_,-b_,0),(b_,-b_,0),(b_,b_,0),(-b_,b_,0),(-a,-a,0),(a,-a,0),(a,a,0),(-a,a,0)],[],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); o=bpy.data.objects.new('wf',me); s.collection.objects.link(o); me.materials.append(m); return m
WN=None
def hit(t,te,k=1,sl=1):   # the hole, the ring wall, the waves running out
    global WN
    if WN is None: WN=np.array([[noise.fractal((x*2.1,y*2.1,.7),1,2,5) for x in WX[0]] for y in WX[0]])
    u=(t-te)*sl; r=WR; h=.02*np.sin(WX*2.1+t*1.7*sl)*np.cos(WY*1.7-t*1.3*sl); fo=np.zeros_like(r)
    if u>0:
        c=.18+1.05*(1-exp(-u*2.6)); dep=.95*k*sin(min(pi,u*3.0))*exp(-u*.6); h=h-dep*np.exp(-(r/(c*.72))**4); wl=.85*k*exp(-((u-.32)/.30)**2)*(1 if u<.32 else 1); an=np.arctan2(WY,WX); jag=np.clip(.72+.10*np.sin(an*13+2*np.sin(an*4))+.42*WN+.05*np.sin(an*41+r*9),.2,1.2)
        h=h+wl*np.exp(-((r-c)/(.10+.05*u))**2)*jag; fr=c+1.9*u; h=h+.13*k*np.cos((r-fr)*7)*np.exp(-((r-fr)/.5)**2)*exp(-u*.8); fo=1.15*np.exp(-((r-c)/(.32+.5*u))**2)*exp(-u*.35)+.95*np.exp(-(r/(c*1.1))**4)*ss(u/.4)*exp(-u*.3)
    co=np.stack([WX,WY,h],-1); WAT.data.vertices.foreach_set('co',co.ravel()); WAT.data.attributes['foam'].data.foreach_set('value',fo.ravel().astype('f')); WAT.data.update()
def mist(te,F,sl=1,n=7,size=1.5,col=(1,1,1),al=.55):
    pf_=[cloud(i,1,col,1.7,al) for i in range(n)]
    for i,o in enumerate(pf_):
        an=6.283*i/n; o.data=o.data.copy()
        for f in range(-1,F+2):
            v=max(0,(f/FPS-te)*sl); o.location=((.45+1.0*v)*cos(an),(.45+1.0*v)*sin(an),.25+1.5*(1-exp(-v*3.5))*(.6+.4*sin(i*2.4))-.9*v*v); k=size*(.35+.9*(1-exp(-v*4)))*max(0,1-v*.8) if v>0 else 0; o.scale=(k*(1 if i%2 else -1)+1e-4,k+1e-4,1); key(o,f,'location','scale')
def shore(y=420,H=13,n=230,snow=0,x=520,depth=160,seed=4,dens=.55,zz=0,rise=6):   # a tree line across the water, hills behind
    pinemats(); P=[pine(H,i+3,snow,dens,'far%d'%i) for i in range(3)]; R=random.Random(seed); plant(P,[(R.uniform(-x,x),y+depth*R.random()**1.4,zz+R.uniform(0,rise)) for _ in range(n)],seed,(.9,1.7))
def hills(y0=900,y1=2600,hgt=170,col=(.035,.075,.04),D=5200,hz=HAZE,e=.95):
    hx=np.linspace(-2600,2600,170); hy=np.linspace(y0,y1,46); HX,HY=np.meshgrid(hx,hy); o=grid('hills',HX,HY,haze(flat('hill',col,1),D,hz,e)); z=np.array([[max(2,(hgt*noise.fractal((x*.0014,y*.0014,8.2),1,2.1,7)+hgt*.55)*sin(pi*clamp((y-y0+40)/(y1-y0)))) for x in hx] for y in hy]); co=np.zeros(HX.size*3); o.data.vertices.foreach_get('co',co); co[2::3]=z.ravel(); o.data.vertices.foreach_set('co',co); return o
def dummy():   # a test dummy: plastic skin, round marks, no hair
    dress((.85,.52,.02),(.03,.03,.035)); m=bpy.data.materials['skin']; t=m.node_tree; p=PB(m); [t.links.remove(l) for l in list(p.inputs['Base Color'].links)]; p.inputs['Base Color'].default_value=(.80,.50,.24,1); p.inputs['Subsurface Weight'].default_value=0; p.inputs['Roughness'].default_value=.3
    for n in('hair','brows','lashes'): bpy.data.objects[n].hide_render=True
def rope(p0,p1,r=.02,mat=None):
    d=V(p1)-V(p0); bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,location=(V(p0)+V(p1))/2,vertices=12); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.data.materials.append(mat or flat('rope',(.05,.05,.055),.4,.8)); return o
def hang(t,sw=1): j=lambda a:.03*nz(t,2,a); return body((0,0,0),(4,2*sin(t*2)*sw,0),(24,0,3*sin(t*1.7)),(.34+j(1),-.02,.86),(-.34+j(2),-.02,.86),(.13+j(3),.02,.10),(-.13+j(4),.02,.10),curl=.3,toes=[(.05,-.6,-.7),(-.05,-.6,-.7)])
DUSK=(.055,.10,.20)
def leather():   # flying jacket, blue-grey trousers
    dress((.10,.042,.018),(.045,.055,.075))
def firelight(p,e,F,r=.6,col=(1,.42,.12),par=None):
    l=bpy.data.lights.new('f','POINT'); l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('f',l); o.location=p; s.collection.objects.link(o); o.parent=par
    for f in range(-1,F+2): l.energy=e*(1+.35*nz(f/FPS,9,3)+.2*nz(f/FPS,21,5)); l.keyframe_insert('energy',frame=f)
    return o
def fly(z,L=6.0): return z%L-L/2
if SHOT=='L':      # the test: a dummy dropped on flat water
    day(0,(52,0,-50)); water(wave=.35); shore(); hills(); dummy(); TE=2.02; streaks(F,20,0,(2.5,2.5,5),al=0)
    def frame(t,f):
        z=max(-2.2,.9+13.5*(TE-t)); k=t/T; tl=ss((t-TE)/.2); put(arch(t,(0,0,6*sin(t*3)),.8,1.0,tor=(4,0,0),legs=.55),f,M.Translation((0,0,z))@M.Rotation(rad(24+10*sin(t*2)),4,'Z')@M.Rotation(rad(16+10*t),4,'X')@M.Translation((0,0,-.98))); eyes(f,0,0); zt=max(1.0,z*.93+.1); camera(f,(2.4-.5*k,-8.4+1.0*k,1.5+.12*max(0,z)),(0,0,zt),33,0,.9+2*exp(-max(0,t-TE)*4)*(t>TE),6)
    per=lambda t,f:hit(t,TE,1.0)
    W_=flat('spray',(.80,.90,.94),.15,em=.12); bits([(TE,(0,0,.1),520,3.4,(0,0,3.6),.34)],F,[W_],size=(.006,.035),stretch=.4); mist(TE,F,1)
elif SHOT=='M':    # slow motion: the water does not give way
    day(0,(52,0,-50)); water(wave=.35); shore(); hills(); dummy(); SL=.30; TE=.45; W_=flat('spray',(.80,.90,.94),.12,em=.12)
    bits([(TE*SL,(0,-.1,.05),700,3.2,(0,0,3.2),.42),(TE*SL+.05,(0,0,.1),260,2.4,(0,0,4.4),.55)],int(F*SL)+3,[W_],size=(.004,.026),stretch=.35); mist(TE,F,SL,9,1.7)
    for o in bpy.data.objects:
        if o.name.startswith('bit') and o.animation_data:
            for c in curves(o):
                for k in c.keyframe_points: k.co.x/=SL; k.interpolation='LINEAR'
    def frame(t,f):
        u=t*SL; h=u-TE*SL; z=1.05-7.5*min(0,h)*1-0 if h<0 else 1.05-.62*(1-exp(-h*9)); k=t/T; q=ss(h/.10); P=body((14*q,0,0),(30*q,4*q,0),(26+16*q,0,8*q),(.34+.42*q,-.02-.1*q,.86+.62*q),(-.34-.46*q,-.02,.86+.52*q),(.13+.14*q,.02-.42*q,.10+.52*q),(-.13-.16*q,.02-.30*q,.10+.44*q),curl=.3,toes=[(.05,-.6,-.7),(-.05,-.6,-.7)]); put(P,f,(0,0,z-.98)); eyes(f,0,0); camera(f,(1.5-.5*k,-4.3+.3*k,.75+.2*k),(0,0,.62),33,-3+4*k,1+1.6*exp(-max(0,t-TE)*3)*(t>TE),5)
    per=lambda t,f:hit(t,TE,1.05,SL)
elif SHOT=='O':    # one small man over all that forest
    day(20,(56,0,-50)); ground(9000); at(-150,-1500,300,v=26); pinemats((.13,.27,.075)); fill(1.6,(10,0,0)); P=[pine(15,i+3,0,.45,'t%d'%i) for i in range(4)]; R=random.Random(2); W_=os.environ.get('WIDE')=='1'; plant(P,[(1500+R.uniform(-105,105)*(3.2 if W_ else 1),-300+R.uniform(-520 if W_ else -75,520 if W_ else 330),0) for _ in range(42000 if W_ else 5200)],3,(.7,1.35),world); flutter(F); streaks(F,24,50,(2.4,2.4,5),r=.003,al=.4)
    def frame(t,f): k=t/T; put(arch(t,(-20,0,0),1,1.3),f,flip((0,0,0),180+8*k,0,4*sin(t*4))); scared(f,1,.5); eyes(f,0,0); camera(f,(.35,-2.6+.2*k,4.6-.9*k),(0,.12,-.3),27,5-10*k,1.8,7)
elif SHOT=='P':    # branch, branch, branch
    day(20,(50,0,-30),5); ground(9000); at(-9,-2200,300); fill(2.2); pinemats((.085,.19,.05)); P=[pine(17,i+3,0,1,'t%d'%i) for i in range(3)]; TR=plant(P,[(1.75,1.1,-9),(-2.3,1.7,-9),(3.9,4.6,-9),(-4.6,5.0,-9),(.6,6.4,-9),(-1.9,9,-9),(5.5,9.5,-9),(-7.5,9,-9),(2.6,12,-9),(8.5,14,-9),(-4.4,14,-9),(-11,15,-9),(0,17,-9),(12,19,-9),(5,20,-9)],5,(1.0,1.25)); g_=flat('nd',(.05,.13,.035),.6); bw=flat('tw',(.16,.10,.06),.9)
    Z=lambda t:keys(t,[(-.1,9.6),(0,8.9),(.40,5.9),(.62,5.05),(1.15,2.7),(1.42,2.1),(2.0,-.6),(2.3,-1.1),(3.3,-4.6),(3.5,-5.2)]); HT=(.42,1.18,2.04,2.75)
    bits([(h,(.05,.1,Z(h)-.1),70,2.2,(0,0,.6),.35) for h in HT],F,[g_,g_,bw],size=(.03,.11),shape='cone',drag=2.6); flutter(F,.03)
    BO=[]
    for i,h in enumerate(HT):
        o=rope((-.75,.15+.1*i,Z(h)-.18),(.80,.05,Z(h)-.10),.022,bw); BO.append(o); base=o.location.copy(); q0=o.rotation_quaternion.copy()
        for f in range(-1,F+2): u=max(0,f/FPS-h); o.location=base+V((.5*u*(-1)**i,-.5*u,.6*u-4.9*u*u)); o.rotation_quaternion=Q(V((.3,1,.2)).normalized(),u*6*(-1)**i)@q0; key(o,f,'location','rotation_quaternion')
    def frame(t,f):
        z=Z(t); jl=sum(exp(-((t-h)/.10)**2)*(1 if t<h else 1) for h in HT); kick=sum(ss((t-h)/.35)*a for h,a in zip(HT,(38,-64,72,-40))); k=t/T
        put(arch(t,(-62+50*jl,0,14*sin(t*5)),1-.55*jl,2.2,la=(0,-.35*jl,0),ra=(0,-.30*jl,.1*jl),tor=(-14+44*jl,0,10*jl),legs=1-.6*jl),f,flip((0,0,z),-40+kick*.6,8*sin(t*3)-14*jl,kick*.35)); pain(f,clamp(.25+jl),clamp(.35+.5*jl)); eyes(f,0,0); camera(f,(-1.0+.5*k,-3.9,z+.12-.1*k),(0,0,z+.02),31,6*sin(t*2.2),1.6+4*jl,4.5)
elif SHOT=='Q':    # 1944: a bomber on fire
    night(); firelight((0,0,0),1,F); BP=bomber(); hz=(.094,.169,.319); g=ground(5200,.10,hz); world.location=(-1800,-600,-2600); key(world,0)
    for o in bpy.data.objects:
        for sl in o.material_slots:
            if sl.material and sl.material.name.startswith(('ground','far')): [setattr(n.inputs[1],'default_value',.8) for n in sl.material.node_tree.nodes if n.type=='EMISSION']
    jet((-4.2,-4.6,.45),8.5,.95,F,6.5,1,14,BP); jet((-4.0,-3.2,.55),5,.8,F,8,2,14,BP); jet((-8.6,-4.4,.65),6,.62,F,6.5,3,14,BP); smoke((-4.2,0,.6),F,par=BP); smoke((-8.6,-1,.8),F,12,seed=5,size=(1.2,4.5),par=BP); firelight((-4.2,-.4,2.6),4200,F,.9,par=BP); firelight((-6,4,2),2200,F,1,par=BP); fill(.35,(60,0,-40),(.5,.7,1))
    R=random.Random(4); cl=[(cloud(i,R.uniform(60,130),(.20,.27,.42),.75),R.uniform(-120,140),R.uniform(20,190),R.uniform(-55,-14)) for i in range(12)]
    def frame(t,f):
        k=t/T; BP.location=(0,0,.5*sin(t*1.3)); BP.rotation_euler=(rad(-3+1*sin(t*1.1)),rad(5+4*sin(t*.9)),0); key(BP,f,'location','rotation_euler'); [(setattr(o,'location',(x,y+16*t,z)),key(o,f)) for o,x,y,z in cl]
        a=rad(-30+14*k); D_=34-4*k; camera(f,(D_*sin(a),-D_*cos(a),21-5*k),(-1.2,2.2,.3),33,-34+10*k,5,11)
    hide(HERO)
elif SHOT=='R':    # he jumps, no parachute
    leather(); night(); BP=bomber(); BP.scale=(1,)*3; hz=(.094,.169,.319); ground(5200,.10,hz); world.location=(1500,900,-3300); key(world,0); flutter(F,.03); streaks(F,34,48,(2.8,2.8,5),r=.003,al=.22)
    for o in bpy.data.objects:
        for sl in o.material_slots:
            if sl.material and sl.material.name.startswith(('ground','far')): [setattr(n.inputs[1],'default_value',.8) for n in sl.material.node_tree.nodes if n.type=='EMISSION']
    jet((4.2,-4.6,.45),8.5,.95,F,6.5,1,14,BP); jet((4.0,-3.2,.55),5,.8,F,8,2,14,BP); jet((8.6,-4.4,.65),6,.62,F,6.5,3,14,BP); smoke((4.2,0,.6),F,par=BP); smoke((8.6,-1,.8),F,12,seed=5,size=(1.2,4.5),par=BP); firelight((4.2,-.4,2.6),4200,F,.9,par=BP); firelight((1.8,1.6,2.6),420,F,.5); firelight((-1.8,-3,.6),70,F,.8,(.55,.72,1)); R=random.Random(6); cl=[(cloud(i,R.uniform(50,110),(.20,.27,.42),.75),R.uniform(-90,90),R.uniform(40,170),R.uniform(-60,20)) for i in range(9)]
    def frame(t,f):
        k=t/T; BP.location=(-2+1.0*t,17+4.2*t,7.2+3.0*t); BP.rotation_euler=(rad(-7),rad(8+3*sin(t)),rad(205)); key(BP,f,'location','rotation_euler'); [(setattr(o,'location',(x,y,z+11*t)),key(o,f)) for o,x,y,z in cl]
        a=t*5; put(arch(t,(-66,0,12*sin(t*3)),.95,1.5,la=(.0,-.35*sin(a),.18*cos(a)),ra=(0,.35*sin(a+.7),.18*cos(a+.7)),tor=(-18,5*sin(t*4),8*sin(t*3))),f,flip((0,0,-.12*t),22-14*t,-14+10*t,12*sin(t*2.2))); scared(f,.9,.6); eyes(f,0,0); camera(f,(1.0-.3*k,-3.9+.4*k,-.55),(-.15,0,.45),29,-5+7*k,2,6)
elif SHOT in 'STU':
    leather(); night((.010,.022,.06),(.09,.15,.26),(46,0,40),1.9); pinemats((.020,.048,.030),.7); SN=PM[2]; P=[pine(17,i+3,1,1 if SHOT!='U' else .8,'t%d'%i) for i in range(3)]; fill(.55,(75,0,0),(.6,.78,1))
    def snowfield(R_=3.2,n=200):
        global SX,SY,SG,SNN; xs=np.linspace(-1,1,n); xs=np.sign(xs)*np.abs(xs)**1.4*R_; SX,SY=np.meshgrid(xs,xs); m,t,q,p=nodes('snowf'); p.inputs['Base Color'].default_value=(.78,.84,.93,1); p.inputs['Roughness'].default_value=.7; b=q.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.02; g=q.new('ShaderNodeNewGeometry').outputs['Position']; t.links.new(nse(t,14,8,g,.7),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); SG=grid('sn',SX,SY,m); SNN=np.array([[noise.fractal((x*1.1,y*1.1,2.7),1,2,6) for x in xs] for y in xs]); X2,Y2=np.meshgrid(np.linspace(-70,70,150),np.linspace(-70,70,150)); o=grid('sn2',X2,Y2,m); z=np.array([[.35*noise.fractal((x*.12,y*.12,5),1,2,5) for x in X2[0]] for y in X2[0]])*np.clip((np.maximum(abs(X2),abs(Y2))-R_)/8,0,1)-.03*(np.maximum(abs(X2),abs(Y2))<R_-.6)-.6*(np.maximum(abs(X2),abs(Y2))<R_-1.2); co=np.zeros(X2.size*3); o.data.vertices.foreach_get('co',co); co[2::3]=z.ravel(); o.data.vertices.foreach_set('co',co)
    def crater(d,rx=.62,ry=1.05,rim=.13):
        r=np.hypot(SX/rx,SY/ry); e=np.clip((3.2-np.maximum(abs(SX),abs(SY)))/.8,0,1); h=(.05*SNN*e)-d*np.exp(-(r*.98)**6)*(1+.25*SNN)+rim*(d/.4)*np.exp(-((r-1.18)/.22)**2)*(1+1.2*SNN); co=np.stack([SX,SY,h],-1); SG.data.vertices.foreach_set('co',co.ravel()); SG.data.update()
    if SHOT=='S':
        TR=plant(P,[(1.7,1.0,-10),(-2.2,1.5,-10),(3.7,4.2,-10),(-4.4,4.8,-10),(.5,6.2,-10),(-1.9,9,-10),(5.5,9.5,-10),(-7.5,9,-10),(2.6,12,-10),(8.5,14,-10),(-4.4,14,-10),(0,17,-10)],8,(1.0,1.25)); bw=flat('tw',(.10,.065,.045),.9); HT=(.18,.72,1.25); Z=lambda t:keys(t,[(-.1,7.0),(0,6.2),(.2,4.7),(.45,3.8),(.75,1.9),(1.0,1.2),(1.27,-.6),(1.6,-1.6),(1.9,-3.2)]); bits([(h,(.05,.1,Z(h)),90,2.0,(0,0,.5),.4) for h in HT],F,[SN,SN,SN,bw],size=(.012,.06),drag=2.0,g=6); flutter(F); FL=firelight((-2.0,-3,3),330,F,.6,(.80,.88,1))
        for i,h in enumerate(HT):
            o=rope((-.8,.15,Z(h)-.18),(.8,.05,Z(h)-.08),.022,bw); base=o.location.copy(); q0=o.rotation_quaternion.copy()
            for f in range(-1,F+2): u=max(0,f/FPS-h); o.location=base+V((.5*u*(-1)**i,-.5*u,.6*u-4.9*u*u)); o.rotation_quaternion=Q(V((.3,1,.2)).normalized(),u*6*(-1)**i)@q0; key(o,f,'location','rotation_quaternion')
        def frame(t,f):
            z=Z(t); jl=sum(exp(-((t-h)/.10)**2) for h in HT); kick=sum(ss((t-h)/.3)*a for h,a in zip(HT,(50,-70,40))); FL.location=(-1.8,-2.8,z+1.2); key(FL,f); put(arch(t,(-58+46*jl,0,10*sin(t*6)),1-.5*jl,2,la=(0,-.35*jl,0),ra=(0,-.3*jl,.1*jl),tor=(-12+42*jl,0,8*jl),legs=1-.6*jl),f,flip((0,0,z),14+kick*.45,-12*jl,kick*.4)); pain(f,clamp(.3+jl),clamp(.3+.5*jl)); eyes(f,0,0); k=t/T; camera(f,(.9-.4*k,-3.5,z+.12),(0,0,z),31,-5*sin(t*3),1.6+4*jl,4.5)
    else:
        snowfield(); R=random.Random(3); plant(P,[(R.uniform(-22,22),R.uniform(5.5,30),-.1) for _ in range(44)]+[(-3.6,4.0,-.1),(4.2,4.6,-.1)],8,(.8,1.25)); hills(120,420,46,(.10,.14,.20),700,(.09,.15,.26),1)
        fk=[(R.uniform(-3,3),R.uniform(-2.5,6),R.uniform(0,4)) for _ in range(120)]; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.007); fo=bpy.context.object; fo.data.materials.append(SN); fo.hide_render=True
        for x,y,z in fk:
            o=bpy.data.objects.new('fk',fo.data); s.collection.objects.link(o)
            for f in(-1,F+1): o.location=(x+.12*f/FPS,y,z-.45*f/FPS); key(o,f)
        if SHOT=='T':
            TE=.24; bits([(TE,(0,0,.05),260,2.6,(0,0,2.8),.42),(TE+.03,(0,0,.05),120,1.5,(0,0,4.0),.3)],F,[SN],size=(.008,.055),drag=.7,g=7,stretch=.1); pf_=[cloud(i,1.7,(.72,.84,1.0),1.5,.8) for i in range(7)]; firelight((-1.5,-2.6,2.4),90,F,.7,(.8,.88,1))
            def frame(t,f):
                u=t-TE; z=.30-9*min(u,0) if u<0 else .30-.42*(1-exp(-u*16)); q=ss((u+.02)/.08); put(arch(t,(-50+38*q,0,-20*q),1-.1*q,1.2*(1-q),tor=(-12+8*q,0,0),legs=1-.75*q),f,flip((0,0,z),62,-4,5*(1-q))); pain(f,.8,.4); eyes(f,0,0)
                for i,o in enumerate(pf_): v=max(0,u); o.location=((-1.0+.33*i)*(1+1.0*v),.25*(i%3)-.2,.05+(.35+.5*(i%2))*(1-exp(-v*4))-.2*v); k=(.0 if u<0 else (.5+1.5*(1-exp(-v*5)))*max(0,1-v*.75)); o.scale=(k+1e-4,)*3; key(o,f,'location','scale')
                camera(f,(1.2,-3.6,1.5),(0,0,.30),31,3,1+4*exp(-max(0,u)*4)*(u>0),5)
            per=lambda t,f:crater(.42*ss((t-TE)/.09))
        else:
            per=lambda t,f:crater(.34,.72,1.0,.12); flutter(F,.006,('clothes',),1); firelight((-1.6,-2.4,1.9),60,F,.7,(.95,.78,.6))
            def frame(t,f):
                sk=-.90; w=lambda x,y,z:(x,y,z-sk); k=ss(t/T); lift=ss((t-.35)/.5); pn=exp(-((t-1.05)/.22)**2); jo=ss((t-1.45)/.4)
                P_=body((-14,0,0),(20-8*jo,0,0),keys(t,[(0,(6,0,-10)),(.4,(10,0,-8)),(.9,(26,0,6)),(1.35,(20,0,6)),(1.75,(-6,0,14)),(2.4,(-3,0,10))]),w(.20,-.52,.20+.20*lift),w(-.42,.16,.04),w(.17,-.90,.02+.26*lift+.03*sin(t*7)*pn),w(-.17,-.94,-.02),curl=.35,kn=[(.35,-1.0,3),(-.3,-1.2,2.4)],toes=[(.35,-.45,.85),(-.15,-.5,.85)],el=[(1.2,.3,.6),(-1.2,.9,.6)]); put(P_,f,(0,.25,sk-.10))
                a={'mouth-corner-puller':.95*jo,'mouth-elevation':.2*jo,'mouth-open':.25*pn+.35*jo,'eye-left-closure':max(blink(t,.3,1.4),.6*pn),'eye-right-closure':max(blink(t,.3,1.4),.6*pn),'eyebrows-left-down':.8*pn,'eyebrows-right-down':.8*pn,'eyebrows-left-inner-up':.6*jo,'eyebrows-right-inner-up':.6*jo,'eyebrows-left-up':.5*jo,'eyebrows-right-up':.5*jo,'mouth-retraction':.6*pn}; face(0,a,f); eyes(f,0,.12*(1-jo)); camera(f,(.95-.25*k,-2.55+.25*k,1.05-.1*k),(.0,-.12,.42),40,2-3*k,.8,4)
elif SHOT=='V':    # back to him, still falling, over the lake
    day(0,(50,0,150)); ground(16000); at(-2100,800,-1750,v=60); flutter(F,.025); streaks(F,24,50,(2.2,1.6,4),r=.0022,off=(0,-1.4,0))
    def frame(t,f): k=t/T; put(arch(t,(-84,0,8-8*ss((t-.3)/.4)),1,1.3,tor=(-20,0,0)),f,flip((0,0,0),180+4*k,8,5*sin(t*3))); scared(f,.7,.3+.15*sin(t*6),blink(t,.4,1.3)); eyes(f,0,.0); camera(f,(.45-.25*k,2.45-.35*k,.95-.1*k),(.0,.55,.05),36,-6+9*k,1.8,5)
s.cycles.transparent_max_bounces=40
for f in range(-1,F+2): frame(f/FPS,f)
render(F,per)
