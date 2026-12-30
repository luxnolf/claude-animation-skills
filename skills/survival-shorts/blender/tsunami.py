"""The sea is gone and coming back: drive or run, 35 shots.  python tsunami.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
ST=dict(A=0,B=1.12,C=2.3,D=3.74,E=5.2,F=6.62,G=8.0,H=9.74,I=11.82,J=14.3,K=15.66,L=17.9,M=19.74,N=21.1,O=22.46,P=23.58,Q=25.26,R=26.46,S=28.62,T=30.22,U=31.74,V=33.1,W=35.18,X=37.66,Y=39.98,Z=42.22,a=43.9,b=45.26,c=47.66,d=49.66,e=50.7,f=52.06,g=53.9,h=55.1,i=56.06,end=57.8)
_k=list(ST); FRAMES={k:round(ST[_k[i+1]]*30)-round(ST[k]*30) for i,k in enumerate(_k[:-1])}
SHOT=sys.argv[1]; BLEND='mia.blend' if SHOT in 'WXYZa' else 'betty.blend' if SHOT=='O' else 'kai.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
for _f in('air.py','carstage.py','stormstage.py','seastage.py'): exec(open(os.path.join(HERE,_f)).read())
F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; after=lambda:None
if BLEND=='kai.blend': dress((.66,.13,.035),(.30,.24,.15))
elif BLEND=='mia.blend': dress((.62,.50,.05),(.05,.16,.34))
else: dress((.24,.10,.30),(.08,.08,.10))
bpy.data.objects['shoes'].data.materials[0]=flat('shoe',(.10,.09,.085),.6); hero.parent=None
RC=lambda:glow('redf',(.95,.02,.01),1.7)
GC=lambda:glow('grn',(.03,.70,.14),1.7)
gone=lambda f:(put(stand(0)[0],f,(0,0,-90)),expr(f))
def farrow(mat,l=1.0):
    bpy.ops.mesh.primitive_cylinder_add(radius=.075*l,depth=l*.62,location=(0,0,l*.31),vertices=28); a=bpy.context.object; bpy.ops.mesh.primitive_cone_add(radius1=.20*l,depth=l*.40,location=(0,0,l*.80),vertices=36); b=bpy.context.object; a.select_set(True); b.select_set(True); bpy.context.view_layer.objects.active=b; bpy.ops.object.join(); b.data.materials.clear(); b.data.materials.append(mat); bpy.ops.object.shade_smooth_by_angle(); s.cursor.location=(0,0,0); bpy.ops.object.origin_set(type='ORIGIN_CURSOR'); b.rotation_mode='QUATERNION'; b.visible_shadow=False; return b
def garrow(mat,L=5,w=1.0): o=mesh('ga',[(-.18*w,0,0),(.18*w,0,0),(.18*w,L*.62,0),(.5*w,L*.62,0),(0,L,0),(-.5*w,L*.62,0),(-.18*w,L*.62,0)],[(0,1,2,6),(5,3,4)],mat); o.visible_shadow=False; return o
def lay(o,f,p,hd,q): o.location=p; o.rotation_euler=(0,0,rad(-hd)); o.scale=(max(q,1e-3),)*3; key(o,f,'location','rotation_euler','scale')
def crowd(n=5): return [folk(*a) for a in(('betty.blend',(.10,.32,.36),(.42,.38,.32)),('friend.blend',(.66,.62,.54),(.07,.11,.20)),('hero2.blend',(.08,.20,.42),(.22,.18,.13)),('gus.blend',(.14,.34,.16),(.10,.10,.11)),('june.blend',(.62,.30,.36),(.12,.16,.26)))[:n]]
def each(G,f,fn):
    for i,g in enumerate(G): who(g); fn(i,g)
    who(hero)
def props(): umbrella(-6.5,-6.0); umbrella(7.5,-7.5); umbrella(-15,-7); umbrella(17,-6.2); [lounger(x,y,rz,c) for x,y,rz,c in((-5.2,-5.4,170,(.70,.10,.06)),(-7.9,-5.2,186,(.06,.30,.42)),(8.7,-6.8,176,(.66,.48,.06)),(16,-5.4,184,(.70,.10,.06)))]
def seabed(): rocks([(-7,21,1.1),(-5.6,23,.6),(11,30,1.6),(13.5,28.6,.8),(-19,34,1.9),(24,41,2.2),(5,47,1.2),(-11,55,1.6),(3.2,13,.32),(-3.4,11,.25),(4.6,16,.45)]); boat(-9.5,31,24,15); boat(9.5,20,-18,-15,(.50,.12,.05)); boat(25,52,40,14,(.52,.42,.12))
if SHOT in 'Ai':     # it is right behind him
    tropic((50,0,-30)); beach(road=False,hills=False); boat(-7.5,14,30,15); rocks([(5.5,9,.9),(6.6,10,.5),(-3.5,7,.3)]); w_=tsunami(F,(lambda t:16.5-5.6*t) if SHOT=='A' else (lambda t:21-5.0*t),13,120,1,1.0,34,drops=160); flutter(F,.02); per=lambda t,f:w_.mv(t,f)
    if SHOT=='A':
        def frame(t,f): k=t/T; y=1.2-2.6*t; go(dash(t,.25,y,4,1.9,20),f); scared(f,1,.8); eyes(f,0,0); camera(f,(.62-.2*k,y-2.55,1.0),(.05,y+5,3.4),21,-5+7*k,3.2,5)
    else:
        def frame(t,f): k=t/T; q=ss((t-.10)/.2)-2*ss((t-.70)/.25); go(bstd(t,.05,la=(.40,-.22,1.0),ra=(-.40,-.22,1.0),look=(-2,0,-46*q),tor=(6,0,-14*q),x=.15,y=-1.0,rz=0),f); scared(f,1,.5,blink(t,.6)); eyes(f,-.12*q,0); camera(f,(.45-.2*k,-3.35+.1*k,1.42),(.05,4,3.6),22,-4*(1-k)-5*k,2,5)
elif SHOT=='B':      # empty seabed, and a white line
    tropic(); beach(road=False,hills=False); seabed(); w_=tsunami(F,lambda t:150-16*t,13,230,2,1.0,30,mk=1.2); per=lambda t,f:w_.mv(t,f)
    def frame(t,f): k=t/T; gone(f); camera(f,(-1.2+.7*k,4.5+2.2*k,1.7),(.6,60,3.6),23,-4+6*k,1.4,11)
elif SHOT=='C':      # he looks back at it
    tropic((52,0,-26)); beach(road=False,hills=False); props(); boat(-8,20,20,15); w_=tsunami(F,lambda t:64-13*t,11,150,3,1.0,24); per=lambda t,f:w_.mv(t,f)
    def frame(t,f): k=t/T; q=ss((t-.45)/.28); go(bstd(t,.03,la=(.30,-.12,.98),ra=(-.30,-.12,.98),look=(-2,0,-72*(1-q)+4),tor=(4,0,-26*(1-q)),x=0,y=-3,rz=0),f); scared(f,1,.25+.4*q,blink(t,.5)); eyes(f,-.1*(1-q),0); camera(f,(.42-.12*k,-4.75+.2*k,1.94),(-.04,-3,1.92),29,3-5*k,1.4,3.5)
elif SHOT=='D':      # the car on one side, the hill on the other
    tropic((52,0,150)); beach(); trail(); hotel(-32,-38,24,5); hotel(34,-39,26,4,(.56,.62,.62),name='h2'); C=car((.55,.05,.035)); pose(C,0,(-3.6,-20.6,1.40),0,0,-84); r_,g_=glow('rr',(.95,.03,.02),.9),glow('gg',(.03,.75,.16),.9); a1,a2=farrow(r_,3.0),farrow(g_,3.4)
    def frame(t,f): k=t/T; q=ss((t-.15)/.25)-2*ss((t-.72)/.28); go(bstd(t,.04,la=(.38,-.16,1.0),ra=(-.38,-.16,1.0),look=(0,0,40*q),tor=(4,0,14*q),x=.35,y=-10.2,rz=0),f); scared(f,.9,.4); aim_arrow(a1,f,(-.15,-13.4,2.75),(-1,-.1,-.22),.66*ss((t-.02)/.2)); aim_arrow(a2,f,(1.0,-14,3.0),(-.10,0,1),.95*ss((t-.60)/.25)); camera(f,(.9-.3*k,-5.2-.3*k,2.75),(.3,-22,3.3),21,-4+6*k,1.7,8)
elif SHOT=='E':      # people walk out to look
    tropic(); beach(road=False,hills=False); seabed(); G=crowd(4); w_=tsunami(F,lambda t:235-18*t,13,280,2,1.0,18,mk=1.2); per=lambda t,f:w_.mv(t,f)
    def frame(t,f):
        k=t/T; go(bstd(t,.02,la=(.22,-.40,1.38),ra=(-.20,-.40,1.40),x=1.0,y=9.5,rz=176,look=(0,0,6*sin(t*2))),f); expr(f); P_=((-1.9,12.5,170,.9),(2.7,14.5,190,1.0),(-3.4,17.5,166,.8),(.3,18.6,182,1.0))
        each(G,f,lambda i,g:(go(dash(t+i*.3,P_[i][0],P_[i][1]+.9*t,P_[i][2],.95,4,.45,i),f),expr(f)))
        camera(f,(.4-.3*k,5.2+.8*k,1.75),(.1,30,2.0),23,-3+5*k,1.3,8)
elif SHOT=='F':      # fish on wet sand
    tropic((58,0,-60)); beach(road=False,hills=False); [fish(x,y,F,i,k) for i,(x,y,k) in enumerate(((.10,9.0,1.35),(.62,9.8,1.2),(-.55,10.1,1.3),(1.3,11.4,1.2),(-1.4,11.6,1.2),(.2,12.4,1.2),(-.22,8.65,1.0)))]; seabed(); w_=tsunami(F,lambda t:210-18*t,13,280,2,1.0,14,mk=1.2); per=lambda t,f:w_.mv(t,f)
    def frame(t,f): k=t/T; gone(f); camera(f,(.35-.35*k,7.7+.35*k,.12),(.05,12,-.12),25,-6+9*k,1.4,4)
elif SHOT in 'GH':   # the sea cut open: a trough, then the crest
    tropic((40,0,62),4.2,1.2); LX=9; ny=260; ys=np.linspace(-34,120,ny); bed=lambda y:np.where(y<0,1.5*np.clip(-y/14,0,1)**.8,-.24*y+.00075*y*y); sd,t_,n_,p_=nodes('cutsand'); t_.links.new(ramp(t_,nse(t_,.9,8,objtex(t_),.7),[(.3,(.30,.20,.11)),(.7,(.46,.33,.19))]),p_.inputs['Base Color']); p_.inputs['Roughness'].default_value=1; b0=bed(ys)
    v=[(x,y,z) for x in(-LX,0) for y,z in zip(ys,b0)]+[(0,y,-90) for y in ys]; mesh('bedc',v,[(i,i+1,ny+i+1,ny+i) for i in range(ny-1)]+[(ny+i,ny+i+1,2*ny+i+1,2*ny+i) for i in range(ny-1)],sd,None,True)
    wm=haze(watermat('cutw',(.012,.13,.17),(.030,.28,.32),.10),900,AIRB,.9); fm,t_,n_,p_=nodes('cutf'); sp=n_.new('ShaderNodeSeparateXYZ'); t_.links.new(objtex(t_),sp.inputs[0]); c_=ramp(t_,_math(t_)('MULTIPLY_ADD',sp.outputs[2],.055,.62),[(0,(.004,.035,.075)),(.55,(.012,.13,.20)),(1,(.05,.36,.42))]); t_.links.new(c_,p_.inputs['Base Color']); t_.links.new(c_,p_.inputs['Emission Color']); p_.inputs['Emission Strength'].default_value=.55; p_.inputs['Roughness'].default_value=.12
    nx=40; XX,YY=np.meshgrid(np.linspace(-LX,0,nx),ys); top=grid('cutt',XX,YY,wm); at=top.data.attributes.new('foam','FLOAT','POINT'); av=top.data.attributes.new('q','FLOAT_VECTOR','POINT'); fr_=mesh('cutf',[(0.01,y,0) for y in ys]*2,[(i,i+1,ny+i+1,ny+i) for i in range(ny-1)],fm); ln=tube([(0.05,y,0) for y in ys],.07,flat('cutl',(.85,.93,.95),.4,em=.5),None,ny-1)
    def eta(y,yc): return 17.0*np.exp(-((y-yc)/12.5)**2)*(1-.25*np.tanh((yc-y)/6))-13*np.exp(-((y-yc+31)/19)**2)-.25*np.clip((y-yc-20)/30,0,1)
    V0=(lambda t:62-6*t) if SHOT=='G' else (lambda t:51-9.5*t)
    def per(t,f):
        yc=V0(t); n1=ftex(XX/14,YY/14-t*.15); e_=np.maximum(eta(ys,yc),b0-.12); E_=np.maximum(eta(YY,yc)+.22*n1,bed(YY)-.12); top.data.vertices.foreach_set('co',np.stack([XX,YY,E_],-1).ravel()); at.data.foreach_set('value',(.75*np.exp(-((YY-yc+3.5)/3.2)**2)+.5*np.exp(-np.abs(E_-bed(YY))/.35)*(E_>bed(YY)-.05)-.1).ravel().astype('f')); av.data.foreach_set('vector',np.stack([XX,YY-t*2,XX*0+t*.4],-1).ravel().astype('f')); top.data.update(); fr_.data.vertices.foreach_set('co',np.stack([np.full(2*ny,.01),np.r_[ys,ys],np.r_[e_,b0]],-1).ravel()); fr_.data.update()
        q=ln.data; c0=np.zeros(len(q.vertices)*3); 
    ln.hide_render=True; dm=glow('dash',(1,1,1),.9); [box((.15,y,-.1),(.12,1.9,.34),dm) for y in np.arange(1.5,74,3.4)]; P_=palms(); [palm_at(P_[i%3],x,y,1.0,i*1.3,float(bed(np.array(y)))) for i,(x,y) in enumerate(((-2.5,-12),(-6,-15),(-3.8,-21),(-7.5,-9.5),(-1.5,-25)))]; aw=farrow(glow('blu',(.05,.35,1),1.8) if SHOT=='G' else RC(),7)
    B0=boat(-3,14,80,0,(.50,.12,.05)); B0.location.z=float(bed(np.array(14.)))+.2; B0.rotation_euler=(rad(14),0,rad(80))
    def M_run(t): y=9-2.6*t; P,m=run(t,-1.0,y,float(bed(np.array(y)))+.02,0,1.8,14); return P,m
    def frame(t,f):
        k=t/T; go(M_run(t),f); expr(f); yc=V0(t)
        if SHOT=='G': aim_arrow(aw,f,(.8,yc-29,3.4),(0,0,-1),1.35*ss((t-.35)/.3)); camera(f,(62-4*k,24+2*k,15),(0,36,8.5),24,-3+4*k,.9,11)
        else: aim_arrow(aw,f,(1.2,yc-7,11.5),(0,-1,0),1.7*ss((t-.25)/.3)); camera(f,(56-7*k,yc-20,13+1.0*k),(0,yc-12,9.5),24,4-6*k,1.2,11)
elif SHOT=='I':      # it gains on him
    tropic((46,0,28)); beach(road=False,hills=False); props(); w_=tsunami(F,lambda t:10.8-5.2*t,8.0,110,4,1.0,34,drops=150); flutter(F,.02); r_=RC(); a1=farrow(r_,2.6); per=lambda t,f:w_.mv(t,f)
    def frame(t,f): k=t/T; y=3.6-3.5*t; go(dash(t,0,y,0,1.95,20),f); scared(f,1,.75); eyes(f,0,0); camera(f,(6.6-.5*k,y-1.9,1.15),(0,y+1.35,1.75),20,-4+7*k,2.6,8); aim_arrow(a1,f,(1.9,10.8-5.2*t-.6,3.1),(0,-1,0),.85*ss((t-.5)/.3)*(1-ss((t-2.0)/.3)))
elif SHOT=='J':      # his hand on the door
    tropic((50,0,-30)); beach(hills=False); C=car((.55,.05,.035)); pose(C,0,(0,-20.5,1.40),0,0,-90); w_=tsunami(F,lambda t:120-14*t,12,180,3,1.0,14); per=lambda t,f:w_.mv(t,f)
    def frame(t,f): k=t/T; q=ss(t/.7); y=-16.2-3.15*q; go(dash(t,-.25,y,0,1.8,14) if t<.62 else bstd(t,.06,la=(.32,-.18,1.0),ra=(-.12,-.52,1.02),look=(0,0,58*ss((t-.8)/.25)),tor=(12,0,10*ss((t-.8)/.25)),x=-.25,y=-19.05,rz=0),f); scared(f,.8,.4); camera(f,(1.0-.3*k,-23.1+.2*k,3.25),(-.30,-18.4,2.62),30,-4+6*k,1.8,6)
elif SHOT=='K':      # everyone else had the same idea
    tropic((52,0,150)); beach(); hotel(-34,-38,24,5); hotel(30,-39,28,4,(.56,.62,.62),name='h2'); [carinst(CARS[i%6],-17.5+5.6*i,-21.2 if i%2 else -21.4,90+(3 if i%3 else -4)) for i in range(7)]; G=crowd(5); flutter(F,.02)
    def frame(t,f):
        k=t/T; go(dash(t,.6,-6.2-2.9*t,2,1.8,15),f); scared(f,.8,.5); P_=((-2.2,-7.8,-6),(3.0,-8.6,8),(-4.4,-6.0,-10),(5.0,-6.4,14),(-.9,-10.4,0)); each(G,f,lambda i,g:(go(dash(t+i*.37,P_[i][0]+.3*sin(i)*t,P_[i][1]-(2.5+.2*i)*t,P_[i][2],1.75,15,1,i),f),scared(f,.8,.5)))
        camera(f,(.3+.5*k,-1.6-3.4*k,2.75),(.2,-20,1.9),22,4-6*k,2,8)
elif SHOT=='L':      # the ground shakes
    tropic((52,0,-34)); beach(hills=False); C=[carinst(c_,x,-21.4,90) for c_,x in((CARS[1],-7.5),(CARS[2],4.5))]; rd=bpy.data.objects; crk=flat('crk',(.012,.011,.010),1); R=random.Random(5); pts=[(-.3,-28)]
    while pts[-1][1]<-18.2: pts.append((pts[-1][0]+R.uniform(-.55,.55),pts[-1][1]+R.uniform(.25,.6)))
    ck=mesh('crack',[(x+sg*.01,y,1.372) for x,y in pts for sg in(-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pts)-1)],crk); W0=[R.uniform(.10,.34) for _ in pts]; ds=dustwind(F,(0,-22,1.4),(5,4,.5),(.6,1.4,0),9,2.0,(.55,.50,.42),.30); bits([(R.uniform(.35,1.2),(x,y,1.4),7,1.8,(0,0,1.2),.12) for x,y in pts[::2]],F,[rough('chunk',(.06,.06,.06),(.13,.13,.12),6)],3,(.015,.07),stretch=0)
    def per(t,f):
        g=ss((t-.35)/.7); co=[]; m_=len(pts)
        for i,(x,y) in enumerate(pts): w_=W0[i]*clamp(g*1.8-(i/m_)*.8)*(.6+.8*g); co+=[(x-w_,y,1.372),(x+w_,y,1.372)]
        ck.data.vertices.foreach_set('co',np.array(co,float).ravel()); ck.data.update()
    def frame(t,f):
        k=t/T; q=1-.4*ss((t-1.3)/.4); go(bstd(t,.10,la=(.55,-.10,1.15+.12*sin(t*13)),ra=(-.55,-.10,1.15+.12*sin(t*11+1)),look=(12,0,10*sin(t*3)),tor=(10+6*sin(t*9),0,7*sin(t*7)),x=1.9+.05*sin(t*19),y=-22.6,rz=-14),f); scared(f,1,.6); eyes(f,0,-.3)
        for i,o in enumerate(C): o.location.z=1.36+.03*abs(sin(t*21+i)); o.rotation_euler=(rad(1.2*sin(t*17+i)),rad(1.0*sin(t*23)),rad(90)); key(o,f,'location','rotation_euler')
        camera(f,(.6+.2*k,-29.0+.7*k,2.35),(.45,-21.5,1.65),21,5*sin(t*9)*q,7*q,8)
elif SHOT=='M':      # a road you can't use
    tropic((50,0,-40)); beach(hills=False); crk=flat('crk',(.012,.011,.010),1); asp=rough('slab',(.055,.055,.058),(.13,.125,.12),2,.9,.6); wl=flat('wl2',(.68,.68,.66),.6); sl=box((.0,-23.0,1.52),(4.2,6.6,.34),asp,None,.02); sl.rotation_euler=(0,rad(9),rad(3)); s2=box((-3.4,-22.9,1.33),(2.4,6.8,.3),asp,None,.02); s2.rotation_euler=(0,rad(-14),rad(-4)); box((-1.95,-23,1.366),(.9,7,.01),crk).rotation_euler=(0,0,rad(3)); q=box((.3,-23.0,1.705),(2.2,.12,.01),wl); q.rotation_euler=(0,rad(9),rad(3)); C=car((.05,.13,.30)); rocks([(-2.1,-20.6,.2)]); pl=rough('pole',(.16,.11,.07),(.30,.22,.15),6,.9,.5); cyl((3.6,-29,1.7),(-7,-19.0,3.0),.13,pl,None,18); [tube([(x,y,z),(x+1.5,y+.6,1.6),(x+4,y+1.4,1.45),(x+7,y+1.1,1.42)],.018,flat('wr',(.02,.02,.02),.6),None,30) for x,y,z in((-2.6,-23.4,2.4),(-3.6,-22.4,2.5))]
    def frame(t,f): k=t/T; gone(f); x=7.2-2.2*(1-(1-clamp(t/.55))**2); pose(C,f,(x,-22.9,1.36),2.4*exp(-abs(t-.5)*7),0,-90); camera(f,(-7.0+.4*k,-20.2,3.7),(1.6,-23.0,1.55),22,-5+8*k,2.2,7)
elif SHOT=='N':      # nose to tail
    tropic((40,0,-30)); beach(hills=False); hotel(-34,-39,24,5); [carinst(CARS[(i*5+j)%6],-52+5.35*i+(1.4 if j else 0)+.3*sin(i*3+j),(-21.2,-24.8)[j],90+2.5*sin(i*2.1+j)) for i in range(20) for j in(0,1)]; a=palm_at(palms()[1],3.5,-17.5,1.1,2.0,1.35); a.rotation_euler=(rad(84),0,rad(8)); R=random.Random(3)
    def frame(t,f): k=t/T; gone(f); camera(f,(-15+2.5*k,-33+1.0*k,8.0-.8*k),(5+2*k,-21.0,1.4),23,-6+8*k,1.3,9)
elif SHOT=='O':      # stuck
    tropic((56,0,-60)); beach(hills=False); C=car((.62,.63,.64)); pose(C,0,(0,-22.9,1.36),0,0,90); inrig(C); belt(C); C.ws.hide_render=True; lamp((.25,-.75,1.40),9,.35,(54,0,12),(1,.95,.88),C.e); lamp((-.5,-.3,1.38),4,.35,(35,-30,0),(.8,.9,1),C.e); [setattr(PB(bpy.data.materials[n]).inputs['Base Color'],'default_value',(.01,.012,.015,1)) for n in('scr','dial')]; [setattr(PB(bpy.data.materials[n]).inputs['Emission Strength'],'default_value',.1) for n in('scr','dial')]; [carinst(CARS[i%6],-5.6-5.4*i,-22.9,90) for i in range(3)]; [carinst(CARS[(i+2)%6],-8+5.4*i,-19.9,90) for i in range(4)]; CM=M.Translation((0,-22.9,1.36))@M.Rotation(rad(90),4,'Z'); W_=lambda p:tuple(CM@V(p)); w_=tsunami(F,lambda t:70-14*t,11,150,3,1.0,14); per=lambda t,f:w_.mv(t,f)
    def frame(t,f): k=t/T; h=.06*max(0,sin(t*15)); q=ss((t-.40)/.25); go(sit(t,la=(.52,-.30,.95),ra=(.38,-.36-.05+h*0,.90-h),tor=(10-4*q,0,6*q),look=(0,0,-30+88*q),curl=.4),f); scared(f,.9,.5*(1-q)+.25); eyes(f,.12*q,0); camera(f,W_((-.52+.05*k,-.40,1.20)),W_((.42,.10,1.10)),23,-4+6*k,2,4)
elif SHOT=='P':      # parked in its path
    tropic((52,0,-24)); beach(); hotel(-36,-39,24,5); [carinst(CARS[(i*5+j)%6],-46+5.35*i+(1.4 if j else 0)+.3*sin(i*3+j),(-21.2,-24.8)[j],90+2*sin(i*2.1+j)) for i in range(18) for j in(0,1)]; w_=tsunami(F,lambda t:13-8.5*t,8.5,130,5,1.0,44,mk=1.1); per=lambda t,f:w_.mv(t,f)
    def frame(t,f): k=t/T; gone(f); camera(f,(-9+2*k,-39+1.6*k,8.6-.8*k),(2,-8,2.4),21,-5+8*k,2.2,10)
elif SHOT=='Q':      # leave it
    tropic((52,0,150)); beach(); hotel(-30,-39,24,5); hotel(34,-39,26,4,(.56,.62,.62),name='h2'); [carinst(CARS[(i*5+j)%6],-21.0+5.6*i+(2.7 if j else 0),(-21.0,-25.0)[j],90+2*sin(i*2.1+j)) for i in range(8) for j in(0,1)]; flutter(F,.02); trail()
    def frame(t,f): k=t/T; y=-17.2-3.2*t; go(dash(t,1.55-.10*t,y,2,1.9,16),f); scared(f,.6,.4); camera(f,(2.0-.3*k,y+3.4,2.95),(1.0,y-6,2.35),22,-5+8*k,2.6,7)
elif SHOT=='R':      # up the path
    tropic((48,0,162),4.6,1.5); beach(veg=False,hills=True); trail(); flutter(F,.02); g_=glow('gg',(.03,.75,.16),.9); A_=[farrow(g_,1.7) for _ in range(2)]
    def frame(t,f):
        k=t/T; y=-49-2.35*t; x=PATHX(y); z=float(hill_z(x,y)); go(dash(t,x,y,3,1.75,24,1.0,0,z+.10),f); scared(f,.4,.45)
        for i,o in enumerate(A_): yy=-53.4-3.4*i; aim_arrow(o,f,(PATHX(yy)+1.15,yy,float(hill_z(PATHX(yy),yy))+.75),(0,-.35,1),1.0*ss((t-.35-.15*i)/.2))
        camera(f,(x+.7-.3*k,y+3.9,z+1.25),(x-.1,y-3,z+2.55),22,5-7*k,2.2,7)
elif SHOT=='S':      # a hundred feet up
    tropic((50,0,-60),4.6,1.2); beach(); trail(); hotel(-40,-39,24,5); hotel(30,-38,24,4,(.56,.62,.62),name='h2'); sm=sea(6,-.2); wh=glow('wl_',(1,.95,.85),1.6); a1=farrow(GC(),10); yp=-100; zp=float(hill_z(PATHX(yp),yp)); per=lambda t,f:sm(t)
    def frame(t,f): k=t/T; go(bstd(t,.02,x=PATHX(yp)-1.0,y=yp+1,rz=180,z=zp+.1),f); expr(f); q=ss((t-.1)/.6); aim_arrow(a1,f,(PATHX(yp)+5.2,-68,zp-20),(0,0,1),2.05*q+1e-3); camera(f,(PATHX(yp)-1.2-.6*k,yp-4.6+.3*k,zp+3.7+.5*k),(PATHX(yp)+2.2,-60,zp-6),23,-3+5*k,1,11)
elif SHOT=='T':      # or two miles inland
    tropic((38,0,-50),4.6,1.0); beach(D=5200,hills=False); sm=sea(6,-.2,far=9000,D=6000,W=3000); hotel(-40,-39,24,5); hotel(30,-38,24,4,(.56,.62,.62),name='h2'); R=random.Random(6); g_=glow('gg',(.03,.75,.16),1.0); ar=garrow(g_,3000,420); hs=[haze(flat('hs%d'%i,c_,.8),6000,AIRB,.95) for i,c_ in enumerate(((.60,.55,.47),(.52,.20,.12),(.42,.44,.46),(.66,.60,.50)))]; gm=[haze(rough('fld%d'%i,tuple(a*.6 for a in c_),c_,.02,1,.2),6000,AIRB,.95) for i,c_ in enumerate(((.10,.18,.045),(.20,.20,.06),(.06,.13,.035),(.26,.21,.09)))]
    for i in range(420): x,y=R.uniform(-900,900),-60-R.random()**1.6*1700; w1=R.uniform(9,22); box((x,y,1.3+3),(w1,R.uniform(9,16),R.uniform(5,14)),hs[i%4])
    for i in range(90): x,y=R.uniform(-2400,2400),-R.uniform(300,4600); box((x,y,1.31+.01*i%3*.02),(R.uniform(200,520),R.uniform(200,460),.06),gm[i%4])
    per=lambda t,f:sm(t)
    def frame(t,f): k=t/T; gone(f); q=ss((t-.12)/.9); ar.location=(60,-40,24); ar.rotation_euler=(0,0,rad(180)); ar.scale=(1,q+1e-3,1); key(ar,f,'location','rotation_euler','scale'); camera(f,(420-60*k,520-40*k,560),(20,-1100,0),24,-4+6*k,.7,11)
elif SHOT=='U':      # stairs
    tropic((52,0,-30)); con=rough('stc',(.40,.39,.36),(.58,.56,.52),1.6,.9,.3); wl=rough('stw',(.52,.46,.36),(.66,.60,.48),1,.85,.15); rl=flat('strl',(.05,.22,.26),.45,.4); beach(hills=False,road=False,veg=False); X0=0
    for i in range(16): box((0,-30-.30*i,1.4+.09+.18*i),(1.7,.32,.18),con,None,.01); box((0,-30-.30*i,1.35+.09*i),(1.6,.30,.18*i+.02),con)
    box((-1.5,-33,5),(1.2,12,9),wl); [cyl((.86,-30-1.2*i,1.4+.72*i),(.86,-30-1.2*i,2.5+.72*i),.025,rl,None,12) for i in range(5)]; tube([(.86,-29.6,2.36),(.86,-34.8,5.48)],.035,rl,None,20); tube([(.86,-29.6,1.95),(.86,-34.8,5.07)],.02,rl,None,20); flutter(F,.02)
    def frame(t,f): k=t/T; y=-30.2-2.0*t; z=1.58+.60*(-30-y)*1.0; go(dash(t,.05,y,2,1.7,20,.9,0,z+.02),f); scared(f,.5,.4); camera(f,(1.75-.2*k,y+2.5,z+.35),(-.05,y-.5,z+.95),22,-6+9*k,2.6,5)
elif SHOT=='V':      # third floor or higher
    tropic((50,0,158)); beach(); H_=hotel(0,-40,26,5,(.70,.60,.44)); hotel(38,-41,26,4,(.56,.62,.62),name='h2'); hotel(-38,-41,26,3,(.60,.56,.52),name='h3'); fl=flood(3.7,'fl',150,-60,60,.32); G=crowd(4); wh=glow('g3',(.03,.75,.16),1.6); per=lambda t,f:fl(t,3.4+.45*t,-6); fy=-34+1.0; ed=box((0,-32.5,1.3+2*3.2-.02),(26.6,.14,.46),wh); R=random.Random(4); FL=[(carinst(CARS[i%6],0,0,R.uniform(0,360)),R.uniform(-16,14),R.uniform(-31.5,-22),R.uniform(1.5,3.5)) for i in range(5)]+[(boat(0,-20,R.uniform(0,90),0,(.50,.12,.05)),4,-26,2.5)]; M_=boardmats(); FL+=[(box((0,0,0),(R.uniform(.6,2.6),R.uniform(.1,.5),.08),M_[i%4]),R.uniform(-20,18),R.uniform(-31,-16),R.uniform(1.5,4)) for i in range(40)]
    def frame(t,f):
        k=t/T; z3=1.3+2*3.2+.12; go(bstd(t,.03,la=(.30,-.42,1.02),ra=(-.30,-.42,1.02),look=(10,0,12*sin(t*2)),tor=(10,0,0),x=2.2,y=-33.3,z=z3,rz=180),f); scared(f,.7,.3); P_=((-1.9,0),(6.2,0),(-6.3,0),(2.2,3.2)); each(G,f,lambda i,g:(go(bstd(t+i,.03,la=(.30,-.42,1.02),ra=(-.30,-.42,1.02),look=(10,0,12*sin(t*2+i)),tor=(10,0,0),x=P_[i][0],y=-33.3,z=z3+P_[i][1],rz=180),f),scared(f,.7,.3)))
        for i,(o,x,y,v) in enumerate(FL): o.location=(x+v*t,y-.5*t,3.4+.45*t+(-.55 if i<5 else -.25 if i==5 else .02)+.08*sin(t*3+i)); key(o,f)
        camera(f,(8.0-1.2*k,-15.5-.6*k,8.6),(1.6,-34,6.9),23,-4+6*k,1.7,10)
elif SHOT in 'WXa':  # the girl who paid attention
    tropic((52,0,-150 if SHOT!='X' else -34)); beach(road=SHOT!='X',hills=SHOT!='X'); props(); per_=[]; sm=sea(1.2 if SHOT!='X' else .8,-.02 if SHOT!='X' else .05,foam=.05 if SHOT=='W' else .62,edge=1.3); per=lambda t,f:sm(t,None,-.5*t if SHOT=='X' else 0,(.05 if SHOT=='W' else .30+.50*ss(t/1.6)))
    if SHOT=='X': bubm=flat('bub',(.90,.95,.94),.12,em=.25); R=random.Random(3); bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=14,ring_count=8); bm_=bpy.context.object; bm_.hide_render=True; bm_.data.materials.append(bubm); BB=[]; 
    if SHOT=='X':
        for i in range(420): o=bpy.data.objects.new('bu',bm_.data); s.collection.objects.link(o); BB.append((o,R.uniform(-5,5),2.6+R.random()**1.6*9,R.uniform(.02,.085),R.uniform(0,3)))
    if SHOT=='W': bk=flat('buk',(.62,.05,.04),.4); bpy.ops.mesh.primitive_cone_add(radius1=.09,radius2=.12,depth=.20,location=(.42,-3.55,hb(.4,-3.5)+.11),vertices=36); bpy.context.object.data.materials.append(bk); cs=rough('cas',(.42,.32,.20),(.62,.50,.33),6,1,.6); [cyl((x,y,hb(x,y)-.02),(x,y,hb(x,y)+h),r,cs,None,20) for x,y,r,h in((-.28,-3.75,.13,.20),(-.05,-3.85,.10,.28),(-.45,-3.95,.09,.24),(-.2,-4.0,.12,.16))]
    if SHOT=='a': G=crowd(4)
    def frame(t,f):
        k=t/T
        if SHOT=='W': q=ss((t-.75)/.35); dz=.36*(1-q)+.02; go(bstd(t,dz,la=(.22-.02*q,-.30+.18*q,.62+.18*q),ra=(-.20,-.30+.18*q,.60+.2*q),look=(26-28*q,0,0),tor=(24*(1-q),0,0),x=.0,y=-3.1,rz=180),f); expr(f,eyebrows_left_up=.6*q,eyebrows_right_up=.6*q,mouth_open=.22*q,mouth_corner_puller=.5*(1-q),eye_left_closure=blink(t,.6),eye_right_closure=blink(t,.6)); eyes(f,0,-.2*(1-q)); camera(f,(.55-.3*k,-.75-.2*k,1.05),(.02,-3.1,.86+.12*q),33,-4+6*k,1.2,4)
        elif SHOT=='X':
            go(bstd(t,.02,la=(.24,-.10,.75),ra=(-.24,-.10,.75),x=-.30,y=-1.2,rz=184),f); expr(f)
            for o,x,y,r,p in BB: u=(t*1.3+p)%1; q=r*sin(pi*u)**.5*ss((t-.1)/1.2); o.location=(x+.15*sin(t*3+p*5),y-.3*t,.02); o.scale=(q+1e-4,q+1e-4,q*.75+1e-4); key(o,f,'location','scale')
            camera(f,(.35-.2*k,-3.5+.7*k,1.62-.1*k),(.05,4,.35),23,-3+5*k,1.3,7)
        else:
            go(bstd(t,.03,la=(.30,-.12,1.18+.05*sin(t*14)),ra=(-.16,-.46,1.16+.03*sin(t*9)),look=(-10,0,-6),tor=(8,0,0),x=.0,y=-5.0,rz=150),f); q=max(0,sin(t*13)*.5+sin(t*8)*.5); expr(f,mouth_open=.30+.45*q,eyebrows_left_inner_up=.9,eyebrows_right_inner_up=.9,eyebrows_left_up=.4,eyebrows_right_up=.4); eyes(f,0,.1); P_=((.85,-6.7,-20),(-1.0,-7.0,16),(2.1,-7.5,-28),(-2.4,-7.9,24)); each(G,f,lambda i,g:(go(bstd(t+i,.02,look=(8 if i<2 else 0,0,-P_[i][2]*.6*ss((t-.3)/.3)),x=P_[i][0],y=P_[i][1],rz=180+P_[i][2]*-1),f),scared(f,.6*ss((t-.35)/.3),.35)))
            camera(f,(.95-.25*k,-3.0-.1*k,1.62),(-.05,-6.0,1.42),28,-4+6*k,1.7,5)
elif SHOT in 'YZ':   # two weeks before: geography
    world_col((.75,.80,.85),.9); wl=rough('cw',(.60,.62,.56),(.68,.70,.64),1,.9,.1); fl=rough('cfl',(.26,.17,.10),(.38,.26,.16),2,.5,.15); wd=rough('cdw',(.36,.23,.12),(.50,.34,.19),4,.5,.2); mt=flat('cmt',(.25,.27,.29),.4,.7); bd=rough('cbd',(.018,.070,.048),(.030,.095,.066),1.4,.85,.1); ch=glow('chk',(.85,.88,.84),.65); chb=glow('chb',(.25,.60,.95),.8); chr_=glow('chr_',(.95,.30,.20),.8); box((0,0,-.05),(9,9,.1),fl); box((0,3.5,2.5),(14,.1,5),wl); box((-4.2,0,2.5),(.1,9,5),wl); box((4.6,0,2.5),(.1,9,5),wl); box((0,-4,2.5),(14,.1,5),wl); box((0,0,3.42),(14,9,.1),wl); world_col((.75,.80,.85),.9); box((0,3.42,1.72),(4.3,.06,1.75),wd); box((0,3.38,1.72),(4.15,.05,1.62),bd); box((0,3.33,.86),(4.2,.10,.04),wd)
    zz=lambda x:1.62+(.52*exp(-((x-.95)/.33)**2)-.24*exp(-((x+.05)/.42)**2)); tube([(x,3.345,zz(x)) for x in np.linspace(-1.05,1.9,60)],.013,chb,None,100); tube([(x,3.345,1.62-.30+.30*clamp((-.6-x)/1.0)+.0-.10*clamp((x+.6)/2.5)) for x in np.linspace(-1.9,1.9,50)],.013,ch,None,80); tube([(-.05,3.345,2.02),(-.05,3.345,1.55)],.010,chr_,None,6); [tube([(-.05,3.345,1.53),(-.05+sg*.07,3.345,1.63)],.010,chr_,None,4) for sg in(-1,1)]; text_=bpy.ops.object.text_add(location=(-1.0,3.345,2.32),rotation=(pi/2,0,0)); o=bpy.context.object; o.data.body='TSUNAMI'; o.data.size=.24; o.data.align_x='CENTER'; o.data.materials.append(ch); lamp((3.6,-1,2.4),240,2.2,(0,72,0),(1,.95,.86)); lamp((0,.5,3.1),70,2.5,(0,0,0),(1,.97,.92)); lamp((-1.2,-2.4,2.3),50,1.4,(58,0,-20),(.9,.95,1))
    def desk(x,y): e=empty('desk'); e.location=(x,y,0); box((0,0,.62),(.66,.46,.03),wd,e,.01); [cyl((sx*.29,sy*.19,0),(sx*.29,sy*.19,.61),.014,mt,e,10) for sx in(-1,1) for sy in(-1,1)]; box((0,-.52,.38),(.38,.36,.03),wd,e,.01); box((0,-.70,.66),(.38,.03,.24),wd,e,.01); [cyl((sx*.17,-.52+sy*.15,0),(sx*.17,-.52+sy*.15,.37),.013,mt,e,10) for sx in(-1,1) for sy in(-1,1)]; box((0,.0,.645),(.30,.21,.012),flat('pap',(.80,.80,.76),.8),e); return e
    [desk(x,y) for x,y in((0,0),(-1.15,.15),(1.15,.1),(-.6,1.35),(.75,1.35))]; TE_=folk('nora.blend',(.30,.08,.12),(.06,.07,.09)) if SHOT=='Y' else None; B_=folk('boy.blend',(.10,.25,.42),(.10,.10,.12)); 
    if SHOT=='Z': tube([(-.10+.004*i,.03+.018*sin(i*.35)+(.05*exp(-((i-30)/7)**2)),.654) for i in range(50)],.0022,flat('pen',(.04,.12,.55),.5),None,80); pc=cyl((0,0,0),(0,0,.15),.004,flat('pcl',(.75,.50,.04),.5))
    def seatd(t,x,y,la,ra,look=(0,0,0),tor=(6,0,0)):   # small sitter facing +Y
        z0=RHZ; o_=lambda p:tuple(np.array(p,float)+np.array((0,0,z0-.50))); P=body((-8,0,0),tor,look,o_(la),o_(ra),(.10,-.36,z0-.42),(-.10,-.34,z0-.42),curl=.5,kn=[(.2,-3,z0+1),(-.2,-3,z0+1)],el=[(.6,.2,z0-.1),(-.6,.2,z0-.1)],toes=[(.05,-.8,-.2),(-.05,-.8,-.2)]); return P,M.Translation((x,y,.50-z0))@M.Rotation(rad(180),4,'Z')
    def frame(t,f):
        k=t/T
        who(B_); go(seatd(t+1,-1.15,-.36,(.16,-.36,.72),(-.16,-.36,.72),(4,0,6*sin(t))),f); expr(f)
        if SHOT=='Y': who(TE_); q=.10*sin(t*4); go(bstd(t,.01,la=(.26,-.08,.98),ra=(-.52,.02,1.52+q),look=(0,0,8*sin(t*2)),tor=(0,0,-10),x=1.55,y=2.85,z=0,rz=-14),f); expr(f,mouth_open=.10+.25*max(0,sin(t*15))); eyes(f,0,0); who(hero); go(seatd(t,0,-.52,(.17,-.38,.72),(-.17,-.38,.72),(-6,0,-4)),f); expr(f); camera(f,(.62-.25*k,-2.3+.45*k,1.42),(.05,2.6,1.38),23,-3+4*k,.9,6)
        else: who(hero); w_=.03*sin(t*11); go(seatd(t,0,-.52,(.17,-.38,.72),(-.09+.05*k+w_*.3,-.46+w_*.3,.74),(18-24*ss((t-.75)/.3),0,0),(12,0,0)),f); expr(f,eyebrows_left_up=.5*ss((t-.75)/.3),eyebrows_right_up=.5*ss((t-.75)/.3),mouth_corner_puller=.35,eye_left_closure=blink(t,.7),eye_right_closure=blink(t,.7)); eyes(f,0,-.3*(1-ss((t-.75)/.3))); pc.location=(.09-.05*k-w_*.3-.02,.03,.70); pc.rotation_quaternion=Q((1,.4,0),rad(28)); key(pc,f,'location','rotation_quaternion'); camera(f,(.38-.2*k,1.15-.1*k,1.12),(.0,-.38,.88),27,3-5*k,.9,3.4)
elif SHOT=='b':      # everyone off the beach
    tropic((52,0,150)); beach(); hotel(-34,-39,24,5); hotel(32,-39,28,4,(.56,.62,.62),name='h2'); props(); G=crowd(5); G2=[(o,random.Random(i)) for i,o in enumerate(G)]; flutter(F,.02); XS=(-2.6,2.4,-4.6,4.3,-.6); girl_=folk('mia.blend',(.62,.50,.05),(.05,.16,.34))
    def frame(t,f):
        k=t/T; go(dash(t,1.1,-3.0-2.4*t,0,1.75,14),f); scared(f,.7,.4); each(G,f,lambda i,g:(go(dash(t+i*.31,XS[i],-2.4-.75*((i*2)%5)-(2.3+.12*i)*t,0,1.7+.05*i,14,1,i),f),scared(f,.7,.5))); who(girl_); go(dash(t+.2,.35,-4.0-2.35*t,0,2.0,12),f); scared(f,.5,.4); who(hero); camera(f,(-.4+.5*k,1.2-4.0*k,2.5),(.2,-18,2.0),24,-4+6*k,1.8,9)
elif SHOT in 'cef':  # from the hill: it drains; the next one; the wait
    if SHOT=='f': L0=tropic((70,0,-70),4.2,.9)
    else: tropic((50,0,-40))
    beach(); trail(); hotel(-40,-39,24,5); hotel(30,-38,24,4,(.56,.62,.62),name='h2'); yp=-84; zp=float(hill_z(PATHX(yp),yp)); R=random.Random(4); M_=boardmats()
    if SHOT=='c': fl=flood(2.4,'fl',210,-46,110,.30); per=lambda t,f:fl(t,2.5-.75*t,9+3*t)
    else: fl=flood(-1.2,'fl',210,2,130,.15) if SHOT=='f' else flood(-2.0,'fl',240,14,190,.10); per0=fl
    if SHOT=='e': w_=tsunami(F,lambda t:150-20*t,17,330,6,1.0,40,mk=1.2); r_=RC(); ar=farrow(r_,16); per=lambda t,f:(w_.mv(t,f),fl(t,-2.0,3))
    if SHOT=='f': per=lambda t,f:fl(t*3,-1.2+1.0*sin(t*3),2)
    for i in range(90): o=box((R.uniform(-70,70),R.uniform(-38,9),0),(R.uniform(.8,4),R.uniform(.2,1.2),.12),M_[i%4]); o.location.z=(hb(o.location.x,o.location.y) if o.location.y>-18 else 1.40)+.08; o.rotation_euler=(R.uniform(-.1,.1),R.uniform(-.1,.1),R.uniform(0,6))
    [setattr(carinst(CARS[i%6],R.uniform(-50,50),R.uniform(-33,-10),R.uniform(0,360)),'rotation_euler',(rad(R.choice((0,0,12))),rad(R.choice((0,178,90))),R.uniform(0,6))) for i in range(9)]
    def frame(t,f):
        k=t/T; x=PATHX(yp)
        if SHOT=='c': go(bstd(t,.02,la=(.22,-.2,1.32),ra=(-.24,-.12,.98),x=x-1.0,y=yp+4.0,rz=184),f); expr(f); camera(f,(x+.6-.4*k,yp-.4,float(hill_z(x,yp))+2.9),(x-1,yp+50,2),22,-3+5*k,1,9)
        elif SHOT=='e': gone(f); aim_arrow(ar,f,(0,0,-50),(0,-1,0),0); camera(f,(-8+3*k,-70,zp-4),(-2,60,2),25+6*k,-4+6*k,1.4,11)
        else:
            go((lambda P,m:(P,m))(*bstd(t,.02,la=(.26,-.10,.98),ra=(-.26,-.10,.98),look=(-2,0,14*sin(t*1.7)),tor=(2,0,0),x=x-.6,y=yp+3.6,rz=184)),f); expr(f); L0.rotation_euler=(rad(66-30*sin(pi*t/T)),0,rad(-78+130*t/T)); key(L0,f,'rotation_euler')
            for i,c in enumerate([o for o in bpy.data.objects if o.name.startswith('cl') and abs(o.location.y)>1000]): c['x0']=c.get('x0',c.location.x); c.location.x=c['x0']+420*t*(1 if i%2 else 1.3); key(c,f)
            camera(f,(x+.5-.2*k,yp-.2,float(hill_z(x,yp))+2.5),(x-.4,yp+50,6),23,-2+3*k,.7,9)
elif SHOT=='d':      # stay up there
    tropic((52,0,-150)); beach(veg=False); trail(); yp=-84; x=PATHX(yp); flutter(F,.012)
    def frame(t,f): k=t/T; go(bstd(t,.02,la=(.28,-.12,1.0),ra=(-.16,-.44,1.28),look=(4,0,-8+6*sin(t*2)),tor=(4,0,0),curl=.08,x=x,y=yp,rz=180),f); expr(f,eyebrows_left_down=.7,eyebrows_right_down=.7,mouth_open=.10+.25*max(0,sin(t*13)),eye_left_closure=blink(t,.55),eye_right_closure=blink(t,.55)); eyes(f,0,0); z=float(hill_z(x,yp)); camera(f,(x+.30-.15*k,yp+2.05-.1*k,z+1.62),(x,yp,z+1.62),29,-4+6*k,1.3,3.5)
elif SHOT=='g':      # his own feet at the old waterline
    tropic(); beach(road=False,hills=False); seabed(); props(); w_=tsunami(F,lambda t:175-20*t,13,260,2,1.0,24,mk=1.2); per=lambda t,f:w_.mv(t,f)
    def frame(t,f): k=t/T; go(bstd(t,.02,la=(.30,-.12,.98),ra=(-.30,-.12,.98),x=.55,y=-.4,rz=180),f); expr(f); camera(f,(-.35+.25*k,-3.4+.4*k,1.05),(.3,30,2.4),21,3-5*k,1.2,8)
else:                # h: minutes left, in his eyes
    tropic((52,0,-20)); beach(road=False,hills=False,veg=True); w_=tsunami(F,lambda t:46-12*t,11,150,3,1.0,22); per=lambda t,f:w_.mv(t,f)
    def frame(t,f): k=t/T; go(bstd(t,.02,look=(-2,0,10-16*ss(t/.6)),x=0,y=-3,rz=0),f); scared(f,1,.35+.2*k,blink(t,.35)); eyes(f,.10-.2*ss(t/.5),0); camera(f,(.16-.06*k,-4.0+.12*k,1.99),(-.02,-3,1.95),36,4-6*k,1.2,2.8)
s.cycles.transparent_max_bounces=32
for f in range(-1,F+2): frame(f/FPS,f)
after(); render(F,per)
