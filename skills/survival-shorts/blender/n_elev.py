"""New widescreen lift scenes: checking the phone, pulling down by the rail, riding again, the 1850s show."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'n_pre.py')).read()); BLEND='betty.blend' if SHOT=='bettyrides' else 'airman.blend' if SHOT[:4]=='otis' else 'office.blend'
exec(rd('air.py')); exec(rd('shaft.py')); exec(cutout(rd('elevator.py'),'def soft(','CX=['))
go=lambda pm,f:put(pm[0],f,pm[1])
def inside(): ghost(C,'front'); world_col((.55,.65,.8),.10); box((0,0,-.16),(14,14,.1),flat('void',(.004,.004,.005),1)); box((0,6,-3),(14,.1,6),bpy.data.materials['void']); [box((x*4.32,.1,1),(6,.1,14),bpy.data.materials['void']) for x in(-1,1)]
def phone_():
    e=empty('ph'); e.rotation_mode='QUATERNION'; box((0,0,0),(.074,.010,.152),flat('phb',(.02,.02,.022),.3),e,.004); box((0,-.0056,0),(.067,.001,.143),flat('scr',(.10,.30,.55),.1,em=2.2,coat=1),e); w=flat('wht',(.9,.95,1),.5,em=3)
    for i in range(4): box(((-1)**i*.008,-.0064,.045-.026*i),(.040,.001,.015),w,e)
    return e
if SHOT=='phone':
    C=cabin(); inside(); soft(.6); passing(F,-2.2,26); ph=phone_(); gl_=lamp((0,0,0),.8,.10,col=(.55,.78,1),kind='POINT')
    def frame(t,f):
        k=t/T; th=.02*sin(t*9); pm=stand(t,.02,(.10,-.33,1.20*TOP/1.62),(-.07+th,-.37,1.17*TOP/1.62),look=(24,0,5),tor=(5,0,0),w=.12,curl=.55,rz=14); go(pm,f); expr(f,eye_left_closure=max(blink(t,.8),.22),eye_right_closure=max(blink(t,.8),.22),mouth_corner_puller=.2); eyes(f,0,.35)
        P,m=pm; m=m if isinstance(m,M) else M.Translation(m); h=(m@P.get('hand_l')).to_translation(); h2=(m@P.get('hand_r')).to_translation(); c=(h+h2)/2+m.to_quaternion()@V((0,-.055,.075)); ph.location=c; ph.rotation_quaternion=m.to_quaternion()@Q((1,0,0),rad(-40))@Q((0,0,1),rad(180)); key(ph,f,'location','rotation_quaternion'); gl_.location=c+m.to_quaternion()@V((0,.10,.10)); key(gl_,f)
        camera(f,(1.15-.35*k,-2.55+.2*k,1.42),(0,-.05,1.28),34,-2+3*k,.7,3.4)
elif SHOT=='railpull':
    C=cabin(); inside(); soft(.8); passing(F,16,24); flick(C,lambda t:.82+.2*nz(t,15,3),F)
    def frame(t,f):
        k=t/T; q=ss((t-.12)/.38); d=ss((t-.75)/1.1); up=.22*(1-d); low=.52*d; x0=.50; Z=.95+.03; inv=lambda p:tuple((M.Translation((x0,.18,up-low))@M.Rotation(rad(90),4,'Z')).inverted()@V(p))
        la=np.array(inv((1.05,.42,Z)))*q+np.array((.42,-.3,1.25))*(1-q); ra=np.array(inv((1.05,-.02,Z)))*q+np.array((-.42,-.3,1.2))*(1-q); ft=(1-d)
        P=body((10*d,0,0),(8+20*d,4*sin(t*3)*(1-d),0),(-6+6*d,0,-14*ft*sin(t*2)-30*d*0),la,ra,(.14,.05-.05*d,ANK+low+.10*ft*(1+.4*sin(t*4))),(-.14,.10-.05*d,ANK+low+.05*ft),curl=.8*q+.15,kn=[(.35,-2.5,.8),(-.35,-2.5,.8)],toes=[(.1,-.8,-.6*ft-.35),(-.1,-.8,-.6*ft-.35)])
        put(P,f,M.Translation((x0,.18,up-low))@M.Rotation(rad(90),4,'Z')); pain(f,.35+.35*d,.2) if t>.7 else scared(f,.85,.35); eyes(f,0,0); camera(f,(-1.0+.55*k,-3.0+.2*k,1.10-.25*k),(.42,.1,.98-.36*d),42,-4+6*k,1.7,4)
elif SHOT=='bettyrides':
    C=cabin(True); inside(); soft(.7); passing(F,-3.0,30,gap=3.2)
    def frame(t,f):
        k=t/T; q=ss((t-2.4)/.8); H=TOP/1.62; r=ss((t-.5)/1.2); go(stand(t,.01,(.12,-.20,(.88+.02*r)*H),(-.10,-.215,(.89+.02*r)*H),(-14*r+10*q,0,-10*r+8*q),(-2*r,0,0),w=.10,curl=.35,rz=-16),f)
        b=blink(t,.9,2.35,3.7); expr(f,eyebrows_left_inner_up=.55*(1-q),eyebrows_right_inner_up=.55*(1-q),mouth_corner_puller=.10+.60*q,mouth_elevation=.12*q,mouth_compression=.35*(1-q),eye_left_closure=b,eye_right_closure=b); eyes(f,.05*sin(t),-.32*r+.32*q); camera(f,(-.95+.55*k,-2.65+.65*k,1.38),(0,0,1.26+.10*k),35,2-3*k,.45,3.2)
else:   # 1850s: a hall, a crowd, a hoist
    dress((.035,.033,.035),(.06,.055,.05)); HP=3.7; world_col((.95,.84,.66),.55); bpy.ops.object.light_add(type='SUN',rotation=(rad(38),0,rad(-42))); L_=bpy.context.object.data; L_.energy=2.6; L_.color=(1,.88,.68); L_.angle=.12
    wo=rough('timber',(.16,.085,.04),(.30,.17,.085),2.6,.7,.35); ir=flat('iron',(.10,.14,.13),.45,.4); fl=rough('planks',(.16,.10,.06),(.25,.17,.10),2,.7,.2); box((0,0,-.05),(60,60,.1),fl); pn=flat('pane',(.62,.50,.33),.6,em=.42,emc=(1,.80,.50)); hemp=rough('hemp',(.30,.20,.10),(.52,.38,.20),30,.9,.4)
    box((0,16,9),(110,.1,26),pn)
    for x in np.arange(-40,41,4): cyl((x,14,0),(x,14,9),.16,ir,None,16)
    for z in(3,6,9): box((0,14,z),(90,.18,.22),ir)
    for x in np.arange(-40,41,1): box((x,15.8,8),(.05,.05,26),ir)
    for c in range(-10,10): a=np.linspace(0,pi,24); cc=Cable(.07,ir,24,8); cc.set(np.stack([c*4+2+2*np.cos(a),14+0*a,9+1.9*np.sin(a)],1))
    for sx in(-1,1):
        box((sx*1.45,0,4.3),(.20,.26,8.6),wo,bev=.01); box((sx*2.2,0,.12),(1.7,.24,.24),wo,bev=.01); o=box((sx*2.1,0,1.5),(.14,.16,3.4),wo,bev=.01); o.rotation_euler=(0,rad(sx*-26),0)
        for i in range(34): o=box((sx*1.325,0,.6+.20*i),(.07,.16,.085),ir); o.rotation_euler=(0,rad(sx*24),0)
    box((0,0,8.6),(3.5,.34,.34),wo,bev=.01); dr=cyl((0,-.22,8.30),(0,.22,8.30),.30,ir,None,32); C=empty('plat')
    for i in range(6): box((-1.05+.42*i,0,0),(.40,1.7,.08),wo,C,.008)
    box((0,0,-.12),(2.5,.20,.18),wo,C,.01); [box((sx*1.20,0,1.25),(.13,.16,2.5),wo,C,.01) for sx in(-1,1)]; box((0,0,2.50),(2.55,.20,.20),wo,C,.01); bow=Cable(.022,ir,30,6); bow.o.parent=C; bow.set([(x,0,2.72+.18*(1-(x/1.1)**2)) for x in np.linspace(-1.12,1.12,30)]); cyl((0,0,2.60),(0,0,2.95),.03,ir,C)
    [box((sx*1.02,-.55*0+.55,.32),(.44,.44,.48),wo,C,.015) for sx in(-.86,)]; cyl((.80,.45,.04),(.80,.45,.62),.24,wo,C,24)
    hat=empty('hat'); hat.rotation_mode='QUATERNION'; hb=flat('silk',(.012,.012,.014),.3); cyl((0,0,0),(0,0,.155),.098,hb,hat,40); cyl((0,0,-.004),(0,0,.006),.158,hb,hat,40); cyl((0,0,.008),(0,0,.030),.0995,flat('band',(.06,.02,.02),.5),hat,40)
    def onhat(P,m,f): h=m@P.get('head'); q=h.to_quaternion(); hat.location=h.to_translation()+q@V((0,.098,-.012)); hat.rotation_quaternion=q@Q((1,0,0),rad(-90))@Q((0,0,1),0); key(hat,f,'location','rotation_quaternion')
    # the crowd: a few frozen people, copied
    if SHOT=='otis':
        ps=[]; R=random.Random(5)
        for i,(la,ra,lk) in enumerate((((.30,-.05,.90),(-.30,-.05,.90),(-24,0,0)),((.12,-.22,1.12),(-.10,-.24,1.10),(-28,0,6)),((.42,-.42,1.62),(-.30,-.05,.90),(-26,0,-6)))):
            P,m=stand(0,0,la,ra,lk); put(P,-200-i*10,m); s.frame_set(-200-i*10); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); g=[]
            for o in hero.children:
                if o.type=='MESH' and not o.hide_render: me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); g.append(me)
            ps.append(g)
        for o in HERO:
            o.animation_data_clear()
            if o.type=='MESH' and o.data.shape_keys: o.data.shape_keys.animation_data_clear()
        LAST.clear(); s.frame_set(0); cols=[flat('coat%d'%i,c,.8) for i,c in enumerate(((.05,.035,.03),(.03,.04,.05),(.09,.07,.05),(.12,.05,.04),(.05,.06,.045)))]
        for i in range(64):
            x,y=R.uniform(-5.2,5.2),-2.7-R.random()**1.0*4.6
            if abs(x)<.55 and y<-4.5: x+=1.2 if x>0 else -1.2
            e=empty('p'); e.location=(x,y,0); e.rotation_euler=(0,0,rad(180+R.uniform(-9,9)+x*4)); q=R.uniform(.92,1.05); e.scale=(q,)*3; co_=cols[R.randrange(5)]; hh=R.random()<.62
            for me in R.choice(ps):
                o=bpy.data.objects.new('c',me); s.collection.objects.link(o); o.parent=e
                if any(m_ and m_.name.startswith('cloth') for m_ in me.materials): 
                    j=[k_ for k_,m_ in enumerate(me.materials) if m_.name.startswith('cloth')][0]; o.material_slots[j].link='OBJECT'; o.material_slots[j].material=co_
            if hh: cyl((0,.02,1.745),(0,.05,1.89),.098,hb,e,24); cyl((0,.02,1.742),(0,.022,1.752),.158,hb,e,24)
    axe=empty('axe'); st_=brushed('steel',(.62,.63,.65),.25); cyl((0,0,0),(.95,0,0),.021,wo,axe,16); hd=mesh_=bpy.data.meshes.new('ax'); a=[(-.045,.022,.05),(.05,.022,.05),(.05,.022,-.04),(-.045,.022,-.04),(.10,.002,.24),(-.10,.002,.24)]
    v=[(x,y,z) for x,y,z in a]+[(x,-y,z) for x,y,z in a]; hd.from_pydata(v,[],[(0,1,2,3),(9,8,7,6),(0,5,4,1),(6,7,10,11),(3,2,8,9),(1,4,10,7),(0,6,11,5),(5,11,10,4),(1,7,8,2),(0,3,9,6)]); hd.materials.append(st_); o=bpy.data.objects.new('ax',hd); s.collection.objects.link(o); o.parent=axe
    RP=Cable(.034,hemp,60,10); R2=Cable(.034,hemp,60,10); TC=2.25; ZC=HP+3.75; dz=lambda t:0 if SHOT=='otis' else -.17*min(1,(max(0,t-TC)/.19)**2)+.035*exp(-max(0,t-TC-.19)*7)*sin(max(0,t-TC-.19)*24)*(t>TC+.19)
    def per(t,f):
        z=HP+dz(t)
        if SHOT=='otis' or t<TC: RP.set([(0,0,z+2.93),(0,0,ZC+.0)]); R2.set([(0,0,ZC),(0,0,8.05)])
        else:
            u=t-TC; q=1-exp(-u*7); P_=[]; [P_.append((.34*q*sin(v*2.6)*(1+.3*sin(u*9)*exp(-u*2)),-.12*q*v,z+2.93+(ZC-HP-2.93)*(v if u<.03 else (sin(v*2.2)*.62)))) for v in np.linspace(0,1,24)]; RP.set(P_); R2.set([(.05*sin(u*8+v*2)*exp(-u)*v,0,8.05-(8.05-ZC-.25*q)*v) for v in np.linspace(0,1,20)])
    def frame(t,f):
        k=t/T; z=HP+.04+dz(t); C.location=(0,0,HP+dz(t)); key(C,f)
        if SHOT=='otis':
            q=ss((t-.4)/.7); pm=stand(t,.01,(.55*q+.30*(1-q),-.12,1.22*q+.92*(1-q)),(-.55*q-.30*(1-q),-.12,1.20*q+.92*(1-q)),look=(16,0,14*sin(t*1.1)),tor=(0,0,6*sin(t*1.1)),curl=.2); P,m=pm; m=M.Translation((0,-.15,z))@m; put(P,f,m); onhat(P,m,f); expr(f,mouth_open=.18+.14*sin(t*11),mouth_corner_puller=.4,eye_left_closure=blink(t,1,2.8),eye_right_closure=blink(t,1,2.8)); eyes(f,0,.1); hide([axe]); camera(f,(-1.9+1.3*k,-8.6+.9*k,1.95+.25*k),(0,0,3.45+.35*k),31,-3+4*k,.7,8)
            for o in axe.children: o.hide_render=True
        else:
            j=exp(-max(0,t-TC-.18)*4)*(t>TC+.18); up=ss((t-.3)/.5)*(1-ss((t-3.0)/.6)); pm=stand(t,.10*j,(.30+.22*j,-.10,.92+.22*j),(-.30-.22*j,-.10,.92+.20*j),look=(-20*up+4*j,0,8*sin(t)),curl=.3); P,m=pm; m=M.Translation((0,-.15,z))@m; put(P,f,m); onhat(P,m,f); g=ss((t-3.0)/.5); b=max(blink(t,1.0,3.9),.8*j); expr(f,mouth_corner_puller=.75*g,mouth_open=.15*g,eyebrows_left_up=.4,eyebrows_right_up=.4,eye_left_closure=b,eye_right_closure=b); eyes(f,0,0)
            a=keys(t,[(0,58),(.55,74),(.95,78),(1.18,0),(1.32,2),(1.62,70),(1.95,80),(TC,-2),(TC+.18,-24),(TC+.6,30),(TC+1.1,95),(T+.1,100)]); axe.location=(.62+.40*sin(rad(max(0,a)))*0+.0,-.02,ZC-.0); hx=1.02; ca,sa=cos(rad(a)),sin(rad(a)); axe.location=(hx-ca*.98+(.6*ss((t-TC-.5)/.6)),-.03,ZC+sa*.98); axe.rotation_euler=(rad(0),rad(a),0); key(axe,f,'location','rotation_euler')
            c=ss((t-TC-.05)/.55); camera(f,(-1.0+.35*k,-2.1-1.7*c,ZC+.12-1.75*c),(.12,0,ZC-.10-2.05*c),27+3*c,-4+6*k,.8+7*j,6)
for f in range(-1,F+2): frame(f/FPS,f)
render(F,per)
