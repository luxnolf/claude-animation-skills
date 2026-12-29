"""Tornado on the highway: bridge or ditch, 30 shots.  python tornado.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
ST=dict(A=0,B=1.28,C=2.46,D=3.6,E=5.1,F=6.62,G=8.96,H=11.1,I=13.3,J=15.18,K=16.8,L=18.7,M=21.84,N=24.92,O=26.6,P=28.86,Q=30.7,R=31.9,S=32.94,T=35.66,U=38.06,V=40.22,W=42.84,X=45.26,Y=47.42,Z=50.7,a=51.93,b=53.74,c=54.62,d=55.82,end=57.4)
_k=list(ST); FRAMES={k:round(ST[_k[i+1]]*30)-round(ST[k]*30) for i,k in enumerate(_k[:-1])}
SHOT=sys.argv[1]; BLEND='teen.blend' if SHOT in 'WYZab' else 'marcus.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'air.py')).read()); exec(open(os.path.join(HERE,'carstage.py')).read()); exec(open(os.path.join(HERE,'stormstage.py')).read()); F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; after=lambda:None
dress((.05,.22,.24),(.13,.095,.055)) if BLEND=='marcus.blend' else None; bpy.data.objects['shoes'].data.materials[0]=flat('shoe',(.030,.026,.024),.6); BLUE=(.05,.14,.42)
RC=lambda:glow('redf',(.95,.02,.01),1.7)
def rear(x=0,y=0,z=0,yaw=0): return M.Translation((x,y,z))@M.Rotation(rad(yaw),4,'Z')
def wheels(C,f,a):
    for w in C.wheels: w.rotation_euler=(a,0,0); key(w,f,'rotation_euler')
def cabin(e=1): C.ws.hide_render=True; lamp((.25,-.75,1.40),9*e,.35,(54,0,12),(1,.94,.84)); lamp((-.55,-.3,1.38),4*e,.35,(35,-30,0),(.75,.90,.85)); PB(bpy.data.materials['scr']).inputs['Emission Strength'].default_value=.03; PB(bpy.data.materials['scr']).inputs['Base Color'].default_value=(.01,.012,.015,1); PB(bpy.data.materials['dial']).inputs['Emission Strength'].default_value=.15
def folk(name,top,legs): g=guest(name); who(g); (recolor([o for o in g.children if o.name.split('.')[0]=='clothes'][0],top,legs) if top else None); who(hero); return g
if SHOT=='A':      # right behind the car
    storm((56,0,-24)); land(); twister(F,(-7,62),6,34,3.2,(0,-9),lean=(10,5),H=84); C=car(BLUE); inrig(C); belt(C); cabin(.6); C.ws.hide_render=False; grass(F,(-10,-6),(4,9),wind=(.4,.8),keep=lambda x,y:x<-6.2); blow(F,(0,4,2.4),(6,14,2.4),(3,-22,.6),46,'blbs',2); dustwind(F,(0,12,.3),(8,10,1.6),(4,-20,0),12)
    def frame(t,f): k=t/T; go(sit(t,tor=(2,0,0),look=(0,0,5*sin(t*4))),f); scared(f,.9,.45); eyes(f,0,.1); pose(C,f,(-1.9+.10*sin(t*4),-1.5*t,.015*sin(t*21)),.4*sin(t*17),.5*sin(t*13),1.0*sin(t*3)); wheels(C,f,-t*40); camera(f,(-.2-.3*k,-7.6-1.5*t+.5*k,.95),(-1.5,-1.5*t,2.55),21,-4+5*k,2.2,9)
elif SHOT=='B':    # in the mirror-side of his face: it fills the rear window
    storm((56,0,-24)); land(ditch=False,bridge=False); twister(F,(5,40),6,30,3.2,(0,-7),lean=(6,4),H=70); C=car(BLUE); inrig(C); belt(C); cabin(1.2); blow(F,(0,12,1.6),(5,8,1.6),(3,-14,.4),22,'lb',3)
    for o in bpy.data.objects:   # no lamp glare in the eyes this close
        if o.type=='LIGHT' and o.data.type=='AREA': o.visible_glossy=False
    def frame(t,f): k=t/T; q=ss(t/.3); go(sit(t,la=(.555,-.29,.97),ra=(.205,-.29,.97),tor=(3,0,0),look=(-6*q,0,-24*q+10*ss((t-.75)/.25))),f); scared(f,.95,.35+.3*q,blink(t,.62)); eyes(f,-.12*q,.05*q); pose(C,f,(0,0,.008*sin(t*23)),.3*sin(t*17),.4*sin(t*13),0); camera(f,(.06+.05*k,-.80,1.20),(.33,.10,1.09),26,-4+6*k,1.6,5)
elif SHOT=='C':    # bridge
    storm(); land(); overpass(); twister(F,(6,95),8,44,2.6,(0,-5)); C=car(BLUE); blow(F,(0,2,2.6),(10,12,2.6),(5,-14,.5),30,'lbl',4); grass(F,(9.5,-15),(4,4),wind=(.5,-.8))
    def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,-60)); pose(C,f,(-2.0,-9.0,0),0,.6*sin(t*14),4); camera(f,(4.6-.6*k,-23+2.2*k,1.7),(.8,0,5.3),21,-3+5*k,1.6,9); expr(f)
elif SHOT=='D':    # ditch
    storm((52,0,38),3.4); land(bridge=False); twister(F,(-22,88),8,44,2.6,(0,-5)); C=car(BLUE); grass(F,(10.2,-3),(3.6,6.5),wind=(.6,-.8),h=.30); blow(F,(8,0,1.8),(8,10,1.8),(6,-12,.5),26,'lbl',5); hero.parent=None
    def frame(t,f): k=t/T; pose(C,f,(2.2,1.5,0),0,.6*sin(t*14),-6); P,m=stand(t,.05,la=(.42,-.22,1.02),ra=(-.40,-.20,.98),look=(12,0,-34+58*ss((t-.35)/.5)),tor=(10,0,0),x=6.6,y=-1.6,rz=44); go((P,m),f); scared(f,.85,.4,blink(t,.8)); eyes(f,0,-.1); camera(f,(11.9-.3*k,-6.4+.9*k,.95-.12*k),(7.75,0,.72),25,4-6*k,1.4,6)
elif SHOT=='E':    # he runs up the slab
    storm(); land(); overpass(); twister(F,(-16,95),8,44,2.6,(2,-5)); under(700,1.5,2.6); blow(F,(6,0,2.4),(8,8,2.4),(9,-9,.6),24,'lbl',6); hero.parent=None; flutter(F,.02)
    def frame(t,f): k=t/T; x=5.6+3.3*t; z=hgt(x,0)+.03; P,m=run(t,x,-1.6,z,90,1.9,24); go((P,m),f); scared(f,.8,.5); eyes(f,0,0); camera(f,(1.9+1.6*k,-3.6+.6*k,1.35+.7*k),(x+.5,-1.3,z+1.0),24,5-7*k,2,8)
elif SHOT=='F':    # tucked under the beams, and it is coming
    storm(); land(); overpass(); twister(F,(-34,70),9,46,2.8,(4,-6)); blow(F,(5,3,3.4),(6,6,1.8),(12,-6,1),30,'lb',7); hero.parent=None; flutter(F,.025); under(620,6.4,3.5,-2.6); dustwind(F,(6,2,2),(6,5,2),(11,-5,0),8,2.4)
    def frame(t,f): k=t/T; P,m=crouch(t,11.3,-.4,hgt(11.3,0)+.03,-84,la=(.32,-.30,.92),ra=(-.34,-.22,1.02),look=(-4,0,18*sin(t*1.8)),tor=(20,0,0),j=1.4); go((P,m),f); scared(f,1,.4+.25*nz(t,5,1),blink(t,.7,1.7)); eyes(f,.15*sin(t*2),.05); camera(f,(8.75+.25*k,-2.1+.25*k,3.45),(11.05,-.38,3.72),40,-5+8*k,1.6,4)
elif SHOT in 'GH': # higher up, stronger wind
    storm(); land(); overpass(); twister(F,(-30,90),9,46,2.8,(3,-5)); hero.parent=None; red=RC(); A_=[arrow(red,.9) for _ in range(5)]; flutter(F,.025); under(750,2.0,2.8,-3.5); blow(F,(2,-1,2.6),(9,4,2.6),(14,-2,.6),30,'lbl',8); hgts=(.35,1.15,1.95,2.75,3.45)
    if SHOT=='G': up=arrow(glow('upy',(1,.55,.03),1.8),.8)
    def frame(t,f):
        k=t/T
        if SHOT=='G': x=8.0+3.2*ss(t/1.25); z=hgt(x,0)+.03; P,m=run(t,x,-2.4,z,90,1.7*(1 if t<1.25 else .0)+.0001,26,k=1-.9*ss((t-1.0)/.3)) if t<1.2 else crouch(t,11.2,-2.4,hgt(11.2,0)+.03,64,look=(-10,0,-30),la=(.36,-.24,1.0),ra=(-.34,-.26,.94)); go((P,m),f); aim_arrow(up,f,(8.9,-6.8,.15),(0,0,1),(3.6*ss((t-.75)/.6)+1e-4))
        else: P,m=crouch(t,11.2,-2.4,hgt(11.2,0)+.03,-88,look=(-6,0,10*sin(t*3)),la=(.12,-.30,1.36),ra=(-.14,-.30,1.40),tor=(14+5*sin(t*7),0,0),j=2); go((P,m),f)
        scared(f,.95,.5); eyes(f,0,0)
        for i,o in enumerate(A_): aim_arrow(o,f,(7.5-.42*i+.12*sin(t*9+i),-6.8,hgts[i]),(1,0,0),(.55+.62*i)*ss((t-.10-.16*i)/.22)*(1 if SHOT=='H' else 0))
        camera(f,(7.2+.5*k,-14.6+.9*k,2.5),(9.7 if SHOT=='G' else 9.2,-1,2.55),36,-3+5*k,1.4,9)
elif SHOT=='I':    # it takes a barn apart
    storm((56,0,-20)); land(bridge=False,ditch=False,road=False); twister(F,(9,34),7,34,3.4,(-4,-5),H=74,lean=(8,6),deb=60); wd_=boardmats(); R=random.Random(2); PC=[]
    for sx in(-1,1):
        for sy in range(7):
            for z in range(5): PC.append((box((0,0,0),(.09,1.0,.72),wd_[3],None),(sx*3.1,-3+sy*1.0,.4+z*.74)))
    for sy in(-1,1):
        for q in range(6):
            for z in range(5): PC.append((box((0,0,0),(1.02,.09,.72),wd_[3],None),(-2.55+q*1.02,sy*3.5,.4+z*.74)))
    for sx in(-1,1):
        for sy in range(7):
            for q in range(4): o=box((0,0,0),(1.0,1.02,.07),wd_[1 if (q+sy)%3 else 2],None); PC.append((o,(sx*(.45+q*.86),-3+sy*1.02,5.75-.52*q)))
    B0=[(o,V(p),R.uniform(-.15,.95)-.16*p[2]+.05*abs(p[0]),V((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1))).normalized(),R.uniform(3,9),R.uniform(.7,1.3)) for o,p in PC]; [setattr(o,'rotation_mode','QUATERNION') for o,*_ in B0]; dustwind(F,(0,2,.4),(9,8,2),(10,5,0),12,3.4)
    def frame(t,f):
        k=t/T; put(stand(0)[0],f,(0,0,-60)); expr(f)
        for o,p,t0,ax,wr,g in B0:
            u=max(0,t-t0); roof=p.z>4 and abs(p.x)<3.5; base=Q((0,1,0),rad(31)*(1 if p.x>0 else -1)) if roof and o.data.vertices[0].co.z>-.05 else Q(); an=u*3.0; d=V((3.2*u*u*g*cos(an)+2*u,5.5*u*u*g,7.0*u*u*g+1.2*u)); o.location=p+V((-2,0,0))+d+V((0,0,.03*sin(t*30+p.x*5))); o.rotation_quaternion=Q(ax,wr*u)@base; key(o,f,'location','rotation_quaternion')
        camera(f,(3.4-.6*k,-15.5+1.2*k,1.3),(-.6,1,5.0),21,5-8*k,2.4,9)
elif SHOT=='J':    # from up there: all of it, at you
    storm(); land(); overpass(); twister(F,(-46,20),10,46,3.4,(9,-2),lean=(6,8)); hero.parent=None; under(280,-2,3.0,0); lamp((10.6,-.4,4.35),60,1.0,(0,84,0),(.97,1,.90)); blow(F,(2.5,-.4,3.6),(9,2.6,1.6),(24,-1,.4),70,'bbsl',9,1.0,9); blow(F,(4,-.4,3.5),(7,1.1,.7),(20,-.5,.3),14,'b',19,1.3,8); dustwind(F,(0,0,2),(10,4,2.4),(18,0,0),10,3)
    def frame(t,f): k=t/T; put(stand(0)[0],f,(0,0,-60)); expr(f); camera(f,(11.6,-.5+.3*k,3.95+.05*sin(t*13)),(0,.6,3.1-.5*k),17,-6+11*k,5,6)
elif SHOT=='K':    # from above: it slides past
    storm((40,0,-20),3.4); land(); overpass(); twister(F,(-34,40),8,20,3.0,(5,-24),H=36,lean=(4,2),ceil=False,dustn=30); C=car(BLUE); red=RC(); A_=[arrow(red,2.2) for _ in range(6)]; blow(F,(0,0,7),(22,22,4),(16,-14,1),40,'bsl',5,2)
    def frame(t,f):
        k=t/T; put(stand(0)[0],f,(0,0,-60)); expr(f); pose(C,f,(2.4,-10,0),0,0,3); c=V((-34+5*t,40-24*t,0))
        for i,o in enumerate(A_): a=t*2.4+i*2*pi/6; r=17; p=c+V((r*cos(a),r*sin(a),9)); aim_arrow(o,f,p,(-sin(a),cos(a),0),1.9*ss((t-.05*i)/.25))
        camera(f,(24-2*k,-42+3*k,54),(-9+4*k,8-9*k,0),25,-6+9*k,1.8,11)
elif SHOT=='L':    # and the wind turns round
    storm(); land(); overpass(); hero.parent=None; red=RC(); A_=[arrow(red,.62) for _ in range(4)]; flutter(F,.03); TF=1.02; under(420,6.4,3.4,-2.8); twister(F,(-30,46),9,46,3.0,(9,-30))
    b0=[blow(F,(8,-1,3.4),(7,3.0,1.6),(17,-2,.4),34,'lbl',8)]; n0=len(bpy.data.objects); 
    objs=[o for o in bpy.data.objects if o.name.startswith('box') and o.animation_data and o.rotation_mode=='QUATERNION']; blow(F,(8,-1,3.4),(7,3.0,1.6),(-19,-3,.4),34,'lbl',18); objs2=[o for o in bpy.data.objects if o.name.startswith('box') and o.animation_data and o.rotation_mode=='QUATERNION' and o not in objs]
    for L_,a,b in((objs,False,True),(objs2,True,False)):
        for o in L_: o.hide_render=a; o.keyframe_insert('hide_render',frame=-1); o.hide_render=b; o.keyframe_insert('hide_render',frame=int((TF+.1)*FPS)); [setattr(q,'interpolation','CONSTANT') for c in curves(o) if c.data_path=='hide_render' for q in c.keyframe_points]
    def frame(t,f):
        k=t/T; w=1-2*ss((t-TF)/.28); sl=.95*ss((t-1.35)/1.2); x=11.3-sl; P,m=crouch(t,x,-1.0,hgt(x,0)+.03,-30,la=(.34+.10*w,-.18,1.30+.16*sin(t*8)*.3),ra=(-.40,-.26,1.02),look=(-4,0,-46*w),tor=(12,14*w+4*sin(t*9),10*w),j=2.4); go((P,m),f); (scared(f,1,.6) if t<TF or t>TF+.7 else pain(f,.8,.5)); eyes(f,.2*w,0)
        for i,o in enumerate(A_): s_=1 if t<TF+.14 else -1; g=ss((t-.1-.06*i)/.2) if s_>0 else ss((t-TF-.2-.06*i)/.2); g*=1-ss((t-TF+.02)/.12) if s_>0 else 1; aim_arrow(o,f,((9.0 if s_>0 else 12.3-.35*i)+.14*sin(t*11+i)*s_-(.0),-2.4,2.75+.42*i),(s_,0,0),1.55*g)
        camera(f,(9.3+.5*k,-6.6+.7*k,3.35),(10.9-.4*k,-.8,3.45),35,-5+9*k,2+1.5*(t>TF),6)
elif SHOT=='M':    # May 1999: people under the bridges
    storm((58,0,28),1.7,(.52,.47,.36),(.085,.095,.10)); land(ditch=False); overpass(); twister(F,(-22,150),17,62,2.0,(2,-7),dark=.75,lean=(12,6)); CS=[car(c_,False) for c_ in((.30,.31,.33),(.36,.05,.04),(.52,.52,.50),(.06,.13,.09))]; [pose(q,0,p,0,0,w_) for q,p,w_ in zip(CS,((-2.2,-7.5,0),(-2.4,-1.2,0),(-4.6,6.2,0),(2.4,-4.6,0)),(4,-3,8,176))]; hero.parent=None; blow(F,(0,0,2.6),(12,12,2.6),(6,-12,.5),26,'ll',4); under(800,1.5,3.0,-3)
    G=[(hero,(9.2,-3.4),-70,1),(folk('betty.blend',(.30,.07,.10),(.08,.08,.10)),(9.8,-2.3),-84,2),(folk('friend.blend',(.22,.21,.18),(.06,.07,.10)),(10.4,-3.9),-60,3),(folk('hero2.blend',(.12,.20,.10),(.10,.09,.07)),(10.6,-1.2),-95,4)]
    def frame(t,f):
        k=t/T
        for g,(x,y),rz,i in G: who(g); go(crouch(t+i,x,y,hgt(x,0)+.03,rz,la=(.12,-.30,1.30),ra=(-.14,-.28,1.34),look=(6,0,16*sin(t*1.5+i)),tor=(26,0,0),j=1),f); scared(f,.8,.3); eyes(f,0,0)
        who(hero); camera(f,(2.2+.9*k,-12.8+1.5*k,1.7),(8.0,-1,3.1),24,-3+5*k,1.2,9)
elif SHOT=='N':    # afterwards: only the empty bridge
    storm((52,0,-40),2.6,(.62,.60,.50),(.20,.24,.26)); land(ditch=False); overpass(); hide(HERO); R=random.Random(5); M_=boardmats(); C=car((.30,.31,.33),False); pose(C,0,(-3.4,-4.5,.02),0,0,38); grass(F,(9,-13),(3,3),wind=(.3,-.3)); [setattr(box((R.uniform(-9,10),R.uniform(-13,3),0),(R.uniform(.4,2.2),R.uniform(.10,.5),.05),M_[i%4],None),'rotation_euler',(R.uniform(-.2,.2),R.uniform(-.2,.2),R.uniform(0,6))) for i in range(90)]
    for o in bpy.data.objects:
        if o.name.startswith('box') and abs(o.location.z)<1e-6 and o.location.x>7: o.location.z=hgt(o.location.x,o.location.y,True,False)+.06; o.rotation_euler.y=-rad(33)
    blow(F,(0,-6,2.4),(8,6,2),(1.2,-1.5,-.5),26,'l',3)
    def frame(t,f): k=t/T; camera(f,(1.5+.9*k,-15.0+1.4*k,1.25),(5.6,-1,3.2),22,2-4*k,.8,9)
elif SHOT in 'OP': # a solid building
    storm((56,0,-28)); land(bridge=False,ditch=False); twister(F,(26,150),9,50,2.4,(-2,-6)); br_=tiles('brk2',(.24,.075,.045),(.30,.105,.065),.24,.08,(.30,.28,.25),.9,.5,.010,'w'); cn=rough('cn2',(.34,.33,.31),(.48,.47,.44),1,.9,.3); gl=flat('gl2',(.03,.045,.05),.06,coat=1); wn=glow('wn2',(1,.80,.50),1.8); X0=9.5
    box((X0+7,4,2.6),(14,22,5.2),br_); box((X0+7,4,5.35),(14.5,22.5,.35),cn); box((X0-.02,4,.25),(.12,22,.5),cn); [ (box((X0-.03,y,2.5),(.10,2.0,1.5),cn),box((X0-.07,y,2.5),(.08,1.7,1.25),gl)) for y in(-4.5,-1.2,8.2,11.6)]; box((X0-.05,3.6,1.45),(.14,3.0,2.9),cn); box((X0-.10,3.6,1.30),(.10,2.5,2.55),wn if SHOT=='P' else gl); box((X0-1.1,3.6,3.05),(2.3,3.6,.18),cn); [cyl((X0-2.0,3.6+q,0),(X0-2.0,3.6+q,3.0),.07,flat('pst',(.6,.6,.6),.4,.7)) for q in(-1.6,1.6)]; box((7.4,4,.02),(4.4,26,.05),haze(rough('lot',(.10,.10,.10),(.17,.17,.165),1.3,.9,.3),420,AIRC,1)); C=car(BLUE); blow(F,(3,2,2.4),(9,10,2.4),(5,-9,.4),26,'lbl',4); hero.parent=None
    if SHOT=='P': gs_=[(folk('betty.blend',(.30,.07,.10),(.08,.08,.10)),-1.4,1.7),(folk('friend.blend',(.22,.21,.18),(.06,.07,.10)),-2.9,.6)]; lamp((X0-1.2,3.6,2.8),120,1.2,(0,0,0),(1,.88,.66))
    def frame(t,f):
        k=t/T
        if SHOT=='O': put(stand(0)[0],f,(0,0,-60)); expr(f); u=t/T; d=18*(1-(1-u)**2.0); pose(C,f,(-1.9+5.4*ss((u-.25)/.6),19-d,.01*sin(t*20)),1.2*ss((u-.7)/.2),1.5*sin(u*pi),34*sin(pi*clamp((u-.2)/.75))); wheels(C,f,-d*3); camera(f,(-.2+.6*k,-8.5+.9*k,1.5),(4.6,3,2.1),24,-3+5*k,1.5,9)
        else:
            pose(C,f,(4.0,10.5,0),0,0,10)
            for g,dx,dy in[(hero,0,0)]+gs_: who(g); x=5.0+dx+2.5*t; go(run(t+dx,x,3.5+dy*.45*(1-ss(t/1.4)),0.02,90,1.75,14),f); scared(f,.6,.4); eyes(f,0,0)
            who(hero); camera(f,(2.7+1.0*k,-3.9+.6*k,1.45),(7.6,3.4,1.55),24,4-6*k,1.6,7)
elif SHOT=='Q':    # park
    storm((56,0,-24)); land(bridge=False); twister(F,(-10,74),8,42,2.8,(1,-6)); C=car(BLUE); inrig(C); belt(C); cabin(.6); C.ws.hide_render=False; grass(F,(8.4,-3),(1.9,6),wind=(.5,-.8),h=.25); blow(F,(2,2,2),(8,9,2),(4,-13,.4),26,'lbl',3); bpy.data.materials['hl'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=9
    def frame(t,f): k=t/T; u=ss(t/.75); go(sit(t,tor=(7*exp(-abs(t-.7)*5),0,0)),f); scared(f,.8,.3); eyes(f,0,0); pose(C,f,(2.2+1.3*u,2.6-3.6*u,.01*sin(t*17)),2.4*exp(-abs(t-.68)*6),.7*sin(t*11),13*(1-ss(t/.7))); wheels(C,f,-u*11); camera(f,(6.6-.5*k,-8.4+.7*k,.70),(2.9,-.4,1.55),23,-4+6*k,1.5,8)
elif SHOT=='R':    # belt on
    storm((56,0,-24)); land(bridge=False,ditch=False); C=car(BLUE); inrig(C); belt(C); cabin(1.1); bk=flat('buck',(.02,.02,.022),.4); rd=flat('btn',(.7,.02,.01),.4); bx=box((.13,.115,.50),(.055,.05,.13),bk,C.e,.012); box((.13,.09,.555),(.035,.012,.02),rd,C.e,.003); tn=empty('tng'); tn.parent=C.e; box((0,0,0),(.04,.012,.075),flat('stlb',(.6,.6,.62),.2,1),tn,.004); box((0,0,.055),(.075,.02,.045),bk,tn,.006); lamp((-.05,-.55,1.05),6,.25,(50,0,-10),(1,.95,.86))
    def frame(t,f): k=t/T; q=ss(t/.42); h=V((.13+.10*(1-q),.10-.10*(1-q),.66+.16*(1-q))); go(sit(t,la=(.50,-.20,.80),ra=(h.x+.02,h.y-.055,h.z+.045),tor=(8,0,-6),look=(26,0,-18),curl=.55),f); scared(f,.5,.2); eyes(f,0,-.4); tn.location=h-V((0,0,.055*q)); key(tn,f); camera(f,(-.02+.03*k,-.66,1.04),(.17,.08,.62),30,-6+8*k,1.1,3.2)
elif SHOT=='S':    # head down, hands over it
    storm((56,0,-24)); land(bridge=False,ditch=False); C=car(BLUE); inrig(C); cabin(1.1); twister(F,(34,20),8,42,3.2,(-7,-3)); blow(F,(3.4,0,1.5),(4,5,1.2),(-5,-15,.2),46,'lbsl',5); dustwind(F,(4,0,1),(4,6,1.2),(-3,-14,0),9,2.4); dress if 0 else None
    def frame(t,f): k=t/T; q=ss((t-.05)/.5); c=ss((t-1.25)/.4); sh=.010*sin(t*41)+.008*sin(t*29); kw=dict(tor=(52*q,0,-12*q),look=(24*q,0,-6*q),lean=(4*q,0,0),x=.38-.05*q,curl=.35); P,m=sit(t,**kw); h=(m@P.get('head')).to_translation(); mixv=lambda a,b:tuple(a[i]*(1-c)+b[i]*c for i in range(3)); go(sit(t,la=mixv((.55,-.27,.93),(h.x+.085,h.y-.10,h.z+.115+.006*sin(t*17))),ra=mixv((.21,-.27,.93),(h.x-.075,h.y-.09,h.z+.12)),el=[(1.1,-.75,RHZ+.25),(-1.1,-.75,RHZ+.25)],**kw),f); pain(f,.7,.3); eyes(f,0,0); pose(C,f,(sh,0,.012*abs(sin(t*23))),.5*sin(t*19),1.1*sin(t*14),0); camera(f,(-.62+.08*k,-.86+.05*k,1.24),(.30,-.10,.90),22,-5+8*k,2.4,4)
elif SHOT=='T':    # or the ditch
    storm((52,0,38),3.4); land(bridge=False); twister(F,(-14,70),8,42,2.8,(1,-7)); C=car(BLUE); grass(F,(10.0,-3),(3.6,6.5),wind=(.7,-.7),h=.30); blow(F,(7,0,2.0),(8,9,2.0),(8,-13,.4),34,'lbl',5); hero.parent=None; flutter(F,.02); red=glow('grn',(.04,.62,.16),1.6); dn=arrow(red,.6)
    def frame(t,f):
        k=t/T; pose(C,f,(2.4,1.8,0),0,.8*sin(t*13),-5); x=4.9+2.7*t; y=-.4-1.0*t; x=min(x,10.3); z=hgt(x,y)+.02; go(run(t,x,y,z,72,1.8,18),f); scared(f,.8,.5); eyes(f,0,-.2); aim_arrow(dn,f,(10.5,-3.6,1.55-.10*sin(t*6)),(0,0,-1),2.1*ss((t-.75)/.25)); camera(f,(12.9-.4*k,-10.2+1.0*k,1.25-.25*k),(8.4+.8*k,-1,.75),30,5-8*k,1.6,8)
elif SHOT in 'UV': # flat, hands over the head, and it goes over him
    storm((52,0,38),3.4); land(bridge=False); twister(F,(-20 if SHOT=='U' else -2,52 if SHOT=='U' else 30),8,40,3.2,(3,-6)); grass(F,(10.2,-1.2),(2.6,4.4),wind=(.8,-.6),h=.26 if SHOT=='U' else .22,keep=lambda x,y:not(abs(x-10.2)<.45 and -2.1<y<.7) if SHOT=='U' else (x>10.75 or x<9.6 or abs(y+.8)>1.6) and not (x<9.9 and y<0 and 0)); hero.parent=None; flutter(F,.02,('clothes',)); lamp((11.6,-5,2.6),130,1.4,(62,0,16),(.96,1,.88))
    blow(F,(9,-1,1.5 if SHOT=='V' else 1.9),(8,6,.9),(20,-7,.1),60 if SHOT=='V' else 34,'bbls',9,1.0,9); dustwind(F,(8,0,1.1),(8,6,.8),(17,-6,0),8,2.6); red=RC(); A_=[arrow(red,.8) for _ in range(5)]
    def frame(t,f):
        k=t/T; d=ss(t/.45) if SHOT=='U' else 1; go(prone(t,10.2,-1.6+0,hgt(10.2,-1)+.03+.20*(1-d),180,d,1.6),f); pain(f,.7,.2); eyes(f,0,0)
        for i,o in enumerate(A_): aim_arrow(o,f,(6.2+1.35*i+.15*sin(t*12+i),-1.9-.28*i,.62+.10*sin(t*7+i*2)),(1,-.22,.0),1.35*ss((t-.35-.10*i)/.2)*(SHOT=='V'))
        if SHOT=='U': camera(f,(11.9-.3*k,-4.9+.5*k,.75-.15*k),(10.15,-1.2,-.72),25,-6+9*k,2,5)
        else: camera(f,(11.6-.3*k,-6.8+.5*k,-.15),(10.0,-.9,-.05),34,4-7*k,2.6,6)
elif SHOT=='W':    # it can lift a person
    storm((56,0,-20)); land(bridge=False,ditch=False,road=False); twister(F,(-2,38),7,36,3.4,(2,-5),H=76,deb=40); hero.parent=None; flutter(F,.035); blow(F,(0,4,6),(9,7,5),(12,5,5),50,'bslb',6); dustwind(F,(0,6,.4),(9,8,1.6),(13,3,0),10,3.2)
    def frame(t,f): k=t/T; a=-1.2+1.7*t; p=(3.4*cos(a)-.3,3.5+2.0*sin(a),3.0+2.0*t+.3*sin(t*4)); go(tumble(t,p,-40+70*t,20*sin(t*2),60+95*t),f); scared(f,1,.8); eyes(f,0,0); camera(f,(1.6-.8*k,-9.2+.6*k,1.0),(p[0]*.8,4,p[2]*.92+.5),33,-6+9*k,2.6,7)
elif SHOT=='X':    # Missouri, 2006, after dark
    storm((60,0,30),.9,(.20,.24,.23),(.030,.042,.055)); BG.inputs[1].default_value=.8; land(bridge=False,ditch=False,road=False,col0=(.05,.07,.02)); O=trailer(0,0,-14); twister(F,(-24,70),8,42,2.8,(4,-7),dark=.62); hide(HERO); lamp((-3.4,-4.4,2.4),70,1,(0,0,0),(1,.72,.40)); blow(F,(0,-1,2.6),(10,6,2.6),(12,-6,.4),36,'lbls',5); R=[o for o in O['roof'].children]
    def frame(t,f): k=t/T; O['roof'].rotation_euler=(rad(-1.5*abs(sin(t*17))*ss(t/1.2)-5*ss((t-1.3)/.7)),0,rad(.5*sin(t*23))); O['roof'].location=(0,0,.05*abs(sin(t*21))+.25*ss((t-1.4)/.6)); key(O['roof'],f,'location','rotation_euler'); camera(f,(4.2-.7*k,-15.8+1.4*k,1.25),(-1.2,2,4.4),21,4-6*k,2,9)
elif SHOT=='Y':    # the home comes apart and takes him with it
    storm((60,0,30),1.1,(.20,.24,.23),(.030,.042,.055)); BG.inputs[1].default_value=.8; land(bridge=False,ditch=False,road=False,col0=(.05,.07,.02)); O=trailer(0,0,-10); twister(F,(-9,32),7,34,3.4,(4,-4),H=66,dark=.62,lean=(8,6),deb=50); hero.parent=None; flutter(F,.035); lamp((3,-9,5),620,2.5,(62,0,16),(.85,.95,1)); blow(F,(1,5,4),(10,4,4),(13,4,3),50,'bbsl',5); TK=dict(roof=.10,front=.55,right=.8,back=.95,left=1.15)
    def frame(t,f):
        k=t/T
        for n,t0 in TK.items(): u=max(0,t-t0); g=O[n]; d={'roof':(2.0,2.5,6.5),'front':(4.5,-1.2,4.4),'right':(6,2,4),'back':(3,5,5),'left':(5,3,5)}[n]; g.location=[q*u*u*.9+q*u*.25 for q in d]; g.rotation_euler=(rad(-70*u*(1+u*.3)),rad(34*u*u),rad(28*u)); key(g,f,'location','rotation_euler')
        u=max(0,t-.62); p=(.6+1.5*u+.35*u*u,-.4-.75*u,1.75+1.65*u+.10*u*u); go(tumble(t,p,-20-46*u,12*sin(t*2.2),10+70*u,3),f); (scared(f,1,.8) if t<1.0 else pain(f,.45,.25)); eyes(f,0,0); q=ss((t-.5)/1.6); camera(f,(4.6-.4*k,-11.8+1.6*k,1.4+.9*k),(.4+(p[0]-.4)*q,0,2.4+(p[2]-2.4)*q),23+22*q,-5+9*k,3,8)
elif SHOT in 'Zab':# a field, far away, alive
    day(35,(52,0,-34),3.6); BG.inputs[1].default_value=.8; land(bridge=False,ditch=False,road=False,col0=(.075,.10,.025),col1=(.24,.21,.07),D=900); hero.parent=None; FZ=lambda x,y:.05*noise.noise((x*.35,y*.35,0))*clamp((abs(x)-6)/2); grass(F,(0,0) if SHOT!='a' else (0,-6),(4.2,4.4) if SHOT!='a' else (6,5),wind=(.25,.1),h=.36 if SHOT!='Z' else .30,keep=lambda x,y:not(abs(x)<.45 and -1.25<y<1.25) if SHOT=='Z' else math.hypot(x,y)>.55,hf=FZ); R=random.Random(8); M_=boardmats()
    if SHOT!='Z':
        for i in range(46): x,y=R.uniform(-9,9),R.uniform(1.5,60); box((x,y,.06),(R.uniform(.5,2.4),R.uniform(.1,.7),.05),M_[i%4]).rotation_euler=(R.uniform(-.2,.2),R.uniform(-.2,.2),R.uniform(0,6))
        O=trailer(-6,120,8); [hide(list(O[n].children)) for n in('roof','front','right')]; O['back'].rotation_euler=(rad(24),0,0)
    if SHOT=='a': ar=arrow(RC(),1.0)
    def frame(t,f):
        k=t/T
        if SHOT=='Z':
            q=ss((t-.32)/.18); bl=clamp(1-q+blink(t,.75)+blink(t,.95)*.8); P=body((0,0,0),(-1.5+1.5*sin(t*5),0,0),(4*q,0,-16+22*ss((t-.45)/.5)),(.42,-.02,.98),(-.40,-.02,1.02),(.16,.03,ANK),(-.18,.03,ANK),curl=.3,toes=[(.2,-.9,-.35),(-.2,-.9,-.35)]); put(P,f,M.Translation((0,0,.13))@M.Rotation(rad(180),4,'Z')@M.Rotation(rad(-90),4,'X')@M.Translation((0,0,-.95))); expr(f,mouth_open=.10+.25*q,eye_left_closure=bl,eye_right_closure=bl,eyebrows_left_up=.6*q,eyebrows_right_up=.6*q); eyes(f,.15*sin(t*5)*q,0); camera(f,(.20-.10*k,-.72-.08*k,1.30-.12*k),(0,-.66,.16),46,24-10*k,1.2,3.4)
        else:
            up=0 if SHOT=='a' else ss(t/.5); dz=.02+.45*(1-up); P,m=stand(t,dz,la=(.30,-.20 if SHOT=='a' else .04,.95),ra=(-.30+.16*(1-ss((t-.2)/.4)),-.16-.04*(1-ss((t-.2)/.4)),.95+.55*(1-ss((t-.2)/.4))) if SHOT=='b' else (-.30,-.16,.95),look=(0,0,(150*0+24*sin(t*2.2))) if SHOT=='a' else (-4,0,10*sin(t*3)),tor=(20*(1-up),0,0),x=0,y=0,rz=170 if SHOT=='a' else 12); go((P,m),f)
            if SHOT=='a': scared(f,.4,.3); eyes(f,0,0); g=ss((t-.25)/.8); aim_arrow(ar,f,(-5.4,112,2.2),V((5.2,-106,-.4)),1e-4); camera(f,(2.2-.6*k,-9.5+.4*k,2.4+1.9*ss(t/1.6)),(-1.6,20,.9),27,-3+4*k,.9,8)
            else: smile(f,.75*ss((t-.25)/.3),.3*ss((t-.25)/.3),blink(t,.5)); eyes(f,0,0); camera(f,(.5-.2*k,-3.0+.35*k,1.42),(0,0,1.36),34,3-4*k,1,4)
elif SHOT=='c':    # over the wheel, here it comes
    storm((56,0,150),2.0); land(bridge=False,ditch=False); twister(F,(-3,-62),7,38,3.2,(1,14),lean=(5,-4),H=80); C=car(BLUE); inrig(C); C.ws.hide_render=True; hide([o for o in HERO if o.name.split('.')[0] in('body','hair','brows','lashes','eye_l','eye_r','teeth')] if 0 else []); cabin(.5); blow(F,(0,-8,2),(6,9,2),(4,15,.4),44,'lbsl',5); dustwind(F,(0,-12,.6),(7,8,1.5),(4,16,0),10,3)
    def frame(t,f): k=t/T; go(sit(t,y=.62,la=(.55,-.25,.95),ra=(.21,-.25,.95),tor=(0,0,0)),f); hide(HERO); expr(f); pose(C,f,(0,0,.012*sin(t*23)),.4*sin(t*19),.8*sin(t*14),0); camera(f,(.36,.02-.10*k,1.20),(-.15,-4,1.62),17,-4+7*k,3,7)
elif SHOT=='d':    # bridge on one side, ditch on the other
    storm(); land(); overpass(); twister(F,(-6,92),9,46,2.8,(0,-9)); C=car(BLUE); hero.parent=None; flutter(F,.02); grass(F,(9.8,-20),(3.4,4.5),wind=(.5,-.8),h=.32); blow(F,(2,-12,2.4),(10,10,2.4),(6,-14,.5),36,'lbl',4)
    def frame(t,f): k=t/T; pose(C,f,(-2.4,-13.5,0),0,.7*sin(t*14),5); q=ss((t-.25)/.3)-1.9*ss((t-.85)/.3); go(stand(t,.06,la=(.44,-.18,1.0),ra=(-.42,-.18,.98),look=(-2,0,150*0+52*-q),tor=(8,0,-18*q),x=1.6,y=-17.6,rz=6),f); scared(f,.95,.5,blink(t,.7)); eyes(f,-.2*q,0); camera(f,(3.9-.5*k,-22.4+.9*k,1.35),(1.75,-8,2.9),22,-5+8*k,2,8)
s.cycles.transparent_max_bounces=32
for f in range(-1,F+2): frame(f/FPS,f)
after(); render(F,per)
