"""A rip current pulls a swimmer out: swim harder or turn sideways? 33 shots.  python rip_current.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
ST=dict(A=0,B=1.44,C=2.72,D=3.6,E=5.04,F=6.4,G=8.24,H=10.32,I=12.24,J=14.4,K=15.92,L=17.6,M=19.6,N=21.2,O=23.3,P=25.2,Q=27.84,R=29.2,S=30.9,U=32.8,V=34.1,W=36.32,X=38.0,Y=40.24,Z=42.64,a=44.64,b=46.16,c=47.5,d=49.2,e=50.8,f=52.64,g=54.16,h=56.4,end=57.9)
_k=list(ST); FRAMES={k:round(ST[_k[i+1]]*30)-round(ST[k]*30) for i,k in enumerate(_k[:-1])}
SHOT=sys.argv[1]; SAND='bcdgh'; BLEND='mia.blend' if SHOT in SAND else 'kai.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
for _f in('air.py','carstage.py','stormstage.py','seastage.py','surfstage.py'): exec(open(os.path.join(HERE,_f)).read())
F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; after=lambda:None; hero.parent=None
dress((.72,.13,.035),(.030,.040,.075)) if BLEND=='kai.blend' else dress((.62,.50,.05),(.05,.16,.34))
bpy.data.objects['shoes'].data.materials[0]=flat('shoe',(.030,.040,.075) if BLEND=='kai.blend' else (.55,.40,.28),.6)
if BLEND=='kai.blend': wet()
RC=lambda e=0:glow('redf',(.95,.02,.01),.55); redflat=lambda:flat('redg',(.80,.012,.008),.8,em=.25); GC=lambda e=0:glow('grn',(.03,.70,.14),.7); BC=lambda e=0:glow('blu',(.04,.34,1),.8)
_ts=open(os.path.join(HERE,'tsunami.py')).read(); exec(cutout(_ts,'def farrow(','def lay(')); exec(cutout(_ts,'def props()','def seabed()'))
gone=lambda f:(go((stand(0)[0],M.Translation((0,0,-300))),f),expr(f))
def arrow_at(a,f,p,d,q): a.location=p; a.rotation_quaternion=V(d).to_track_quat('Z','Y'); a.scale=(max(q,1e-3),)*3; key(a,f,'location','rotation_quaternion','scale')
def day_(turn=-34,e=4.4,f=1.0,el=50): tropic((el,0,turn),e,f)
_kl=[]
def facelight(f,x,y,e=120,d=(.8,-2.6,1.45)):   # soft light on a face that looks toward -Y, moving with it
    if not _kl: _kl.append(lamp((0,0,0),e,1.4,(78,0,17),(1,.93,.84)))
    _kl[0].location=(x+d[0],y+d[1],d[2]); key(_kl[0],f,'location')
VR=2.2     # how fast the rip carries him, m/s
if SHOT in 'ABCHI':   # him against the current
    day_({'A':150,'C':150,'I':150}.get(SHOT,-34),4.2,1.3,48); beach(road=False,hills=SHOT=='B'); props(); y0={'A':13.25,'B':20,'C':24,'H':22,'I':21}[SHOT]; vr={'A':1.5,'B':2.4,'C':.8,'H':1.3,'I':.7}[SHOT]; W_=Surf(6,near=(0,y0+vr*T/2,4)); yy=lambda t:y0+vr*t; fq={'A':1.25,'B':1.25,'C':1.2,'H':1.35,'I':.62}[SHOT]; W_.wake=lambda t:[(0,yy(t)-.35,.75,.55),(0,yy(t)+1.3,.55,.65)] if SHOT!='I' else [(0,yy(t)-.15,.45,.22)]
    spray(F,lambda t:(random.Random(int(t*999)).choice((-.32,.32)),yy(max(0,t))-.75,.06),70 if SHOT!='I' else 26,3,1.9); spray(F,lambda t:(0,yy(max(0,t))+1.45,.05),60 if SHOT!='I' else 14,5,1.5); per=lambda t,f:W_.mv(t)
    if SHOT in 'AB': r_=RC(1.5); ar=garrow(redflat(),1.9,1.05); ar.rotation_mode='QUATERNION'
    def frame(t,f):
        k=t/T; y=yy(t); SHOT!='B' and facelight(f,0,y); h=W_.h(0,y,t); slow=ss(t/1.6) if SHOT=='I' else 0; go(freestyle(t,0,y,h,0,fq,76 if SHOT!='I' else 66-8*slow,k=1-.45*slow,deep_=0,look=(-62,0,5*sin(t*4))),f); scared(f,.9,.75 if SHOT!='I' else .55,blink(t,.7)); eyes(f,.05*sin(t*3),.15)
        if SHOT=='A': camera(f,(.62-.15*k,11.55,.46+.10*k),(0,y-.35,.20),32,-5+7*k,2.6,4)
        elif SHOT=='B': camera(f,(-.35+.3*k,y+3.1,2.35+.2*k),(0,y-3.6,.0),23,4-7*k,2.2,8); ar.location=(-.98,y-2.0,.35); ar.scale=(max(1e-3,ss((t-.15)/.2)),)*3; key(ar,f,'location','rotation_quaternion','scale')
        elif SHOT=='C': camera(f,(.32-.1*k,y-2.0,.40),(0,y-.55,.20),36,3-5*k,2.4,4)
        elif SHOT=='H': camera(f,(2.7-.5*k,y-1.9,.85),(0,y+.1,.12),27,-4+6*k,2.4,5)
        else: camera(f,(-.42+.2*k,y-1.95,.42),(0,y-.5,.12),36,-3+5*k,1.8,4)
elif SHOT=='D':      # from above: which way?
    day_(-34,4.4,1.0,46); W_=Surf(6,near=(0,24,5)); y=24; W_.wake=lambda t:[(0,y-.4,.9,.5),(0,y+1.3,.6,.6)]; per=lambda t,f:W_.mv(t); a1,a2=farrow(RC(),2.6),farrow(GC(),2.6); spray(F,lambda t:(0,y+1.4,.05),50)
    def frame(t,f): k=t/T; go(freestyle(t,0,y+.3*t,W_.h(0,y,t),0,1.2),f); expr(f); arrow_at(a1,f,(0,y-1.6,.45),(0,-1,0),ss((t+.05)/.2)*(1-.75*ss((t-.45)/.25))); arrow_at(a2,f,(.8,y,.5),(1,0,0),1.12*ss((t-.35)/.25)); camera(f,(.5,y+1.5-.4*k,10.2-1.2*k),(.5,y-.4,0),26,-6+9*k,1.0,11)
elif SHOT in 'EKef':   # the whole beach from the air
    day_(-34,4.4,1.0,46); beach(); sinkbed(); props(); W_=Surf({'E':6,'K':6}.get(SHOT,6.5)); yy=lambda t:27+VR*t; per=lambda t,f:W_.mv(t)
    if SHOT=='E': ar=farrow(RC(),10)
    if SHOT in 'ef': rd=RC(1.5); ln=[tube([(sg*6.6+1.0*sin(y*.07),y,.9) for y in np.linspace(5,37,30)],.16,rd,None,60) for sg in(-1,1)]; [setattr(o,'visible_shadow',False) for o in ln]
    def frame(t,f):
        k=t/T
        if SHOT in 'EK': go(freestyle(t,0,yy(t),W_.h(0,yy(t),t),0,1.2),f); expr(f)
        else: gone(f)
        if SHOT=='E': arrow_at(ar,f,(0,9+3*t,2.2),(0,1,0),1.15*ss((t-.35)/.3)); camera(f,(-4+2.5*k,-15+3*k,33-2*k),(0,22,0),22,-4+7*k,.8,11)
        elif SHOT=='K': camera(f,(26-5*k,2+2*k,19+3*k),(0,21,0),23,5-8*k,.8,11)
        else:
            for o in ln: o.hide_render=t<(.95 if SHOT=='e' else 0); o.keyframe_insert('hide_render',frame=f)
            if SHOT=='e': camera(f,(0+1.5*k,-24+4*k,17),(0,24,0),24,-3+5*k,.8,11)
            else: camera(f,(-19+3*k,10+2*k,12),(1,22,0),23,4-7*k,.8,11)
elif SHOT=='F':      # eight feet a second: he slides past the others
    day_(60,4.4,1.1,48); beach(road=False,hills=False); W_=Surf(6,near=(0,22,5)); yy=lambda t:18.5+2.44*t; W_.wake=lambda t:[(0,yy(t)-.35,.75,.5),(0,yy(t)+1.3,.55,.6)]; per=lambda t,f:W_.mv(t); spray(F,lambda t:(0,yy(max(0,t))-.7,.05),60); ar=farrow(RC(),1.7)
    def frame(t,f): k=t/T; y=yy(t); go(freestyle(t,0,y,W_.h(0,y,t),0,1.25),f); scared(f,.9,.7); eyes(f,0,0); camera(f,(4.6-.4*k,yy(t)+.2-.5*k,1.15),(0,yy(t)+1.15-.2*k,.15),22,-4+7*k,1.8,7); arrow_at(ar,f,(0,y+1.1,.50),(0,1,0),.80*ss((t-.35)/.25))
elif SHOT=='G':      # a race it always wins
    day_(-34,4.4,1.0,46); W_=Surf(16,x0=0,near=(0,24,7)); g1=folk('gus.blend',(.03,.12,.42),(.02,.03,.05)); yg=lambda t:20.5+2.0*t; yb=lambda t:17.6+3.6*t; W_.wake=lambda t:[(-1.3,yg(t)+.4,.8,.55),(-1.3,yg(t)-1.3,.6,.65)]; per=lambda t,f:W_.mv(t); ar=farrow(RC(),2.3); spray(F,lambda t:(-1.3,yg(max(0,t))-1.4,.05),70)
    def frame(t,f): k=t/T; who(g1); go(freestyle(t,-1.3,yg(t),W_.h(-1.3,yg(t),t),180,1.5,look=(-20,0,0)),f); expr(f); who(hero); gone(f); arrow_at(ar,f,(1.0,yb(t),.5),(0,1,0),1); camera(f,(0,20.4+1.9*t,7.6-.7*k),(0,21.2+2.1*t,0),25,5-8*k,1.0,11)
elif SHOT=='P':      # his head stays up; he only slides out
    day_(150,4.2,1.3,48); beach(road=False,hills=False); W_=Surf(6.5,near=(0,28.5,5)); yy=lambda t:27+1.5*t; per=lambda t,f:W_.mv(t); W_.wake=lambda t:[(0,yy(t)-.35,.6,.25)]; spray(F,lambda t:(0,yy(max(0,t))-.3,.05),14); ar=farrow(RC(.9),1.25)
    def frame(t,f): k=t/T; y=yy(t); h=W_.h(0,y,t); go(treading(t,0,y,h,34,look=(-6,0,14),k=.85,sink=-.05),f); scared(f,.5,.3,blink(t,1.0)); eyes(f,0,0); facelight(f,.6,y); arrow_at(ar,f,(0,y+.42+.04*sin(t*5),h+.24),(0,1,0),.62*ss((t-1.3)/.25)); camera(f,(2.75-.3*k,y-.45,.78),(0,y+.40,.14),30,-4+6*k,1.4,5)
elif SHOT=='J':      # from below
    fix=deep(9,(.010,.150,.190),0.0,-3.6,F); after=fix; R=random.Random(4); m=flat('mote',(.55,.70,.66),.9,em=.35,emc=(.35,.6,.6)); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); d_=bpy.context.object; d_.hide_render=True; d_.data.materials.append(m)
    for i in range(260):
        o=bpy.data.objects.new('mo',d_.data); s.collection.objects.link(o); q=R.uniform(.004,.012); o.scale=(q,q*3,q); p=[R.uniform(-3,3),R.uniform(-9,4),R.uniform(-3.2,-.05)]
        for f in(-1,F+1): o.location=(p[0],p[1]+1.9*f/FPS,p[2]); key(o,f,'location')
        linear(o)
    bubbles([(R.uniform(-.3,T),(R.uniform(-.4,.4),R.uniform(-.7,.7),-.2),1,.35,(0,.5,-.3),.1) for _ in range(120 if SHOT=='J' else 50)],F); ar=farrow(RC(.9),.95) if SHOT=='P' else None
    def frame(t,f):
        k=t/T
        if SHOT=='J': go(freestyle(t,0,.25*t,-.02,0,.5,58,k=.55,deep_=.34),f); scared(f,.8,.3); camera(f,(1.5-.4*k,-1.3,-1.9),(0,.15,-.35),23,-8+7*k,1.6,8)
        else: go(treading(t,0,.35*t-.4,0,0,k=.75),f); expr(f); camera(f,(3.7-.4*k,-.2+.35*t,-1.5),(0,.12+.35*t,-.75),25,-5+7*k,1.3,9); arrow_at(ar,f,(0,-.02+.35*t+.06*sin(t*5),-.75),(0,1,0),.95*ss((t-1.3)/.25))
elif SHOT in 'LMNO':   # see-through sea: the sandbar and its gap
    day_(-34,4.4,1.1,46); beach(road=False,hills=False,veg=False); bpy.data.objects['sside'].hide_render=True; props(); W_=Surf(5,alpha=.12); W_.tint=.55; barbed(5); per=lambda t,f:W_.mv(t); gone_=gone
    inn=[(lambda x:lambda u:(x,34-28*u,1.5))(x) for x in(-22,-14,14,22)]; side=[(lambda sg:lambda u:(sg*(24-20.5*u),5.5+1.5*u*u*3,1.2))(sg) for sg in(-1,1)]; out=[lambda u:(1.0*sin((7+34*u)*.07),7+34*u,1.1)]
    if SHOT in 'LM': flow(inn,BC(),6.0,F,.42,2 if SHOT=='L' else 1,0 if SHOT=='M' else .1)
    if SHOT in 'MN': flow(side,RC(),4.6,F,.38,2,.1 if SHOT=='M' else -1)
    if SHOT in 'NO': flow(out,redflat(),7.5 if SHOT=='N' else 5.5,F,.55,3,.45 if SHOT=='N' else -1,.35,True)
    def frame(t,f):
        k=t/T; gone(f)
        if SHOT=='L': camera(f,(-20+4*k,-14+3*k,31),(-1,14.8,0),23.5,-3+5*k,.8,11)
        elif SHOT=='M': camera(f,(3-3*k,-13+3*k,34-2*k),(0,18,0),23,4-7*k,.8,11)
        elif SHOT=='N': camera(f,(17-5*k,-4+2*k,25-3*k),(0,18.1,-.5),25,4-6*k,.8,11)
        else: camera(f,(1.4-1.0*k,-2+13*k,9-2.5*k),(.8,17+13*k,-.4),20,-6+10*k,1.6,9)
elif SHOT=='Q':      # only out
    day_(60,4.4,1.1,46); beach(road=False,hills=False); W_=Surf(6,near=(0,30,5)); yy=lambda t:27+2.4*t; W_.wake=lambda t:[(0,yy(t),.7,.35)]; per=lambda t,f:W_.mv(t); ar=farrow(RC(1.5),3.0)
    def frame(t,f): k=t/T; y=yy(t); go(treading(t,0,y,W_.h(0,y,t),0),f); scared(f,.6,.3); arrow_at(ar,f,(0,y+.6,.42),(0,1,0),.66*ss((t-.15)/.25)); facelight(f,0,y); camera(f,(2.8,y-2.0+.4*k,1.35),(0,y+.65,.2),24,-4+6*k,1.6,7)
elif SHOT in 'RS':      # narrow
    day_(-34,4.4,1.0,46); W_=Surf(3.6,near=(0,20,5)); per=lambda t,f:W_.mv(t); yl=glow('yl',(1,.62,.02),1.5); hb_=3.05; br=box((0,0,0),(1,.22,.10),yl); br.visible_shadow=False; E_=[box((0,0,0),(.26,2.0,.12),yl) for _ in(0,1)]; [setattr(o,'visible_shadow',False) for o in E_]; yy=lambda t:21+1.3*t+(2.2 if SHOT=='S' else 0); W_.wake=lambda t:[(0,yy(t),.7,.35)]
    def frame(t,f):
        k=t/T; y=yy(t); go(treading(t,0,y,W_.h(0,y,t),0,look=(-30,0,0)),f); scared(f,.4,.2); q=ss((t-.55)/.5) if SHOT=='S' else 0; yb=20.4; br.location=(0,yb,.62); br.scale=(max(1e-3,2*hb_*q),1,1); key(br,f,'location','scale')
        for sg,o in zip((-1,1),E_): o.location=(sg*hb_*q,yb,.62); o.scale=(max(q,1e-3),)*3; key(o,f,'location','scale')
        if SHOT=='R': camera(f,(-1.5+1.5*k,16,27-4*k),(0,21.5,0),26,-7+9*k,.9,11)
        else: camera(f,(.3,18.0+.6*k,14.5-1.8*k),(0,21.4,0),25,4-6*k,.9,11)
elif SHOT in 'UVZa':      # stop, float, breathe; wave
    day_(150 if SHOT!='V' else -34,4.0,1.4,46); beach(road=False,hills=False); y0=30; W_=Surf(6.5,near=(0,y0,4)); yy=lambda t:y0+.55*t; per=lambda t,f:W_.mv(t); W_.wake=lambda t:[(0,yy(t),.6,.22)]
    if SHOT=='a': spray(F,lambda t:(0,yy(max(0,t))-.1,.1),14)
    def frame(t,f):
        k=t/T; y=yy(t); h=W_.h(0,y,t); facelight(f,0,y,*((120,) if SHOT!='V' else (110,(.6,-.6,2.6))))
        if SHOT=='U': q=ss((t-.25)/.6); go(treading(t,0,y,h,0,look=(-4-8*q,0,0),k=1.0-.35*q),f); scared(f,.9*(1-q),.5*(1-q)+.12,blink(t,.75)); eyes(f,0,0); camera(f,(.35-.2*k,y-1.75,.42),(0,y-.05,.20),38,-3+5*k,1.3,4)
        elif SHOT=='V': br=.5+.5*sin((t-.4)*3.4); go(onback(t,0,y,h+.02*br,14,look=(-2,0,4*sin(t)),flat=-90,reach=.72),f); expr(f,mouth_open=.10+.20*br); eyes(f,0,0); camera(f,(.45-.35*k,y-1.45+.3*k,2.9-.3*k),(0,y+.10,.08),29,-6+9*k,1.0,6)
        elif SHOT=='Z': go(onback(t,0,y,h,104,look=(-2,0,0),flat=-88,reach=.74),f); expr(f,mouth_open=.15); camera(f,(-.55+.3*k,y-2.9+.3*k,.95),(-.15,y,.12),27,4-6*k,1.2,5)
        else: w=t*7.5; go(treading(t,0,y,h,0,ra=(-.30-.24*sin(w),-.06,TOP+.62-.05*abs(sin(w))),look=(-8,0,0),k=.8,sink=-.05),f); scared(f,.6,.55+.45*sin(t*6)**2); eyes(f,0,0); camera(f,(.55-.25*k,y-2.75,.75),(-.06,y,.42),32,-4+6*k,1.5,5)
elif SHOT in 'WX':      # sideways, out of the pull
    day_(-34 if SHOT=='W' else 150,4.4,1.2,46); beach(road=False,hills=False) ; y0=23; vx=1.35; xx=(lambda t:-.4+vx*t) if SHOT=='W' else (lambda t:3.4+vx*t); yy=lambda t:y0+(.8*t if SHOT=='W' else .5*t*(1-.5*t/T)); W_=Surf(5,near=(1.5 if SHOT=='W' else 5,y0+.6,5)); per=lambda t,f:W_.mv(t); W_.wake=lambda t:[(xx(t)+.35,yy(t),.75,.5),(xx(t)-1.3,yy(t),.55,.6)]; spray(F,lambda t:(xx(max(0,t))-1.4,yy(max(0,t)),.05),55); ar=farrow(GC(1.4),2.4)
    def frame(t,f):
        k=t/T; x,y=xx(t),yy(t); go(freestyle(t,x,y,W_.h(x,y,t),90,1.05,look=(-52,0,0)),f); expr(f,mouth_open=.3); eyes(f,0,0)
        if SHOT=='W': arrow_at(ar,f,(x+1.0,y,.55),(1,0,0),ss((t-.2)/.25)); camera(f,(x+.9,y-1.0+.4*k,11.5-1.2*k),(x+.9,y+.2,0),26,6-9*k,1.0,11)
        else: facelight(f,x+1.6,y,120,(.8,-1.6,1.45)); camera(f,(x+2.1-.3*k,y-2.0,.80),(x+.25,y,.12),27,-4+6*k,2.0,6)
elif SHOT=='Y':      # the waves bring him in
    day_(150,4.2,1.3,48); beach(road=False,hills=False); W_=Surf(6,x0=-16,near=(3,17,5),big=1.35); per=lambda t,f:W_.mv(t); yy=lambda t:21-3.1*t; W_.wake=lambda t:[(3,yy(t)-.3,.8,.35)]; spray(F,lambda t:(3+random.Random(int(t*997)).uniform(-1.6,1.6),yy(max(0,t))+.8,.7),110,3,1.9,(.005,.03),.3)
    def frame(t,f): k=t/T; y=yy(t); go(freestyle(t,3,y,W_.h(3,y,t)+.02,0,1.0,80,look=(-60,0,0)),f); expr(f,mouth_open=.25,mouth_corner_puller=.35); eyes(f,0,.1); facelight(f,3,y); camera(f,(3.9-.4*k,y-2.9,.85),(3,y+.2,.48),25,-4+7*k,2.2,6)
elif SHOT in SAND:      # from the sand
    day_({'c':-34,'d':-34}.get(SHOT,150),4.4,1.2,50); beach(road=False,hills=False); sinkbed(); SHOT!='h' and props(); W_=Surf(6.5,x0=1.0,big=1.15); per=lambda t,f:W_.mv(t); flutter(F,.02); r_=RC(1.5) if SHOT=='h' else None
    if SHOT=='h': ln=[tube([(1.0+sg*6.4+1.0*sin(y*.07),y,.8) for y in np.linspace(5,37,30)],.13,r_,None,60) for sg in(-1,1)]
    def frame(t,f):
        k=t/T; walk=lambda y,v=1.0:dash(t,.5,y,180,v,3,.42)
        if SHOT=='b': go(bstd(t,.02,look=(0,0,24-14*k),tor=(0,0,6),x=0,y=-6,rz=180),f); expr(f,mouth_corner_puller=.45,mouth_open=.1); eyes(f,0,0); z=zb(0,-6); camera(f,(-.62+.2*k,-4.35,z+1.50),(0,-6,z+1.30),32,-3+5*k,1.2,4)
        elif SHOT=='c': go(bstd(t,.02,x=.5,y=-6.5,rz=180,look=(0,0,8*sin(t*1.5))),f); expr(f); z=zb(0,-6.5); camera(f,(-.25+.2*k,-9.0+.5*k,z+1.95),(.75,10,1.5),24,-3+5*k,1.2,8)
        elif SHOT=='d': y=-4.5+1.25*t; go(walk(y),f); expr(f); camera(f,(-.35+.3*k,y-2.6,2.25),(.95,14,1.1),23,4-6*k,1.6,8)
        elif SHOT=='g': q=ss((t-.35)/.4); go(bstd(t,.02,look=(2,0,-30+56*ss((t-.35)/1.2)),tor=(2,0,-6+12*ss((t-.45)/1.2)),x=0,y=-1.6,rz=180),f); expr(f,eyebrows_left_down=.5,eyebrows_right_down=.5); eyes(f,0,0); z=zb(0,-1.6); camera(f,(.50-.3*k,-.05,z+1.50),(0,-1.6,z+1.30),32,3-5*k,1.2,4)
        else: go(bstd(t,.02,x=.2,y=-3.6,rz=180),f); expr(f); camera(f,(-.6+.5*k,-9.6-.8*k,4.6+.9*k),(.8,14,-1.0),23,-4+6*k,1.0,9)
for _f in range(-1,F+2): frame(_f/FPS,_f)
s.cycles.transparent_max_bounces=24; after(); render(F,per)
