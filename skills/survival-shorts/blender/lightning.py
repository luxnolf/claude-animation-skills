"""Lightning about to strike: crouch or run, 34 shots.  python lightning.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
ST=dict(A=0,B=1.95,C=2.85,D=3.72,E=4.95,F=6.33,G=8.92,H=10.72,I=12.62,J=14.48,K=15.74,L=17.04,M=19.15,N=20.06,O=22.26,P=25.1,Q=26.62,R=28.06,S=29.66,T=31.6,U=32.72,V=34.95,W=35.66,X=36.72,Y=38.48,Z=40.3,a=41.58,b=44.7,c=47.52,d=49.52,e=50.64,f=52.24,g=54.24,h=55.36,end=57.2)
_k=list(ST); FRAMES={k:round(ST[_k[i+1]]*30)-round(ST[k]*30) for i,k in enumerate(_k[:-1])}
SHOT=sys.argv[1]; BLEND='bro1.blend' if SHOT in 'abcd' else 'office.blend' if SHOT=='O' else 'tess.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'air.py')).read())
for _f in('carstage.py','stormstage.py','wirestage.py','trainstage.py','boltstage.py'): exec(open(os.path.join(HERE,_f)).read())
F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; after=lambda:None; KIT=((.80,.36,.02),(.030,.035,.050)); HAIR=(.085,.045,.022); KX=KY=0
if BLEND=='tess.blend': dress(*KIT); bpy.data.objects['shoes'].data.materials[0]=flat('boot',(.42,.035,.025),.45)
if BLEND=='bro1.blend': dress((.07,.20,.30),(.16,.13,.09))
hero.parent=None; EAR=dict(la=(.115,-.06,1.545),ra=(-.115,-.06,1.545),el=[(.75,-.45,1.1),(-.75,-.45,1.1)])
def folk(name,top,legs): g=guest(name); who(g); (recolor([o for o in g.children if o.name.split('.')[0]=='clothes'][0],top,legs) if top else None); who(hero); return g
spk=lambda ev,F,size:bits(ev,F,[flat('spark',(1,.55,.15),.5,em=45,emc=(1,.50,.12))],5,size,stretch=1.4)
RED=lambda:glow('redf',(.95,.02,.01),1.7); YEL=lambda:glow('yelf',(1,.62,.03),1.7); GRN=lambda:glow('grnf',(.04,.62,.16),1.6)
def puffs_(te,p,n=8,size=1.6,col=(.42,.38,.34),al=.42):
    for i in range(n):
        o=cloud(i,1,col,.8,al); an=6.283*i/n+.4
        for f in range(-1,F+2): v=max(0,f/FPS-te); d=1-exp(-v*2.6); o.location=(p[0]+d*cos(an)*.9,p[1]+d*.7*sin(an),p[2]+.15+.9*(1-exp(-v*1.6))*(.4+.6*abs(sin(i*2.2)))); q=size*(.25+(1-exp(-v*3)))*max(0,1-v*.28) if v>0 else 0; o.scale=(q+1e-4,q+1e-4,1); key(o,f,'location','scale')
fwd=lambda rz:np.array((sin(rad(rz)),-cos(rad(rz)),0))
def duck(t,x=0,y=0,rz=0,look=(4,0,0),j=1,z=.045):   # crouched on the toes, hands over the ears
    kw=dict(look=look,tor=(22,0,0),j=j); P,_=crouch(t,x,y,z,rz,**kw); h=P.get('head').to_translation(); q=P.get('head').to_quaternion(); ax=q@V((1,0,0)); up=q@V((0,1,0)); e=lambda k:tuple(h+V((k*.140,.010,-.055)))
    la,ra=e(1),e(-1); dz=.47; w=.006*j; return body((14,0,0),(22+2*sin(t*9)*j,0,2*sin(t*7)*j),look,(la[0]+w*sin(t*17),la[1],la[2]),(ra[0]+w*sin(t*15),ra[1],ra[2]),(.12,-.08,ANK+dz),(-.12,-.02,ANK+dz),curl=.15,el=[(.50,-.45,h.z-.38),(-.50,-.45,h.z-.38)],toes=[(.12,-1,-.38),(-.12,-1,-.38)]),M.Translation((x,y,z-dz))@M.Rotation(rad(rz),4,'Z')
def strk(t,te,p,F=None): return pulse(t,te)
if SHOT=='A':      # her hair is already up, and the sky cracks open behind her
    fl=lambda t:pulse(t,.02,.5)+.25*pulse(t,1.25,.3); thunder(F,(58,0,-38),1.5,fl=fl); pitch(); turf(F,(0,4),(5,3)); hairup(F,lambda t:.86+.14*ss(t/.8)); skybolt(F,(-9,64,62),(4.6,58,0),.02,.24,4,8,.5,light=1.2e5); flutter(F,.012); rainfall(F,(0,2,2)); lamp((1.6,-2.4,2.5),60,1.2,(50,0,34),(.80,.86,1)); lamp((-1.5,1.4,2.2),90,.8,(-50,0,-46),(.70,.78,1))
    def frame(t,f): k=t/T; go(stand(t,.02,la=(.30,-.20,1.12+.10*ss((t-.5)/.6)),ra=(-.28,-.18,1.06),look=(-5+3*sin(t*3),0,14*sin(t*2.6)),tor=(3,0,5*sin(t*2.6))),f); scared(f,.95,.35+.3*ss((t-.2)/.3),blink(t,.95)); eyes(f,.15*sin(t*2.6),.18); camera(f,(.20-.10*k,-1.42+.10*k,1.50),(0,.1,1.60),33,-3+5*k,1.2,5)
elif SHOT=='B':    # crouch
    thunder(F,(58,0,-38),1.5); pitch(); turf(F,(0,.6),(3.4,2.6)); hairup(F); flutter(F,.01); rainfall(F); L_=Leader((-8,46,58),(2,40,24),.16,8,6); lamp((2,-3,3),90,1.4,(48,0,34),(.82,.88,1))
    def frame(t,f): k=t/T; d=ss(t/.34); P,m=duck(t,0,0,-8,(-4,0,0),1.4); go((P,m@M.Translation((0,0,.12*(1-d)))),f); scared(f,.9,.35); eyes(f,0,.15); camera(f,(.9-.2*k,-3.3+.3*k,.62),(0,0,.86),32,-4+6*k,1.3,6); L_.set(.35+.65*k)
elif SHOT=='C':    # or run
    thunder(F,(58,0,-38),1.5); pitch(); turf(F,(0,-1),(3.6,3)); hairup(F); flutter(F,.02); rainfall(F); lamp((2,-5,3),110,1.4,(48,0,34),(.82,.88,1))
    def frame(t,f): k=t/T; y=1.4-3.2*t; go(run(t,0,y,.045,4,1.95,15),f); scared(f,.85,.5); eyes(f,0,0); camera(f,(.85-.2*k,y-2.6-.2*k,.95),(0,y,1.10),27,5-8*k,2,6)
elif SHOT=='D':    # threads of light reach up from her fingers
    thunder(F,(58,0,-38),1.2,k=.8); pitch(lights=False); hairup(F); flutter(F,.01); H=[None]; bl=Bolts([(lambda t,i=i:None if H[0] is None or ((t*3.1+i*.37)%1)>.72 else (H[0][i],H[0][i]+np.array((.02*sin(i*2+t*3),.01,.07+.025*sin(t*9+i)))) ) for i in range(4)],.0008,.07,18,9,(.45,.38,1.0)); lamp((-1.2,-1.6,2.6),34,.9,(40,0,-36),(.78,.84,1)); hl=lamp((.3,-.4,1.9),3.2,.1,(0,0,0),(.45,.42,1),kind='POINT')
    def frame(t,f):
        k=t/T; P,m=stand(t,.0,la=(.32,-.46,1.42+.05*ss(t/.8)),ra=(-.28,-.10,.95),look=(4,0,20),tor=(0,0,4),curl=.10,el=[(.9,-.1,1.05),(-.9,.3,.9)]); go((P,m),f); scared(f,.8,.3); eyes(f,.3,-.1); H[0]=[np.array((m@P.get(b+'_03_l')@V((0,.022,0)))[:]) for b in('index','middle','ring','pinky')]; bl.set(t,f); hl.location=V(H[0][1])+V((0,-.05,.06)); hl.data.energy=.55+.25*sin(t*23); key(hl,f); hl.data.keyframe_insert('energy',frame=f); camera(f,(.62-.05*k,-1.30+.06*k,1.46),(.22,-.30,1.52),40,-5+7*k,1,3.5)
elif SHOT=='E':    # and the strike feels its way down toward her
    thunder(F,(58,0,-38),1.3,k=.85); pitch(); turf(F,(0,0),(3,2.6)); hairup(F); flutter(F,.01); L_=Leader((-5,16,46),(.1,.3,3.1),.045,24,7,12,.035); ar=farrow(RED(),1.5); lamp((2,-4,3),110,1.4,(48,0,34),(.82,.88,1)); up=Bolts([lambda t:((0,0,1.75),(.02,.1,2.0+.7*ss((t-.5)/.7)))],.008,.05,20,12,(.55,.50,1.0))
    def frame(t,f): k=t/T; go(stand(t,.04,la=(.34,-.16,1.20),ra=(-.34,-.16,1.14),look=(-34*ss(t/.5),0,-8),tor=(-5,0,0)),f); scared(f,.9,.5); eyes(f,0,.3); L_.set(.12+.86*max(0,k)**1.15); up.set(t,f); aim_arrow(ar,f,(1.35,-.2,4.5-.25*sin(t*8)),(-.28,.02,-1),.72*ss((t-.25)/.25)); camera(f,(1.3-.4*k,-5.6+.5*k,.42),(0,.6,3.0),18.5,-5+8*k,1.3,9)
elif SHOT=='F':    # fifty thousand degrees: a strike on the far goal
    fl=lambda t:pulse(t,.28,.7); thunder(F,(58,0,-38),1.2,fl=fl); pitch(goal=17); turf(F,(0,2),(5,3)); skybolt(F,(-10,34,54),(2.2,17,2.5),.28,.11,12,10,.6,hold=1.1,light=7e4,j=.14); hide(HERO); rainfall(F,(0,3,3)); spk([(.30+.02*i,(2.2,17,2.5),16,7,(0,-1,2.5),.15) for i in range(8)],F,(.010,.035))
    def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,-60)); expr(f); camera(f,(-.8+.9*k,1.0+1.4*k,.95),(.9,17,5.3),21,-5+8*k,1.0+2.2*pulse(t,.28,.5),9)
elif SHOT=='G':    # hotter than the surface of the sun
    world_col((.002,.003,.008),1); hide(HERO); m,t_,n,p=nodes('sun'); mp=n.new('ShaderNodeMapping'); t_.links.new(objtex(t_),mp.inputs[0])
    for f in(-1,F+1): mp.inputs['Location'].default_value=(.02*f/FPS,.03*f/FPS,.10*f/FPS); mp.inputs['Location'].keyframe_insert('default_value',frame=f)
    no=nse(t_,5.5,10,mp.outputs[0],.72); t_.links.new(ramp(t_,no,[(.34,(.55,.06,.0)),(.50,(1,.26,.02)),(.66,(1,.62,.14))]),p.inputs['Emission Color']); p.inputs['Base Color'].default_value=(0,0,0,1); lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; t_.links.new(_math(t_)('MULTIPLY_ADD',lw.outputs['Facing'],-.9,1.75),p.inputs['Emission Strength']); bpy.ops.mesh.primitive_uv_sphere_add(radius=2.3,location=(-1.75,1.5,1.0),segments=128,ring_count=64); su=bpy.context.object; su.data.materials.append(m); bpy.ops.object.shade_smooth()
    halo(None,(-1.75,1.6,1.0),3.5,(1,.36,.06),.9); skybolt(F,(1.45,0,4.6),(.95,0,-2.6),0,.045,33,6,.5,hold=9,light=0,j=.10,blen=.22); R=random.Random(3); st=glow('stars',(1,1,1),1.5); 
    for i in range(150): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.018,location=(R.uniform(-9,9),16,R.uniform(-12,14))); bpy.context.object.data.materials.append(st)
    def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,-60)); expr(f); su.rotation_euler=(0,0,.06*t); key(su,f,'rotation_euler'); camera(f,(.15-.25*k,-7.6+.8*k,1.0),(0,0,1.0),32,-3+5*k,.5,11)
elif SHOT=='H':    # it lands behind her; it never touched her
    TE=.62; fl=lambda t:pulse(t,TE,.5); thunder(F,(58,0,-38),1.3,fl=fl); pitch(); turf(F,(0,.5),(3.2,3)); hairup(F); flutter(F,.012); skybolt(F,(7,26,48),(2.9,9.5,0),TE,.095,17,8,.45,hold=.35,light=3e4); rainfall(F); bits([(TE+.02,(2.9,9.5,.1),70,6,(0,0,5),.3)],F,[flat('dirt',(.07,.045,.025),.95)],4,(.02,.09)); lamp((2,-3.5,3),80,1.4,(48,0,34),(.82,.88,1))
    def frame(t,f): k=t/T; h=ss((t-TE)/.16); P,m=stand(t,.05+.16*h,la=(.34,-.24-.06*h,1.16+.16*h),ra=(-.34,-.24-.06*h,1.10+.2*h),look=(-4+24*h,0,10*(1-h)),tor=(4+20*h,0,-8*h)); go((P,m),f); (scared(f,.9,.35) if t<TE else pain(f,.9,.6)); eyes(f,0,0); camera(f,(-.75+.25*k,-3.7+.3*k,1.15),(.35,0,1.35),26,-4+6*k,1.3+3*pulse(t,TE,.3),7)
elif SHOT=='I':    # from above: the danger spreads through the ground
    thunder(F,(20,0,-20),2.4); pitch(trees=False); hairup(F); g_=lambda t:13*ss((t-.10)/1.0); volts(F,1.5,13,(3.4,5.6),(1,1),.5,g_,1.5,2.2,.05); skybolt(F,(7,14,30),(3.4,5.6,0),.10,.07,23,5,.5,hold=1.4,light=1.6e4); ar=[farrow(RED(),1.25) for _ in range(3)]; flutter(F,.01)
    def frame(t,f):
        k=t/T; go(stand(t,.10,la=(.42,-.16,1.05),ra=(-.42,-.16,1.05),look=(0,0,40*sin(t*3)),tor=(6,0,10*sin(t*3)),x=-.9,y=-.6,rz=-150),f); scared(f,.9,.4); eyes(f,0,0); d=np.array((-4.3,-6.2,0)); d/=np.linalg.norm(d); sd=np.array((-d[1],d[0],0))
        for i,o in enumerate(ar): u=1.2+4.9*((t*1.0+i/3)%1); aim_arrow(o,f,np.array((3.4,5.6,.35))+d*u+sd*0,d,.95*ss((t-.45)/.25)*ss(((t*1.0+i/3)%1)*7)*ss((1-((t*1.0+i/3)%1))*7))
        camera(f,(1.4-.5*k,-7.2+.7*k,9.6),(1.0,1.8,0),27,-7+9*k,1.1,11)
elif SHOT=='J':    # low on the grass: it hits close by
    TE=.24; fl=lambda t:pulse(t,TE,.5); thunder(F,(58,0,-38),1.3,fl=fl); pitch(); turf(F,(0,3.6),(3.2,4.0)); hide(HERO); skybolt(F,(3,13,36),(.35,5.2,.02),TE,.060,41,7,.5,hold=.6,light=9e3,j=.13); dm=[flat('dirt',(.07,.045,.025),.95),flat('dirt2',(.035,.055,.015),.95)]; bits([(TE+.02,(.35,5.2,.1),150,5.5,(0,-.6,4.5),.25)],F,dm,4,(.010,.032)); puffs_(TE,(.35,5.2,.1))
    def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,-60)); expr(f); camera(f,(-.35+.2*k,.2+.3*k,.34),(.30,5.2,1.35),22,5-8*k,1.0+4*pulse(t,TE,.3),8)
elif SHOT=='K':    # the current races over to her shoes
    thunder(F,(48,0,-38),1.6); pitch(); hairup(F); volts(F,1.2,11,(0,6.5),(1,1),.3,lambda t:2+10*ss(t/.8),1.1,3.0,.05); C_=[Current([(a0*.3,6.5,.14),(a0*1.0,4.2,.14),(a0*.7+.05*sin(a0*9),2.0,.14),(a0*.14,.05,.14)],F,5,5.0,(1,.45,.03),.016,.42,1.0,t0=-.2) for a0 in(-1,0,1)]; lamp((2,-3.5,3),80,1.4,(48,0,34),(.82,.88,1)); turf(F,(0,-.9),(2.4,.8))
    def frame(t,f): k=t/T; go(stand(t,.03,x=0,y=0,rz=0,look=(20,0,12)),f); scared(f,.9,.4); eyes(f,0,0); [c.set(t,f) for c in C_]; camera(f,(.85-.2*k,-3.6+.3*k,1.25),(.1,1.0,.72),25,-5+7*k,1.3,7)
elif SHOT=='L':    # up one leg, down the other
    thunder(F,(50,0,-34),1.9); pitch(); hairup(F); turf(F,(0,.3),(2.6,1.9)); volts(F,.9,8,(-3.4,.6),(1,1),.3,None,1.0,2.4,.10); P0,m0=stand(0,.02,w=.24,x=0,y=0); q=lambda b,sd,dy=-.15,dx=0:tuple(np.array((m0@P0.get(b+'_'+sd).to_translation())[:])+np.array((dx,dy,0))); hp=q('thigh','r'); PT=[(-3.2,.1,.10),(-1.5,-.05,.12),q('foot','r',-.24),q('calf','r'),(hp[0],hp[1],hp[2]-.05),(0,hp[1]-.02,hp[2]+.14),(-hp[0],hp[1],hp[2]-.05),q('calf','l'),q('foot','l',-.24),(1.3,-.05,.12),(2.6,.1,.10)]
    u=np.linspace(0,1,60); sp=np.array([keys(x,[(i/10,np.array(p)) for i,p in enumerate(PT)]) for x in u]); C_=Current(sp,F,9,2.3,(1,.42,.02),.014,.24,1.15,t0=.05); lamp((1.5,-3.0,2.2),60,1.2,(56,0,28),(.85,.90,1))
    def frame(t,f): k=t/T; go(stand(t,.02,w=.24,la=(.40,-.05,1.06),ra=(-.40,-.05,1.06),look=(28,0,0),tor=(6,0,0)),f); pain(f,.7,.3); eyes(f,0,0); C_.set(t,f); camera(f,(.35-.3*k,-2.75+.25*k,.72),(0,0,.66),31,-4+6*k,1.0,7)
elif SHOT=='M':    # crouch?
    thunder(F,(58,0,-38),1.5); pitch(); turf(F,(0,.4),(2.8,2.4)); hairup(F); flutter(F,.01); rainfall(F); lamp((-1.6,-2.4,2.2),48,1.2,(54,0,-34),(.82,.88,1))
    def frame(t,f): k=t/T; go(duck(t,0,0,10,(-14,0,0),1.2),f); scared(f,.8,.15); eyes(f,0,.15); camera(f,(-.45+.15*k,-2.15+.15*k,.78),(0,-.1,.86),36,4-6*k,1,5)
elif SHOT=='N':    # a team was taught to do it
    day(40,(52,0,-34),3.2); SKYC=(.50,.62,.80); pitch(); turf(F,(0,.2),(4,2.2)); flutter(F,.008); G=[(hero,-.95,-.25,0)]+[(folk(n,KIT[0],(.03,.035,.05)),x,y,i) for i,(n,x,y) in enumerate((('ava.blend',.10,.45),('lily.blend',.95,-.05),('teen.blend',-1.05,1.55)),1)]; co=folk('gus.blend',(.05,.10,.22),(.07,.07,.08))
    def frame(t,f):
        k=t/T
        for g,x,y,i in G: who(g); go(duck(t+i,x,y,-6+4*i,(2,0,4*sin(t+i)),.3),f); expr(f,eye_left_closure=blink(t,.5+.2*i),eye_right_closure=blink(t,.5+.2*i)); eyes(f,0,0)
        who(co); go(stand(t,.0,la=(.34,-.50,1.22+.03*sin(t*5)),ra=(-.24,-.14,.92),look=(12,0,-16),tor=(6,0,-10),x=1.75,y=.75,rz=-48,curl=.25),f); smile(f,.25,.35+.3*sin(t*11)); eyes(f,0,0); who(hero); camera(f,(-.6+.5*k,-4.3+.3*k,1.40),(.18,.3,.95),26,-2+3*k,.8,8)
elif SHOT=='O':    # the forecast office
    world_col((.02,.025,.04),.6); w1=rough('wl',(.035,.045,.065),(.05,.06,.085),1,.9,.1); box((0,3.2,2.6),(9,.1,5.4),w1); cl_=flat('ceil',(.10,.11,.13),.9); box((0,0,3.95),(9,8,.1),cl_); [box((x,y,3.88),(1.2,.5,.04),glow('cpan',(.62,.80,1),1.3)) for x in(-1.6,1.6) for y in(-.6,1.6)]; lamp((0,.4,3.7),90,2.5,(0,0,0),(.70,.85,1)); box((0,0,-.05),(9,8,.1),rough('cp',(.03,.035,.05),(.05,.055,.07),8,1,.3)); dk=flat('dsk',(.11,.10,.095),.45); box((0,2.0,.76),(4.6,.9,.06),dk,None,.01); [box((x,2.0,.37),(.06,.8,.74),dk) for x in(-2.2,2.2)]; bz=flat('bz',(.012,.012,.014),.4)
    def radar(nm,seed,sc=1.3):
        m,t_,n,p=nodes(nm); mp=n.new('ShaderNodeMapping'); t_.links.new(objtex(t_),mp.inputs[0])
        for f in(-1,F+1): mp.inputs['Location'].default_value=(seed*5+.10*f/FPS,seed,.06*f/FPS); mp.inputs['Location'].keyframe_insert('default_value',frame=f)
        t_.links.new(ramp(t_,nse(t_,sc,7,mp.outputs[0],.55),[(.42,(.010,.030,.060)),(.47,(.02,.22,.06)),(.55,(.05,.50,.08)),(.60,(.85,.62,.03)),(.66,(.85,.10,.02)),(.74,(.55,.02,.35))]),p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=1.25; p.inputs['Base Color'].default_value=(0,0,0,1); p.inputs['Roughness'].default_value=.25; return m
    box((0,3.12,2.15),(3.7,.06,1.75),bz,None,.02); box((0,3.08,2.15),(3.5,.03,1.58),radar('rd1',1)); [cyl((-1.5+.6*i,3.055,1.42),(-1.2+.55*i,3.055,2.88),.004,flat('gr',(.5,.55,.6),.5,em=.3)) for i in range(6)]
    for i,x in enumerate((-1.5,0,1.5)): box((x,2.15,1.16),(1.0,.05,.62),bz,None,.01); box((x,2.12,1.16),(.92,.03,.54),radar('rs%d'%i,3+i,2.6)); cyl((x,2.18,.78),(x,2.18,1.0),.03,bz)
    g2=folk('nora.blend',(.30,.08,.12),(.06,.07,.09)); lamp((0,1.9,2.3),55,2,(-70,0,0),(.55,.85,.80)); lamp((-2.6,-2.6,2.6),60,1.4,(52,0,-44),(1,.88,.72)); lamp((2.6,-1,2.6),34,1.2,(52,0,60),(.60,.75,1))
    def frame(t,f): k=t/T; go(stand(t,.0,la=(.30,-.10,.95),ra=(-.16,-.62,1.60+.05*sin(t*3)) if t<9 else None,look=(-4,0,12),tor=(0,0,6),x=.75,y=.75,rz=196,curl=.3),f); expr(f); eyes(f,0,0); who(g2); go(stand(t+1,.0,look=(-4,0,-10),x=-.95,y=.95,rz=166,la=(.16,-.28,1.16),ra=(-.16,-.28,1.14)),f); expr(f); who(hero); camera(f,(-.55+.9*k,-3.5+.5*k,1.55),(0,2,1.62),27,-3+4*k,.7,7)
elif SHOT=='P':    # that advice: crossed out
    day(0,(40,0,-30),1.2); BG.inputs[1].default_value=.35; hide(HERO); box((0,.10,1.5),(6,.1,5),tiles('lk',(.16,.24,.30),(.18,.27,.33),.5,.25,(.30,.32,.33),.4,.2,.010,'x') if 0 else rough('lk',(.17,.24,.29),(.20,.28,.33),1.5,.7,.1)); [box((x,.045,1.5),(.02,.02,5),flat('sm',(.07,.10,.12),.5)) for x in(-1.5,-.5,.5,1.5)]; pp=flat('pp',(.78,.76,.68),.8); bk=flat('bkk',(.02,.02,.022),.7); rd_=glow('rdx',(.85,.02,.01),.9); E=empty('post'); box((0,0,0),(1.25,.012,1.65),pp,E,.002); box((0,-.008,.68),(1.05,.004,.13),flat('yb',(.85,.52,.03),.7),E)
    J=[((.10,.33),.0),]; y=-.012
    def ln(pts,r=.060): tube([(a,y,b) for a,b in pts],r,bk,E,40); [ (bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(a,y,b),segments=16,ring_count=10),bpy.context.object.data.materials.append(bk),setattr(bpy.context.object,'parent',E)) for a,b in pts]
    ln([(-.10,.10),(.17,-.22)],.075); ln([(.17,-.22),(-.20,-.20)],.062); ln([(-.20,-.20),(-.02,-.52)],.055); ln([(-.02,-.52),(-.16,-.53)],.045); ln([(-.10,.10),(-.30,.02),(-.16,.24)],.042); bpy.ops.mesh.primitive_uv_sphere_add(radius=.135,location=(-.17,y,.30),segments=40,ring_count=20); hd=bpy.context.object; hd.scale=(1,.35,1); hd.data.materials.append(bk); hd.parent=E; [setattr(o,'scale',(1,.3,1)) for o in E.children if o.type=='MESH' and len(o.data.vertices)>100 and o is not hd and 0]
    x1,x2=Cable(.055,rd_,30,10),Cable(.055,rd_,30,10); x1.o.parent=E; x2.o.parent=E; lamp((-1.4,-2.2,2.6),55,.8,(54,0,-32),(1,.93,.82)); [box((a*.57,-.01,.77),(.10,.006,.05),flat('tp',(.55,.50,.32),.5),E) for a in(-1,1)]
    def frame(t,f):
        k=t/T; put(stand(0)[0],f,(0,0,-60)); expr(f); E.location=(0,.03,1.5); E.rotation_euler=(0,rad(-2),0); key(E,f,'location','rotation_euler'); a=ss((t-.12)/.20); b=ss((t-.40)/.20)
        for c,u,p0,p1 in((x1,a,(-.52,.52),(.52,-.60)),(x2,b,(.52,.52),(-.52,-.60))): c.set([(p0[0],-.085,p0[1]),(p0[0]+(p1[0]-p0[0])*u,-.085,p0[1]+(p1[1]-p0[1])*u)] if u>.02 else [(0,0,-60),(0,0,-60.01)])
        camera(f,(.35-.25*k,-2.5+.35*k,1.55),(0,0,1.48),36,-4+6*k,.8+2*exp(-abs(t-.30)*9)+2*exp(-abs(t-.58)*9),8)
elif SHOT=='Q':    # crouched, and the ground is live anyway
    TE=.20; fl=lambda t:pulse(t,TE,.5); thunder(F,(58,0,-38),1.3,fl=fl); pitch(); hairup(F); flutter(F,.01); turf(F); skybolt(F,(8,15,40),(2.5,5.0,0),TE,.075,52,8,.5,hold=.5,light=1e4); volts(F,1.5,10,(2.5,5.0),(1,1),.3,lambda t:11*ss((t-TE)/.6),1.1,2.6,.05); lamp((-1.6,-3.4,2.2),56,1.2,(54,0,-34),(.82,.88,1)); C_=[Current([(2.5,5.0,.16),(1.3+.5*a0,2.7,.16),(.1+.15*a0,.35,.16)],F,4,4.2,(1,.30,.02),.016,.42,1.0,t0=TE+.15) for a0 in(-1,1)]
    def frame(t,f): k=t/T; h=ss((t-TE)/.15); go(duck(t,0,0,14,(-8+22*h,0,0),1.2+h),f); (scared(f,.9,.3) if t<TE else pain(f,.9,.5)); eyes(f,0,0); [c.set(t,f) for c in C_]; camera(f,(-.9+.25*k,-3.5+.35*k,1.5),(.55,1.0,.72),27,-5+7*k,1.2+3*pulse(t,TE,.3),7)
elif SHOT=='R':    # lying flat
    thunder(F,(50,0,-38),1.8); pitch(); turf(F,(0,.6),(3.4,2.4),keep=lambda x,y:not(abs(x)<.8 and abs(y)<.45)); flutter(F,.01,('clothes',)); rainfall(F); L_=Leader((-7,40,52),(1,34,14),.13,8,6); lamp((1.8,-2.8,2.6),70,1.3,(50,0,34),(.82,.88,1))
    def frame(t,f): k=t/T; d=ss(t/.35); go(prone(t,0,0,.045+.22*(1-d),62,1,1.2,look=(-4,0,0)),f); pain(f,.6,.2); eyes(f,0,0); L_.set(.4+.6*k); camera(f,(1.0-.25*k,-2.9+.25*k,1.15),(0,0,.42),28,5-8*k,1.2,7)
elif SHOT=='S':    # the whole body is on live ground
    thunder(F,(50,0,-38),1.8); pitch(); turf(F,(0,0),keep=lambda x,y:abs(x)>1.5 or abs(y)>.85); flutter(F,.01,('clothes',)); rd_=veil('hot',(1,.07,.01),.55,2.6); an=np.linspace(0,2*pi,49)[:-1]; ct=mesh('ct',[(.98*np.sign(cos(a))*abs(cos(a))**.55,.02+.40*np.sign(sin(a))*abs(sin(a))**.8,.058) for a in an],[tuple(range(48))],rd_); volts(F,.9,9,(4.4,1.6),(1,1),.3,None,1.0,2.4,.075); C_=[Current([(3.6,y0,z0),(1.6,y0,z0),(.9,y0,z1),(0,y0,z1+.04),(-.9,y0,z1),(-1.9,y0,z0)],F,7,2.6,(1,.42,.02),.014,.30,1.15,t0=.10) for y0,z0,z1 in((-.33,.12,.34),)]; lamp((-1.2,-3.2,2.0),56,1.2,(58,0,-20),(.85,.90,1)); ar=[farrow(RED(),.8) for _ in range(4)]
    def frame(t,f):
        k=t/T; go(prone(t,0,0,.05,90,1,1.6,look=(0,0,0)),f); pain(f,.8,.3); eyes(f,0,0); [c.set(t,f) for c in C_]; q=ss((t-.05)/.3); ct.scale=(q*.98+.02,1,1); key(ct,f,'scale')
        for i,o in enumerate(ar): aim_arrow(o,f,(-.72+.48*i,-.62,-.02+.0),(0,0,1),1e-4)
        camera(f,(.45-.35*k,-3.0+.25*k,.75),(0,0,.36),26,-5+7*k,1,7)
elif SHOT in 'TU': # the tree takes the strike, and it jumps
    TE=.55 if SHOT=='T' else .30; fl=lambda t:pulse(t,TE,.5); thunder(F,(58,0,-30),1.5,fl=fl); pitch(trees=True); BT=tree_at(oak(9,12.5,70000,ls=.095,name='big'),1.35,.5,1.0,.6); sway(BT,F,.5); turf(F,(0,0),(3.2,2.4),keep=lambda x,y:math.hypot(x-1.35,y-.5)>.55); hairup(F,lambda t:.8); flutter(F,.012); rainfall(F,(0,-2,3),(6,2,4))
    lamp((-2.4,-4.6,3),130,1.6,(54,0,-30),(.85,.90,1)); lamp((2.6,-3.6,1.6),50,1.2,(72,0,36),(.85,.90,1))
    if SHOT=='T': skybolt(F,(8,18,44),(1.5,.5,11.0),TE,.11,61,7,.45,hold=.4,light=2.5e4,j=.13)
    else: trk=zig((1.45,.16,6.5),(1.12,.10,1.75),7,.05); tb=tube(trk,.030,glow('tk',BOLT,20),None,160); tb.visible_shadow=False; rx=lambda t:-.05-.28*ss((t-TE)/.14); sf=Bolts([lambda t:None if t<TE else ((1.12,.08,1.72),(rx(t)+.16,-.06,1.36)),lambda t:None if t<TE+.05 else ((1.13,.08,1.45),(rx(t)+.14,-.08,1.10)),lambda t:None if t<TE else ((1.12,.08,1.80),(rx(t)+.05,-.02,1.62))],.007,.055,34,20,BOLT); pl=arclight((.75,-.5,1.7),F,70,.15,2,(TE,9)); ar=farrow(RED(),.9); [ (setattr(tb,'hide_render',f<int(TE*FPS)),tb.keyframe_insert('hide_render',frame=f)) for f in range(-1,F+2)]
    def frame(t,f):
        k=t/T
        if SHOT=='T': go(stand(t,.04,la=(.10,-.30,1.22),ra=(-.10,-.30,1.24),look=(-10-22*ss((t-.35)/.2),0,14),tor=(8,0,0),x=-.05,y=0,rz=10),f); scared(f,.8,.3); eyes(f,0,.3); camera(f,(-1.3+.3*k,-7.4+.5*k,.80),(.7,0,3.35),21,-4+6*k,1.2+4*pulse(t,TE,.3),9)
        else: h=ss((t-TE)/.14); go(stand(t,.04+.10*h,la=(.20+.10*h,-.34,1.25+.18*h),ra=(-.28-.1*h,-.26,1.2+.18*h),look=(8*h,0,-16+60*ss((t-.05)/.2)*(1-h)-14*h),tor=(8+6*h,-10*h,0),x=-.05-.28*h,y=0,rz=8),f); (scared(f,.95,.5) if t<TE else pain(f,.9,.7)); eyes(f,.2,0); sf.set(t,f); aim_arrow(ar,f,(1.02-.12*abs(sin(t*6)),-.55,2.10),(-1,0,-.22),.62*ss((t-TE-.25)/.2)); camera(f,(-.20+.15*k,-3.15+.3*k,1.35),(.42,0,1.42),27,-4+6*k,1.2+3*pulse(t,TE,.3),7)
elif SHOT=='V':    # run
    thunder(F,(58,0,-38),1.5,fl=lambda t:pulse(t,.1,.4)); pitch(); turf(F,(0,-1.0),(3.6,3.2)); hairup(F); flutter(F,.02); rainfall(F); skybolt(F,(-14,58,60),(-8,60,0),.10,.2,71,7,.4,light=5e4); lamp((-2,-5,3),120,1.4,(48,0,-34),(.82,.88,1))
    def frame(t,f): k=t/T; y=1.0-3.9*t; go(run(t,0,y,.045,-3,2.15,17),f); scared(f,.8,.5); eyes(f,0,0); camera(f,(-.7+.2*k,y-2.2-.15*k,.72),(0,y,1.12),25,-5+9*k,2.2,6)
elif SHOT=='W':    # a real building
    thunder(F,(58,0,38),1.5); pitch(trees=True,lights=False); club(1.0,9,0); PB(bpy.data.materials['cgl']).inputs['Emission Strength'].default_value=.75; hairup(F); flutter(F,.02); rainfall(F,(0,3,2)); ga=farrow(GRN(),1.3); lamp((-3,-3,4),240,2,(50,0,-34),(.82,.88,1))
    def frame(t,f): k=t/T; y=.6+3.9*t; go(run(t,.3,y,.045,178,2.1,16),f); scared(f,.6,.4); eyes(f,0,0); aim_arrow(ga,f,(1.0,7.3,4.15-.2*abs(sin(t*6))),(0,0,-1),1.25*ss((t-.1)/.2)); camera(f,(-1.1+.3*k,-3.4+2.0*k,1.35),(.75,8,1.75),23,-3+5*k,1.7,8)
elif SHOT in 'XYZ':# or a car with a metal roof
    TE=.12; thunder(F,(56,0,34),1.5,fl=(lambda t:pulse(t,TE,.5)) if SHOT!='X' else None); pitch(lights=False); box((0,0,.03),(9,14,.05),haze(rough('lot',(.055,.056,.060),(.105,.105,.108),1.3,.75,.3),420,SKYC,.9)); [box((x,0,.058),(.10,5,.004),flat('lw',(.5,.5,.5),.7)) for x in(-1.6,1.6,4.3)]; C=car((.015,.16,.17)); pose(C,-1,(0,0,.055)); pose(C,F+1,(0,0,.055)); rainfall(F,(0,0,2.4))
    if SHOT=='X': hairup(F); flutter(F,.02); ga=farrow(GRN(),.9); lamp((3,-5,4),240,2,(50,0,34),(.82,.88,1)); ROOF=glow('rf',(.04,.62,.16),.0)
    else: inrig(C); C.ws.hide_render=False; lamp((.1,-.2,1.42),7,.35,(0,0,0),(1,.90,.75),C.e); skybolt(F,(5,14,40),(.05,.35,1.60),TE,.065,83,8,.6,hold=9,light=1.2e4,j=.13); bl=(.12,.45,1.0); PS=[[(.05,.35,1.62),(.45,.30,1.60),(.70,.28,1.50),(.90,.28,1.05),(1.0,.30,.70),(.97,-.6,.42),(.95,-1.38,.40),(.96,-1.40,.07),(1.9,-1.9,.08)],[(.05,.35,1.62),(.45,.7,1.60),(.70,1.0,1.48),(.93,1.3,.98),(1.0,1.42,.75),(.97,1.42,.40),(.97,1.42,.07),(1.9,1.7,.08)],[(.05,.35,1.62),(.0,-.2,1.60),(.0,-.5,1.42),(.0,-1.05,1.02),(.05,-1.9,.92),(.35,-2.36,.62),(.5,-2.4,.10),(.6,-3.3,.08)]]; C_=[Current(p,F,7,2.9,bl,.013,.25,1.0,t0=TE+.05) for p in PS]; 0
    arcs=Bolts([(lambda t,i=i:((.93,-1.38+.10*i-.05,.20),(1.02+.06*i,-1.40+.18*i-.09,.06))) for i in range(3)],.005,.18,16,20,BOLT) if SHOT=='Z' else None
    def frame(t,f):
        k=t/T
        if SHOT=='X': u=min(t,1.12); x=3.55-2.05*u; go(run(t,x,-.35+.2*u,.07,-92,1.95*(1),14) if t<1.12 else stand(t,.05,x=1.24,y=-.12,rz=-92,la=(.16,-.45,1.0),ra=(-.16,-.38,1.0)),f); scared(f,.5,.3); eyes(f,0,0); aim_arrow(ga,f,(0,.35,2.55-.15*abs(sin(t*5))),(0,0,-1),1.05*ss((t-.25)/.25)); camera(f,(4.3-.3*k,-5.4+.4*k,1.45),(.55,0,1.05),25,-3+5*k,1.4,8)
        else:
            go(sit(t,la=(.47,-.05,.72),ra=(.30,-.05,.72),look=(-4,0,18*sin(t*2)),tor=(0,0,0)),f); scared(f,.55,.15); eyes(f,0,.1); [c.set(t,f) for c in C_]
            if arcs: arcs.set(t,f); camera(f,(2.9-.2*k,-3.3+.2*k,.42),(.85,-1.25,.42),33,5-7*k,1.0,6)
            else: camera(f,(4.1-.35*k,-4.8+.4*k,1.55),(.25,-.1,1.30),24,-4+6*k,1.1+3*pulse(t,TE,.3),8)
elif SHOT in 'abcd':# 1975, a granite dome in California
    TE=.34; B2=folk('bro2.blend',(.50,.13,.06),(.10,.14,.24)); H2=(.035,.022,.015); thunder(F,(50,0,-36),2.6 if SHOT!='c' else 1.6,low=(.55,.57,.62),mid=(.30,.34,.41),top=(.10,.12,.16),k=1.0 if SHOT!='c' else .8,fl=(lambda t:pulse(t,TE,.5)) if SHOT=='c' else None,warm=(1,.93,.82),seed=2); dome(); flutter(F,.010)
    if SHOT in 'ab': hairup(F,(lambda t:.25+.75*ss((t-1.2)/1.0)) if SHOT=='a' else (lambda t:1),n=1100,L=(.09,.19)); hairup(F,(lambda t:.25+.75*ss((t-1.4)/1.0)) if SHOT=='a' else (lambda t:1),B2,1100,(.09,.18),H2,5)
    if SHOT=='b':
        FM=empty('fm'); fm_=flat('wb',(.80,.79,.74),.6,em=.35); W_,H_=.300,.36; [box(p,d,fm_,FM) for p,d in(((0,0,.215),(.42,.004,.07)),((0,0,-.235),(.42,.004,.11)),((-.185,0,0),(.05,.004,.40)),((.185,0,0),(.05,.004,.40)))]; FM.rotation_mode='QUATERNION'; lamp((0,-3,2.1),70,1.2,(72,0,0),(.9,.93,1))
    if SHOT=='c': skybolt(F,(-5,14,38),(.1,1.2,.0),TE,.10,91,10,.5,hold=.45,light=2.4e4); spk([(TE+.01*i,(.1,1.2,.1),26,5,(0,-.5,3),.1) for i in range(5)],F,(.006,.022))
    if SHOT=='d':
        bm_=bpy.data.materials['granite']; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=1,location=(0,.20,.02)); o=bpy.context.object; [setattr(v,'co',v.co*(1+.16*noise.noise(v.co*1.7)+.03*noise.noise(v.co*7))) for v in o.data.vertices]; o.scale=(1.05,.50,.36); o.data.materials.append(bm_); bpy.ops.object.shade_smooth()
    zz=lambda x,y:dz(x,y)+.03
    def frame(t,f):
        k=t/T
        if SHOT=='a':
            for g,x,ph in((hero,-.42,0),(B2,.40,1.4)): who(g); go(stand(t+ph,.03,la=(.34,-.16,1.0) if ph else (.66,-.02,1.42),ra=(-.66,-.02,1.42) if ph else (-.34,-.16,1.0),look=(-4,0,(26 if x<0 else -26)*ss((t-1.3)/.5)),x=x,y=0,rz=-6*x),f) if 0 else None; P,m=stand(t+ph,.03,la=(.33,-.14,.92+.5*ss((t-1.6-ph*.2)/.5)) ,ra=(-.33,-.14,.92),look=(-4,0,(30 if x<0 else -30)*ss((t-1.3)/.5)),x=x,y=0,rz=-10*x); go((P,M.Translation((0,0,zz(x,0)))@m),f); smile(f,.3+.6*ss((t-1.6)/.4),.4*ss((t-1.7)/.3),blink(t,.8+ph*.2)); eyes(f,0,0)
            who(hero); camera(f,(2.6-2.0*k,-6.8+2.1*k,1.25),(0,0,1.30),26,-3+4*k,.9,9)
        elif SHOT=='b':
            for g,x,ph in((hero,-.27,0),(B2,.27,1.3)): who(g); P,m=stand(t+ph,.02+.015*abs(sin(t*6+ph)),la=(.20,-.18,1.34+.05*sin(t*5)) if ph else (.30,-.10,.92),ra=(-.30,-.10,.92) if ph else (-.20,-.18,1.34+.05*sin(t*5)),look=(-3+3*sin(t*6+ph),0,(-8 if x<0 else 8)*(1-ss((t-1.3)/.3))*-1),tor=(0,3*sin(t*3+ph),0),x=x,y=0,rz=0); go((P,M.Translation((0,0,zz(x,0)))@m),f); smile(f,.95,.55+.25*sin(t*9+ph),blink(t,.6+ph*.4)); eyes(f,0,.05)
            who(hero); q=ss((t-1.42)/.16); cp=V((0,-1.95+.15*k,1.50)); camera(f,cp,(0,0,1.46),38,0,.5*(1-q),6); dd=(V((0,0,1.46))-cp).normalized(); FM.location=cp+dd*.475; FM.rotation_quaternion=Q((0,0,1),0); FM.scale=(max(.001,q)*(1.36-.36*q),)*3; key(FM,f,'location','scale','rotation_quaternion'); s.view_settings.exposure=-.12+1.5*exp(-max(0,t-1.42)/.12)*(t>=1.40)
        elif SHOT=='c':
            for g,x,ph in((hero,-.75,0),(B2,.85,1.3)): who(g); h=ss((t-TE)/.18); P,m=crouch(t,x-.25*h*(1 if x<0 else -1)*-1,-.5*h,zz(x,0),18*x,la=(.20,-.30,1.25),ra=(-.20,-.30,1.25),look=(16,0,0),tor=(26,0,0),j=1.3) if t>=TE else stand(t+ph,.02,look=(-20*ss(t/.25),0,0),x=x,y=0); go((P,m if t>=TE else M.Translation((0,0,zz(x,0)))@m),f); pain(f,.8*h,.4*h) if t>=TE else scared(f,.6,.3); eyes(f,0,0)
            who(hero); camera(f,(3.0-.5*k,-9.2+.7*k,.9),(0,.4,3.3),23,-5+8*k,1.2+4*pulse(t,TE,.35),10)
        else:
            for g,x,ph in((hero,-.34,0),(B2,.34,1.3)):
                who(g); br=.012*sin(t*6+ph); H=TOP/1.62; zq=zz(x,0); P=body((-22,0,0),(18,0,0),(-10+6*sin(t*2+ph),0,(24 if x<0 else -24)*ss((t-.15)/.4)),(.26,-.50,.98) if ph else (.50,-.14,1.22),(-.50,-.14,1.22) if ph else (-.26,-.50,.98),(.15,-.62,.56),(-.15,-.66,.56),curl=.3,kn=[(.3,-2.2,2.6),(-.3,-2.2,2.6)],toes=[(.1,-1,.10),(-.1,-1,.10)]); go((P,M.Translation((x,0,zq-.50+br))),f); smile(f,.45*ss((t-.5)/.3),.25,blink(t,.35+ph*.2)); eyes(f,0,0)
            who(hero); camera(f,(.5-.3*k,-3.0+.25*k,.95),(0,-.1,.55),30,3-5*k,.9,6)
elif SHOT=='e':    # before any of it: she looks at the sky
    thunder(F,(50,0,-38),3.6,low=(.80,.80,.78),mid=(.36,.41,.50),top=(.14,.17,.23),k=1.05,warm=(1,.95,.86),seed=5); pitch(); turf(F); flutter(F,.010); bm=flat('bw',(.75,.75,.75),.35); BL=bpy.ops.mesh.primitive_uv_sphere_add(radius=.11,location=(.34,-.30,.155),segments=40,ring_count=24); bo=bpy.context.object; bo.data.materials.append(bm); bpy.ops.object.shade_smooth()
    def frame(t,f): k=t/T; q=ss((t-.20)/.35); go(stand(t,.0,la=(.30,-.10,.90),ra=(-.06-.16*(1-q),-.12-.16*q,.90+.66*q),look=(-16*q,0,150*0-26*q),tor=(0,0,-8*q),rz=-16,curl=.2),f); expr(f,mouth_open=.15*q,eyebrows_left_up=.5*q,eyebrows_right_up=.5*q); eyes(f,-.2*q,.2*q); camera(f,(.9-.2*k,-2.7+.2*k,1.25),(0,.1,1.30),28,-3+5*k,.9,7)
elif SHOT=='f':    # inside, looking out at the storm
    fl=lambda t:pulse(t,.95,.5); thunder(F,(58,0,-38),1.5,fl=fl); pitch(); skybolt(F,(-6,52,58),(4,48,0),.95,.22,97,8,.5,light=8e4); rainfall(F,(0,4,2),(5,2,3)); iw=rough('iw',(.30,.24,.18),(.38,.31,.24),1.5,.9,.15); wh=flat('iwh',(.62,.60,.55),.5); [box(p,d,iw) for p,d in(((0,1.6,3.9),(9,.14,3.0)),((0,1.6,.27),(9,.14,1.1)),((-2.6,1.6,1.6),(2.7,.14,1.6)),((2.6,1.6,1.6),(2.7,.14,1.6)))]; [box(p,d,wh,None,.008) for p,d in(((0,1.53,2.40),(2.74,.19,.13)),((0,1.50,.86),(2.7,.24,.08)),((-1.25,1.54,1.62),(.09,.16,1.6)),((1.25,1.54,1.62),(.09,.16,1.6)),((0,1.57,1.62),(.05,.07,1.5)))]; box((0,-.6,-.03),(9,4.2,.1),rough('fl',(.26,.16,.09),(.38,.25,.15),4,.5,.2)); lamp((0,-.3,3.2),70,1.6,(0,0,0),(1,.84,.62)); lamp((-1.6,-1.6,2.6),48,.9,(50,0,-40),(1,.80,.55)); lamp((1.6,.2,2.5),22,.7,(20,0,40),(1,.80,.55)); g2=folk('ava.blend',KIT[0],(.03,.035,.05))
    def frame(t,f): k=t/T; go(stand(t,.0,la=(.12,-.28,1.20),ra=(-.12,-.28,1.18),look=(-3,0,-14),x=.38,y=.45,rz=196,curl=.5),f); expr(f); eyes(f,0,0); who(g2); go(stand(t+1,.0,look=(-4,0,16),x=-.42,y=.55,rz=172),f); expr(f); who(hero); camera(f,(-.12+.25*k,-2.15+.3*k,1.45),(0,1.4,1.52),28,-2+3*k,.7,7)
elif SHOT in 'gh': # here it comes: crouch, or run?
    thunder(F,(58,0,-38),1.3,fl=(lambda t:.5*pulse(t,.2,.5)) if SHOT=='g' else None); pitch(); turf(F,(0,.5),(3.4,2.8)); hairup(F); flutter(F,.014); rainfall(F); lamp((1.8,-3,2.8),70,1.3,(50,0,34),(.82,.88,1))
    if SHOT=='g': skybolt(F,(13,62,95),(8,56,0),.2,.24,104,8,.5,light=6e4,j=.10); L_=Leader((-9,34,80),(-.6,8,11),.10,106,7,11,.045)
    else: L_=Leader((1.5,9,26),(.05,.35,2.35),.022,111,6,14,.09); up=Bolts([lambda t:((0,0,1.78),(.02,.1,1.9+.35*ss(t/1.4)))],.004,.05,20,12,(.55,.50,1.0))
    def frame(t,f):
        k=t/T
        if SHOT=='g': go(stand(t,.05,la=(.36,-.16,1.10),ra=(-.36,-.16,1.08),look=(-8,0,30*sin(t*3)),tor=(4,0,10*sin(t*3)),rz=170),f); expr(f); eyes(f,0,0); L_.set(.3+.7*k); camera(f,(.7-.2*k,-4.6+.4*k,1.0),(.1,0,2.2),22,-5+7*k,1.2,8)
        else: q=ss((t-.62)/.3); d=.30*ss(t/.35)*(1-q); go(stand(t,.03+d,la=(.30,-.24,1.18),ra=(-.30,-.24,1.14),look=(-8,0,-6),tor=(4+14*d/.3,0,-10*q)),f); scared(f,.98,.5+.15*sin(t*7),blink(t,.5)); eyes(f,-.05,.12); L_.set(.35+.63*k); up.set(t,f); camera(f,(-.15+.1*k,-2.05+.25*k,1.18),(0,.1,1.72-.10*(d/.3)),25,-4+6*k,1.4,6)
s.cycles.transparent_max_bounces=32
for f in range(-1,F+2): frame(f/FPS,f)
after(); render(F,(lambda t,f:(per(t,f),frame(t,f))) if SHOT in 'DEKLQSUYZgh' else per)   # threads and arcs are bare meshes, not keyed: redraw them for every rendered frame
