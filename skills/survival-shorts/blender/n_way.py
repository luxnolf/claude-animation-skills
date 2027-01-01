"""New widescreen scenes for which-way: the compass that won't settle, a tyre and a soda can, how far a train sticks out, clear and white ice."""
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); SHOT=sys.argv[1]; BLEND='june.blend'; rd=lambda n:open(os.path.join(HERE,n)).read()
SEC=dict(compass=4.2,compass2=3.2,compass3=3.2,can=4.0,overhang=2.8,inches=4.0,white=3.0); exec(rd('air.py'))
for n_ in ('carstage.py','stormstage.py','trainstage.py') if SHOT in('can','overhang') else ('icestage.py',) if SHOT in('inches','white') else ('carstage.py',): exec(rd(n_))
F=int(os.environ.get('LF',0)) or int(SEC[SHOT]*FPS)+3; T=F/FPS; FONT=os.environ['WORK'].rstrip('/')+'/font/m.ttf'; gone=lambda f:(put(stand(0)[0],f,(0,0,-60)),expr(f))
def label(body,p,size,mat,rot=(90,0,0),ext=.004,par=None):
    bpy.ops.object.text_add(); o=bpy.context.object; o.data.body=body; o.data.align_x='CENTER'; o.data.align_y='CENTER'; o.data.size=size; o.data.extrude=ext; o.data.font=bpy.data.fonts.load(FONT,check_existing=True); o.data.materials.append(mat); o.location=p; o.rotation_euler=[rad(a) for a in rot]; o.parent=par; return o
if SHOT.startswith('compass'):   # brass compass on an old table
    BG.inputs[0].default_value=(.30,.38,.55,1); BG.inputs[1].default_value=.07; wd=rough('table',(.045,.020,.010),(.13,.060,.026),3.0,.45,.3); box((0,0,-.03),(6,4,.06),wd); br=flat('brass',(.66,.42,.13),.24,1); dk=flat('face',(.030,.045,.060),.5); wh=flat('ink',(.82,.80,.72),.6); gd_=flat('gold',(.80,.50,.10),.45); rd_=glow('tip',(.90,.03,.015),.5)
    R_=.50; bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=.045,location=(0,0,.075),major_segments=120,minor_segments=24); bpy.context.object.data.materials.append(br); bpy.ops.object.shade_smooth(); cyl((0,0,0),(0,0,.055),R_+.01,br,None,96); cyl((0,0,.055),(0,0,.062),R_-.03,dk,None,96)
    for i in range(72): a=rad(5*i); L_=.055 if i%6==0 else .028; o=box(((R_-.05-L_/2)*sin(a),(R_-.05-L_/2)*cos(a),.0635),(.005 if i%6 else .010,L_,.002),wh); o.rotation_euler=(0,0,-a)
    W4=('TOWARD','SIDEWAYS','UP','BACK') if SHOT=='compass3' else 'NESW'
    for i,w in enumerate(W4): a=rad(90*i); r=.335 if SHOT=='compass3' else .315; label(w,(r*sin(a),r*cos(a),.064),.070 if SHOT=='compass3' else .125,gd_ if SHOT=='compass3' else wh,(0,0,(0,-90,0,90)[i] if SHOT=='compass3' else 0),.0015)
    N=empty('needle'); N.location=(0,0,.088); mesh_=lambda nm,v,q,m:(lambda me:(me.from_pydata(v,[],q),me.materials.append(m),(lambda o:(s.collection.objects.link(o),setattr(o,'parent',N)))(bpy.data.objects.new(nm,me))))(bpy.data.meshes.new(nm))
    for sg,m in((1,rd_),(-1,wh)): mesh_('nd',[(-.032,0,0),(.032,0,0),(0,sg*.25,0),(0,0,.014)],[(0,2,3),(1,3,2),(0,1,2)],m)
    cyl((0,0,.06),(0,0,.112),.022,br,None,32); lamp((-1.3,.9,1.5),26,.5,(-38,-38,0),(1,.84,.62)); lamp((1.5,-1.3,1.1),9,.7,(45,42,0),(.62,.78,1)); lamp((0,1.9,1.0),12,.9,(-68,0,0),(1,.92,.82))
    spin=dict(compass=lambda t:80*t+70*sin(t*3.1)+40*sin(t*5.3),compass2=lambda t:-130*t+85*sin(t*2.6)+30*sin(t*7.1),compass3=lambda t:90*sum(ss((t-.20-.72*i)/.34) for i in range(4))+5*sin(t*19)*exp(-((t*1.39)%1)*3))[SHOT]
    def frame(t,f):
        k=t/T; gone(f); N.rotation_euler=(rad(1.2*sin(t*9)),0,-rad(spin(t))); key(N,f,'rotation_euler')
        if SHOT=='compass': camera(f,(.10-.3*k,-1.45+.25*k,.95-.1*k),(0,-.02,.05),34,-5+10*k,.5,4)
        elif SHOT=='compass2': camera(f,(-.75+.45*k,-.75-.1*k,.42+.12*k),(.02,.03,.07),33,7-9*k,.6,3.2)
        else: camera(f,(.06-.12*k,-.62,1.55-.22*k),(0,0,.05),42,-3+6*k,.4,7)
elif SHOT=='can':   # a tyre rolls over it
    dusk((62,0,-50)); road=rough('asph',(.045,.043,.045),(.11,.10,.10),22,.95,.9); box((0,0,-.05),(60,90,.1),road); box((-.95,0,.002),(.14,90,.004),flat('ln',(.70,.66,.55),.8)); vista(); C=car((.55,.58,.58),False); red=flat('can',(.62,.02,.02),.28,.35,coat=.5); al=flat('alu',(.72,.72,.74),.25,.95)
    X0=.78; K=empty('can'); K.location=(X0,0,0); cyl((0,0,.006),(0,0,.114),.033,red,K,48); cyl((0,0,.114),(0,0,.122),.029,al,K,48); cyl((0,0,0),(0,0,.006),.028,al,K,48); cyl((0,0,.045),(0,0,.072),.0333,flat('wb',(.85,.84,.80),.4),K,48)
    lamp((X0+1.3,-1.5,1.5),55,.8,(48,0,40),(1,.86,.68))
    TH=.62*T; V0=3.4; wy=-1.28
    throw_=bits([(TH,(X0,0,.05),70,1.5,(0,-.5,.8),.05)],F,[flat('soda',(.20,.07,.025),.15)],4,(.002,.008)); 
    def frame(t,f):
        k=t/T; gone(f); pose(C,f,(0,-(V0*(t-TH))-wy,0),0,0,0); q=ss((t-TH+.035)/.07); K.scale=(1+.55*q,1+.9*q,1-.90*q); K.rotation_euler=(0,0,rad(20*q)); key(K,f,'scale','rotation_euler'); camera(f,(X0+.62-.08*k,-.50+.06*k,.17+.04*k),(X0-.02,.02,.075),27,-5+6*k,1+5*exp(-max(0,t-TH)*7)*(t>=TH),3.5)
elif SHOT=='overhang':   # the body of the train is wider than the rails
    dusk((60,0,-36)); desert(); vista(); Tr=train(6,.25,glare=.5); RD=RC=glow('redf',(.95,.02,.01),1.5); w0,w1=.82,1.56
    bar=box(((w0+w1)/2,-.75,.42),(w1-w0,.05,.05),RD); ed=[box((x,-.75,.42),(.035,.05,.34),RD) for x in(w0,w1)]; lb=label('UP TO 3 FT',((w0+w1)/2+.75,-.80,.86),.34,RD,(90,0,0),.01)
    def frame(t,f):
        k=t/T; gone(f); rail(Tr,f,5.5*(1-ss(t/(.45*T)))+.15,1); q=ss((t-.42*T)/.3); bar.scale=(max(q,.001),1,1); key(bar,f,'scale'); [(setattr(o,'scale',(1,1,max(q,.001))),key(o,f,'scale')) for o in ed]; lb.scale=(max(q,.001),)*3; key(lb,f,'scale'); camera(f,(2.5-.25*k,-6.2+.3*k,1.05),(1.05,0,1.15),30,-3+4*k,1.0,9)
else:   # a block sawn out of the ice, a boot on top, a ruler beside it
    day(60,(56,0,-36),3.8); BG.inputs[1].default_value=.8; IN=.0254; n=4 if SHOT=='inches' else 8; th=n*IN; snow=rough('snowt',(.66,.72,.80),(.84,.87,.93),3,.9,.4); box((0,3.4,-.02),(40,6,.04),snow); box((0,0,-.64),(40,8,.04),flat('wt',(.006,.030,.045),.1))
    m,t_,nd,p=nodes('slab'); g=nd.new('ShaderNodeNewGeometry').outputs['Position']; c=[(.30,(.045,.17,.21)),(.55,(.10,.29,.34)),(.75,(.30,.52,.57))] if SHOT=='inches' else [(.3,(.50,.58,.63)),(.55,(.68,.74,.78)),(.75,(.84,.87,.90))]; t_.links.new(ramp(t_,nse(t_,7 if SHOT=='inches' else 26,8,g,.62),c),p.inputs['Base Color']); p.inputs['Roughness'].default_value=.10 if SHOT=='inches' else .6; p.inputs['Coat Weight'].default_value=.8 if SHOT=='inches' else 0
    box((0,.9,-th/2),(8,2.2,th),m,None,.008); box((0,1.0,.004),(8,1.9,.008),snow if SHOT=='white' else m); R=random.Random(4); bb=flat('bub',(.85,.93,.95),.2)
    for i in range(70 if SHOT=='inches' else 260):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=R.uniform(.0015,.005),location=(R.uniform(-.7,.7),-.2005,-R.uniform(.01,th-.01))); bpy.context.object.data.materials.append(bb)
    rl=box((.30,-.235,-.11),(.075,.008,.34),flat('ruler',(.80,.58,.10),.5),None,.003); ik=flat('ik',(.02,.02,.02),.6)
    for i in range(0,11): z=-i*IN; box((.285,-.2405,z),(.040 if i%2==0 else .026,.002,.0022),ik); i and i%2==0 and label(str(i),(.322,-.2405,z),.020,ik,(90,0,0),.0005)
    rd_=glow('mk',(.95,.02,.01),1.2); mk=[box((-.02,-.212,z),(.56,.004,.0045),rd_) for z in(-.002,-th)]; big=label('%d IN'%n,(-.17,-.216,-th/2),.070 if n==4 else .10,rd_ if n==8 else glow('wt2',(1,1,1),.9),(90,0,0),.002); lamp((-.9,-1.4,.9),16,.6,(58,0,-32),(1,.95,.88)); HAT=winterwear()
    def frame(t,f):
        k=t/T; P,m_=stand(t,0,x=-.10,y=.10,rz=0) if 0 else stand(t,0); m2=M.Translation((-.12,.14,-.006))@m_; put(P,f,m2); HAT and stick(HAT,P,m2,'head',f); expr(f); q=ss((t-.5)/.3); [(setattr(o,'scale',(max(q,.001),1,1)),key(o,f,'scale')) for o in mk]; big.scale=(max(ss((t-.75)/.25),.001),)*3; key(big,f,'scale'); camera(f,(.18-.14*k,-1.35+.12*k,.14+.02*k),(.04,0,.01 if n==4 else -.03),34,-3+4*k,.6,5)
for f in range(-1,F+2): frame(f/FPS,f)
render(F,locals().get('per') or (lambda t,f:None))
