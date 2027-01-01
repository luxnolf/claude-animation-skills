"""The whole house is shaking: doorway or table, 37 shots.  python earthquake.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]
K shows a print of the old house: render `M 40` first and save that frame as $WORK/adobe_photo.jpg."""
import os,sys
ST=dict(A=0,B=1.72,C=2.72,D=4.04,E=5.5,F=6.6,G=7.7,H=8.52,I=10.12,J=11.64,K=12.84,L=15.08,M=17.6,N=19.16,O=21.1,P=22.92,Q=24.2,R=25.48,S=27.04,T=28.5,U=29.56,V=31.0,W=33.3,X=35.15,Y=37.0,Z=39.05,a=40.44,b=41.32,c=43.48,d=46.2,e=47.16,f=48.28,g=49.56,h=51.0,i=52.5,j=54.05,k=55.55,end=57.4)
_k=list(ST); FRAMES={k:round(ST[_k[i+1]]*30)-round(ST[k]*30) for i,k in enumerate(_k[:-1])}
SHOT=sys.argv[1]; BLEND='theo.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'air.py')).read())
for _f in('carstage.py','stormstage.py','quakestage.py'): exec(open(os.path.join(HERE,_f)).read())
F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; after=lambda:None; hero.parent=None; dress((.30,.035,.060),(.34,.25,.15)); waist()
RED=lambda:glow('redf',(.95,.02,.01),1.6); GRN=lambda:glow('grnf',(.04,.62,.16),1.5); YEL=lambda:glow('yelf',(1,.50,.01),1.15)
def fright(t,f,k=.9,op=.4,ex=(0,0)): scared(f,k,op+.10*sin(t*11),blink(t,.9)); eyes(f,*ex)
def pop(o,f,q): o.scale=(max(1e-3,q),)*3; key(o,f,'scale')
def loose(R_,F,te,things,zf=.04):   # [(object, from, speed)] let go together
    for i,(o,p,v) in enumerate(things): o.parent=R_; fall(o,te+.05*i,p,v,F,zf,(3+i%3,2-(i%4),1.5*(i%2)),(.3*i,.2*i,0))
R0=random.Random(11)
def hurl(o,te,p,v,zf=.04,spin=(5,2,2)):   # comes in from outside the frame, unseen until it is let go
    fall(o,te,p,v,F,zf,spin)
    for c in [o,*o.children_recursive]:
        for f in range(-1,F+2): c.hide_render=f/FPS<te; c.keyframe_insert('hide_render',frame=f)
if SHOT in 'Ajk':     # the choice: a doorway on the left, a table on the right, and the bookcase coming
    H=room(F,lambda t:1.15); te={'A':.28,'j':.75,'k':9}[SHOT]; bookcase(F,H.e,-.10,tip(te,.9,9,70 if SHOT!='k' else 84) if SHOT!='k' else (lambda t:13+5*quiver(t*.45)),thr=(6,24) if SHOT!='k' else (15,60)); table(H.e,.98,.05); pd=pendant(H.e,.98,.05,.72); swingp(pd,F,26); grit(F,[(.0,(-.2,.6,2.4),40,.4,(0,0,0),.5),(.5,(.5,.2,2.4),40,.4,(0,0,0),.5)]); flutter(F,.006)
    if SHOT=='A': loose(H.e,F,-.1,[(vase(H.e),(1.15,.0,1.0),(-.5,-.5,1.2)),(plate(H.e),(.85,-.2,1.0),(-.7,-.6,1.6)),(book(1,R0)[0],(-.3,.9,1.9),(.1,-1.8,1.2)),(book(6,R0)[0],(.1,.9,1.7),(.5,-2.0,.9))])
    if SHOT=='k': ya=farrow(YEL(),.75); yb=farrow(YEL(),.75); ya.parent=yb.parent=H.e
    def frame(t,f):
        k=t/T
        if SHOT=='A': go(stagger(t,-.18,-.62,-6,1,look=(-4,0,24*sin(t*3)),dz=.16),f); fright(t,f,1,.8,(.2*sin(t*5),0)); camera(f,(.05-.10*k,-4.05+.50*k,1.20),(-.04,0,1.10),30,-4+7*k,2.6,8)
        elif SHOT=='j': go(stagger(t,-.18,-.70,-10,1,look=(-6,0,-30+40*ss((t-.8)/.3)),dz=.14),f); fright(t,f,1,.7); camera(f,(-.45+.3*k,-3.0+.2*k,1.0),(-.12,0,1.28),25,5-8*k,2.2,8)
        else: go(stagger(t,-.18,-.62,0,.9,look=(0,0,34*sin(t*4.2)),dz=.14),f); fright(t,f,1,.5,(.3*sin(t*4.2),0)); aim_arrow(ya,f,(-1.25,1.2,2.62-.34-.05*abs(sin(t*6))),(0,0,-1),.78*ss((t-.05)/.15)); aim_arrow(yb,f,(.98,-.2,1.62-.05*abs(sin(t*6))),(0,0,-1),.85*ss((t-.60)/.15)); camera(f,(-.10,-4.5+.25*k,1.30),(-.10,0,1.14),23,-3+4*k,2.0,8)
elif SHOT=='B':       # the doorway
    H=room(F); ar=farrow(YEL(),.9); ar.parent=H.e; grit(F,[(.1,(-1.2,1.6,2.3),30,.4,(0,0,0),.3)]); flutter(F,.006)
    def frame(t,f): k=t/T; go(run(t,-.75-.28*t,-.9+1.3*t,0,168,1.9,12),f); expr(f); aim_arrow(ar,f,(-1.25,1.72,2.50-.05*abs(sin(t*7))),(0,0,-1),.60*ss((t-.12)/.15)); camera(f,(-.95,-3.1+.5*k,1.35),(-1.20,1.5,1.15),25,5-7*k,2.2,8)
elif SHOT=='C':       # the table
    H=room(F,dw=None); table(H.e,.55,.1); pd=pendant(H.e,.55,.1,.74); swingp(pd,F,30); ar=farrow(YEL(),.9); ar.parent=H.e; chair(H.e,-.45,.5,80); P_=[(plate(H.e),(.3+.25*i,.0+.1*i,.80)) for i in range(3)]; flutter(F,.006)
    def frame(t,f):
        k=t/T; go(stagger(t,-.35,.35,40,1,look=(16,0,10)),f); fright(t,f,.9,.4,(0,-.3))
        for i,(o,p) in enumerate(P_): o.location=(p[0]+.04*quiver(t,i),p[1],p[2]-.005+.05*abs(sin(t*13+i*2))); o.rotation_euler=(.12*quiver(t,i*2),.12*quiver(t,i*3),0); key(o,f,'location','rotation_euler')
        aim_arrow(ar,f,(.62,-.15,1.55-.05*abs(sin(t*6))),(0,0,-1),.80*ss((t-.25)/.15)); camera(f,(.95-.25*k,-2.95+.2*k,1.10),(.30,.1,.90),28,-4+6*k,2.0,8)
elif SHOT=='D':       # the floor is jumping
    H=room(F,lambda t:1.5); flutter(F,.006); O_=[]
    for i in range(9): o,_,h_=book(i,R0); o.parent=H.e; O_.append((o,(R0.uniform(-.9,.9),R0.uniform(-.9,1.1),.03),R0.uniform(0,6),R0.uniform(8,12)))
    v_=vase(H.e); O_.append((v_,(.52,-.35,.09),0,9)); puff(F,.0,(0,1.0,0),6,.7)
    def frame(t,f):
        k=t/T; go(stagger(t,-.05,.25,0,1.3,dz=.16),f); fright(t,f,1,.5)
        for i,(o,p,a,w_) in enumerate(O_): hp=abs(sin(t*w_+a)); o.location=(p[0]+.10*sin(t*3+a),p[1],p[2]+.17*hp); o.rotation_euler=((pi/2 if o is not v_ else 1.35)+.35*sin(t*w_+a),.3*sin(t*5+a),a+t*.5); key(o,f,'location','rotation_euler')
        camera(f,(.35-.35*k,-1.75+.15*k,.20),(-.03,.25,.50),22,-6+9*k,3.6,6)
elif SHOT in 'EF':    # the bookcase goes over
    H=room(F,dw=None if SHOT=='F' else -1.25); tp=tip(.22 if SHOT=='E' else -.18,1.0 if SHOT=='E' else 1.25,8,66 if SHOT=='E' else 62); bookcase(F,H.e,.30 if SHOT=='E' else 0,tp,thr=(10,42)); grit(F,[(.2,(.2,1,2.3),50,.4,(0,0,0),.5)]); flutter(F,.006)
    def frame(t,f):
        k=t/T
        if SHOT=='E': q=ss((t-.35)/.5); go(blend(stagger(t,.20,.10,150,1,look=(-16,0,0),dz=.14),stand(t,.34,la=(.28,-.42,1.50),ra=(-.28,-.42,1.50),look=(-22,0,0),tor=(-12,0,0),w=.24,x=.22,y=-.10,rz=168),q),f); scared(f,1,.9); camera(f,(-1.35+.25*k,-1.95,1.0),(.25,.75,1.22),23,-6+6*k,2.4,8)
        else: gone(f); camera(f,(.10-.12*k,-.10,.22),(0,1.05,1.55),17,-5+9*k,3.0,8)
elif SHOT=='G':       # the window
    H=room(F,dw=None,wn=.15); H.pane.hide_render=False; TE=.20; shards(H.e,F,TE,(.15,YB-.02,1.5),(.47,.52),(0,-3.0,.5),120); [(setattr(H.pane,'hide_render',f/FPS>=TE),H.pane.keyframe_insert('hide_render',frame=f)) for f in range(-1,F+2)]; grit(F,[(TE,(.15,1.9,1.5),60,1.6,(0,-3,.3),.3)],(.8,.95,1))
    def frame(t,f): k=t/T; q=ss((t-TE)/.14); go(blend(stagger(t,-.42,.35,150,1),stand(t,.20,la=(.20,-.25,1.58),ra=(-.12,-.30,1.60),look=(18,0,-20),tor=(16,0,-14),w=.24,x=-.46,y=.25,rz=130),q),f); pain(f,q,.5); camera(f,(.55-.2*k,-1.55+.1*k,1.35),(.02,1.3,1.42),24,5-8*k,2.2+3*exp(-abs(t-TE)*8),8)
elif SHOT=='H':       # the ceiling light
    H=room(F,wn=None); table(H.e,.15,.1); TE=.72; L_=.80; pd=pendant(H.e,.15,.1,L_); bp=plate(H.e); fall(bp,TE+.44,(.35,-.1,.81),(1.0,-1.5,2.0),F,.02,(4,6,0)); grit(F,[(TE,(.15,.1,2.46),60,.7,(0,0,0),.10),(TE+.42,(.15,.05,.82),90,2.6,(0,-.6,.6),.10)]); sparks([(TE,(.15,.1,2.42),60,2.2,(0,-.3,0),.02)],F); flutter(F,.006)
    def frame(t,f):
        k=t/T; u=max(0,t-TE); q=ss(t/.3); a=sin(t*6.2)*(20+16*t)*(1 if u==0 else 1); z=HC-.5*9.8*u*u; zt=.80+L_+.20; hit=z<zt-.02; z=max(z,zt) if u<.8 else z
        tl=min(1,max(0,(u-.42)/.25)); pd.location=(.15+.30*tl,.1-.22*tl,z-(L_*.93)*tl); pd.rotation_euler=(rad(a*.3+38*tl),rad(a*(1-tl)+74*tl),0); key(pd,f,'location','rotation_euler')
        go(stagger(t,-.85,.45,60,1,look=(-20+34*ss((t-TE-.3)/.15),0,0)),f); fright(t,f,1,.8); camera(f,(.35-.2*k,-3.1+.2*k,1.15),(-.10,.1,1.22),27,-5+8*k,2.0+3*exp(-abs(t-TE-.42)*8),8)
elif SHOT=='I':       # everything at the lens
    H=room(F,lambda t:1.3); bookcase(F,H.e,-.10,tip(-.3,1.5,10,60),thr=(8,40)); TH=[(vase(H.e),(.5,1.2,1.2),(-.28,-3.6,2.2)),(plate(H.e),(-.5,1.1,1.3),(.10,-3.9,2.0)),(tv(H.e),(.9,1.4,1.0),(-.55,-2.9,2.3)),(tablelamp(H.e),(-.9,1.3,1.1),(.45,-3.1,2.3))]
    for i in range(12): TH.append((book(i,R0)[0],(R0.uniform(-.8,.8),R0.uniform(.9,1.6),R0.uniform(.9,1.9)),(R0.uniform(-.3,.3),R0.uniform(-4.4,-2.8),R0.uniform(1.2,2.6))))
    for i,(o,p,v) in enumerate(TH): fall(o,.02+.055*i,p,v,F,.05,(R0.gauss(0,5),R0.gauss(0,4),R0.gauss(0,4)))
    shards(H.e,F,.1,(.1,1.5,1.5),(.8,.5),(0,-4,1.4),60); grit(F,[(.1,(0,1.5,1.5),120,1.2,(0,-4,1.0),.5)])
    def frame(t,f): k=t/T; gone(f); camera(f,(.05-.1*k,-2.0-.15*k,1.22),(0,1,1.14),24,6-11*k,3.4,7)
elif SHOT=='J':       # the doorway, then
    H=room(F,wn=None); flutter(F,.006); grit(F,[(.1+.3*i,(-1.25,1.9,2.2),30,.4,(0,-.3,0),.3) for i in range(3)])
    def frame(t,f): k=t/T; q=quiver(t); go(stand(t,.05+.02*q,la=(.43,-.02,1.34),ra=(-.43,-.02,1.34),look=(0,0,24*sin(t*3)),tor=(4,5*q,0),w=.22,curl=.15,x=-1.25,y=YB+.04,rz=0),f); fright(t,f,.9,.3,(.2*sin(t*3),0)); camera(f,(-.95-.2*k,-1.25+.55*k,1.25),(-1.25,2,1.14),31,-3+5*k,1.8,8)
elif SHOT=='K':       # an old photo
    world_col((.10,.08,.06),.8); box((0,0,-.03),(3,3,.06),planks('dsk',(.10,.050,.024),(.16,.085,.04),sx=1.6,sy=.25)); lamp((-.9,-.6,1.2),24,.5,(38,0,-50),(1,.84,.62)); lamp((.9,.5,.9),6,.6,(-40,40,0),(.6,.75,1)); e=empty('ph'); e.rotation_euler=(0,0,rad(-5)); box((0,0,.004),(.56,.76,.006),flat('mat_',(.60,.52,.38),.9),e,.002)
    m,t_,n,p=nodes('pho'); im=n.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(B+'adobe_photo.jpg'); hs=n.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=0; t_.links.new(im.outputs[0],hs.inputs['Color']); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; t_.links.new(hs.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(1,.74,.46,1); t_.links.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.35
    o=mesh('pq',[(-.24,-.34,.0085),(.24,-.34,.0085),(.24,.34,.0085),(-.24,.34,.0085)],[(0,1,2,3)],m,e); uv=o.data.uv_layers.new(); [setattr(uv.data[i],'uv',q) for i,q in enumerate(((0,.10),(1,.10),(1,.897),(0,.897)))]; bk_,_,_=book(1,R0); bk_.location=(.42,.36,.03); bk_.rotation_euler=(0,pi/2,.5); ar=farrow(YEL(),.15)
    def frame(t,f): k=t/T; gone(f); aim_arrow(ar,f,(.24,.06,.06),(-1,-.25,-.1),1.0*ss((t-1.3)/.2)*0+1e-4); camera(f,(.10-.10*k,-.62+.20*k,1.22-.34*k),(0,-.01,0),42,-7+6*k,.5,6)
elif SHOT in 'LM':    # the mud brick house
    dryland(); adobe(F,.45 if SHOT=='L' else -3.5); R_=empty('sh')
    if SHOT=='L': [puff(F,.9+.2*i,(x,-.6,.1),9,2.0,(.60,.46,.30),.45) for i,x in enumerate((-1.8,1.6,0))]; grit(F,[(.5,(0,0,2.9),90,1.0,(0,-.5,0),1.2)],(.45,.31,.19),size=(.01,.06))
    else: puff(F,-.9,(0,.6,.1),12,2.2,(.62,.48,.32),.30); ga=farrow(YEL(),1.1)
    def frame(t,f):
        k=t/T; gone(f); q=quiver(t)*(1 if SHOT=='L' else 0)
        if SHOT=='L': camera(f,(1.4-.5*k+.03*q,-8.2+.6*k,1.5+.03*q),(0,0,1.55),25,-3+5*k,2.6,11)
        else: aim_arrow(ga,f,(0,-.1,3.55-.07*abs(sin(t*5))),(0,0,-1),1.0*ss((t-.35)/.2)*(not os.environ.get('PHOTO'))+1e-4); camera(f,(.6-.4*k,-6.4+.7*k,1.25),(0,0,1.45),25,2-2*k,.8,10)
elif SHOT in 'NO':    # a modern wall with its skin off: the door frame is only more of the same wood
    world_col((.50,.56,.62),.6); s.view_settings.exposure=.1; lamp((-2.0,-3.4,2.8),230,1.8,(55,0,-28),(1,.95,.88)); lamp((2.2,-2.6,1.4),80,1.4,(76,0,42),(.8,.9,1)); box((0,-2.5,-.06),(9,10,.12),planks('floorq',(.25,.145,.070),(.36,.22,.115))); box((0,2.2,3),(12,.1,6.4),rough('bkq',(.26,.34,.40),(.31,.39,.45),1.2,.9,.05))
    wd=rough('stq',(.55,.36,.18),(.68,.47,.26),3,.8,.25); wp=PB(wd); hl=rough('fmq',(.55,.36,.18),(.68,.47,.26),3,.8,.25); hp=PB(hl); [setattr(q.inputs['Emission Color'],'default_value',(1,.50,.03,1)) for q in(wp,hp)]; S_=[]; zt=2.45
    for x in(-1.72,-1.30,-.92,-.50,.50,.92,1.30,1.72): d_=abs(x)==.50; e=empty('st'); e.location=(x,0,0); box((0,0,zt/2),(.055,.12,zt),hl if d_ else wd,e,.004); S_.append(e)
    tp_=empty('tp'); box((0,0,zt+.03),(3.56,.13,.06),wd,tp_,.004); box((0,0,zt+.09),(3.56,.13,.055),wd,tp_,.004); hd_=box((0,0,2.12),(.95,.12,.14),hl,tp_,.004); box((0,0,.03),(1.22,.13,.06),wd).location=(-1.11,0,.03); box((1.11,0,.03),(1.22,.13,.06),wd); [box((0,0,2.30),(.05,.11,.24),wd,tp_)]
    sk=rough('skinq',(.50,.58,.50),(.55,.63,.55),1.2,.85,.05); SK=[box((sx*1.62,-.075,1.24),(.36,.02,2.44),sk) for sx in(-1,1)]; X_=cross((0,-.5,1.25),.95,RED(),90)
    if SHOT=='O': grit(F,[(.5+.25*i,(x,-.05,2.4),50,.8,(0,-.4,0),.10) for i,x in enumerate((-.5,.5,-.5,.5))]); crk=[tube(P_,.012,flat('crk',(.05,.03,.02),.9),None,20) for P_ in([(-.52,-.07,2.02),(-.47,-.075,2.08),(-.53,-.07,2.15),(-.46,-.072,2.21)],[(.47,-.07,2.0),(.53,-.075,2.07),(.47,-.07,2.13),(.54,-.072,2.2)])]
    def frame(t,f):
        k=t/T; gone(f); rk=rad((3.2 if SHOT=='N' else 7.5)*quiver(t*.55))*(1 if SHOT=='O' else ss((t-.3)/.5))
        for e in S_: e.rotation_euler=(0,rk,0); key(e,f,'rotation_euler')
        tp_.location=(sin(rk)*zt,0,0); key(tp_,f); [(setattr(o,'rotation_euler',(0,rk,0)),key(o,f,'rotation_euler')) for o in SK]
        a=ss((t-.55)/.15)*(1-.75*ss((t-1.25)/.15)) if SHOT=='N' else .5+.5*abs(sin(t*5)); b=0 if SHOT=='N' else .5+.5*abs(sin(t*5)); hp.inputs['Emission Strength'].default_value=(1.5 if SHOT=='N' else .75)*a; wp.inputs['Emission Strength'].default_value=.75*b; [q.inputs['Emission Strength'].keyframe_insert('default_value',frame=f) for q in(hp,wp)]; pop(X_,f,ss((t-.85)/.14) if SHOT=='O' else 0)
        camera(f,((.9-.5*k,-4.9+.3*k,1.45) if SHOT=='N' else (.35-.5*k,-4.0+.3*k,1.25)),(0,0,1.28),25,-3+4*k,1.2 if SHOT=='N' else 2.2,8)
elif SHOT=='P':       # open on both sides: the wall seen from its edge
    H=Rm(); H.e=R_=empty('room'); hero.parent=R_; wm=rough('wallq',(.36,.45,.38),(.40,.49,.42),1.2,.85,.05); wt=flat('trimw',(.74,.72,.67),.45); hm=rough('hallq',(.62,.52,.38),(.66,.56,.42),1.5,.9,.05); world_col((.5,.55,.6),.5); box((0,-2.0,-.06),(8,9,.12),planks('floorq',(.25,.145,.070),(.36,.22,.115)),R_); [box((sx*1.9,1.75,2.5),(3.7,.1,5),m_,R_) for sx,m_ in((-1,hm),(1,wm))]; box((0,.5+.62,2.5),(.14,1.24,5),wm,R_); box((0,0,3.55),(.14,1.0,2.9),wm,R_); [box((0,y_,1.05),(.18,.06,2.1),wt,R_,.004) for y_ in(.48,)]; box((0,0,2.11),(.19,1.0,.07),wt,R_,.004); lamp((-1.6,-2.6,2.3),110,1.3,(54,0,-32),(1,.92,.82)); lamp((1.9,-2.6,1.6),80,1.2,(70,0,40),(.82,.92,1)); shake(R_,F); flutter(F,.006)
    for i,(mk,p,v,te) in enumerate(((lambda:book(0,R0)[0],(-1.9,.05,1.5),(4.2,-.1,1.6),.1),(lambda:vase(R_),(1.9,.0,1.4),(-4.0,-.1,1.7),.25),(lambda:book(2,R0)[0],(1.9,.1,1.3),(-4.6,-.1,2.0),.45),(lambda:plate(R_),(-1.9,-.05,1.3),(4.6,-.1,1.8),.55),(lambda:book(6,R0)[0],(-1.9,.1,1.7),(4.4,-.1,1.2),.75),(lambda:tablelamp(R_),(1.9,.0,1.2),(-3.9,-.1,2.0),.8),(lambda:book(3,R0)[0],(1.9,.0,1.6),(-4.4,0,1.3),.02))): o=mk(); o.parent=R_; fall(o,te,p,v,F,.05,(3-i,4,2+i%3))
    A_=[farrow(RED(),.62) for _ in range(2)]; [setattr(o,'parent',R_) for o in A_]
    def frame(t,f): k=t/T; go(duck_st(t),f); pain(f,.9,.5); [aim_arrow(o,f,(sx*(1.02-.06*abs(sin(t*8))),-.35,1.95),(-sx,0,0),ss((t-.08)/.14)) for o,sx in zip(A_,(-1,1))]; camera(f,(.15-.25*k,-3.5+.2*k,1.25),(0,0,1.18),29,-3+5*k,2.2,8)
    duck_st=lambda t:stand(t,.14,la=(.14,-.20,1.52),ra=(-.12,-.22,1.55),look=(20,0,0),tor=(16,4*quiver(t),0),w=.20,x=0,y=.0,rz=12)
elif SHOT=='Q':       # in the doorway, close
    H=room(F,wn=None); flutter(F,.006)
    for i in range(9): o=book(i,R0)[0] if i%4 else vase(H.e,k=.9); o.parent=H.e; fall(o,.02+.13*i,(-1.25+R0.uniform(-.4,.9),-.5,R0.uniform(1.2,1.7)),(R0.uniform(-.25,.1),R0.uniform(3.6,4.6),R0.uniform(1.4,2.2)),F,.05,(R0.gauss(0,6),R0.gauss(0,4),R0.gauss(0,4)))
    grit(F,[(.2+.25*i,(-1.25,1.7,1.4),40,1.5,(0,-.4,.5),.15) for i in range(4)])
    def frame(t,f): k=t/T; q=quiver(t); go(stand(t,.14,la=(.16,-.34,1.50+.03*q),ra=(-.10,-.36,1.42+.03*q),look=(14,0,-22),tor=(10,6*q,-10),w=.22,x=-1.25,y=YB+.02,rz=0),f); pain(f,1,.5); camera(f,(-.85-.1*k,-.35+.1*k,1.45),(-1.25,2,1.34),27,5-7*k,2.6,7)
elif SHOT=='R':       # what hurts people: loose things
    H=room(F,lambda t:1.2,dw=None); bookcase(F,H.e,-.95,tip(.9,.8,8,80),thr=(10,40)); table(H.e,1.0,.5); tl=tablelamp(H.e); fall(tl,.35,(.9,.3,.80),(-1.4,-.9,1.6),F,.1,(2,-5,1)); vs=vase(H.e); fall(vs,.55,(.7,.2,.92),(-1.3,-1.0,1.8),F,.09,(4,-3,0)); [fall(book(i,R0,H.e)[0],.05+.16*i,(R0.uniform(-1,-.4),1.3,1.7),(R0.uniform(.5,1.2),-1.6,1.3),F,.04,(5,i%3,2)) for i in range(7)]; picture(H.e,.35,2.0,.5,.4,4,F,.4); flutter(F,.006)
    def frame(t,f): k=t/T; go(stand(t,.26,la=(.15,-.14,1.62),ra=(-.15,-.14,1.62),look=(26,0,0),tor=(22,5*quiver(t),10*sin(t*4)),w=.25,x=.05+.03*quiver(t),y=-.35,rz=-14),f); pain(f,.8,.5); camera(f,(.5-.35*k,-3.4+.3*k,1.05),(.02,0,1.02),28,-5+8*k,2.4,8)
elif SHOT=='S':       # the TV, then a lamp
    H=room(F,dw=None,wn=None,wall=((.50,.40,.28),(.56,.45,.32))); cb=flat('cabq',(.62,.60,.56),.5); box((.05,YB-.24,.30),(1.7,.42,.58),cb,H.e,.01); [box((.05+sx*.42,YB-.455,.30),(.78,.012,.50),flat('cabd',(.54,.52,.48),.5),H.e,.004) for sx in(-1,1)]; v=tv(H.e); tl=tablelamp(H.e); fall(tl,.62,(-.62,YB-.28,.60),(.25,-1.7,1.5),F,.10,(5,1,1)); grit(F,[(.62,(-.1,.85,.1),110,2.2,(0,-.6,.5),.25),(1.18,(-.5,.6,.1),60,2.0,(0,-.5,.4),.1)],(.6,.8,.85)); picture(H.e,-.5,1.95,.44,.56,5,F); picture(H.e,.62,2.0,.5,.4,2,F,.5)
    def frame(t,f):
        k=t/T; gone(f); u=max(0,t-.12); a=min(1,u/.5)**2; q=max(0,u-.32); v.location=(.12,YB-.30-.80*ss(u/.5),max(.10,.60-.5*9.8*q*q*1.1)); v.rotation_euler=(rad(84*a+1.5*quiver(t)*(u==0)),rad(3*a),rad(5*a)); key(v,f,'location','rotation_euler'); camera(f,(.45-.35*k,-1.75+.15*k,.95),(-.05,1.3,.70),26,-5+8*k,2.2+3*exp(-abs(t-.62)*9),8)
elif SHOT=='T':       # glass, and the bookcase
    H=room(F,lambda t:1.2,dw=None,wn=1.1); bookcase(F,H.e,-.15,tip(-.35,.78,10,86),thr=(10,36)); puff(F,.42,(-.15,.5,.0),10,1.0); shards(H.e,F,-.3,(1.1,YB-.05,1.5),(.45,.5),(-.5,-2.6,.4),80); H.pane.hide_render=True; grit(F,[(.42,(-.1,.3,.1),90,2.4,(0,-.4,.6),.4)])
    def frame(t,f): k=t/T; gone(f); camera(f,(.5-.3*k,-2.2+.1*k,.62),(-.05,.7,.72),23,-4+7*k,2.0+6*exp(-abs(t-.44)*9),8)
elif SHOT in 'UV':    # outside: it comes down right by the door
    day(160,(48,0,-30),4.2); fill(.6); e,O,br=front(F); hero.parent=None; TE=1.02 if SHOT=='U' else .22; bricks(F,None,TE,40 if SHOT=='U' else 80,(0,-1.0),z0=6.2,d=.5 if SHOT=='U' else 1.1,zf=.07); flutter(F,.006); shake(e,F,lambda t:1.3)
    if SHOT=='V': shards(None,F,.38,(0,0,4.0),(.5,.6),(0,-1.5,.2),90,zf=.03); O[2].hide_render=False; [puff(F,a_,(0,-1.1,.05),9,1.2,(.62,.50,.42),.45) for a_ in(1.1,1.6)]; grit(F,[(1.25+.2*i,(0,-1.0,.15),60,2.6,(0,-.5,.8),.3) for i in range(4)],(.46,.20,.12),size=(.006,.035)); A_=[farrow(RED(),1.0) for _ in range(2)]
    def frame(t,f):
        k=t/T
        if SHOT=='U': go(run(t,0,1.35-1.55*min(t,1.3),.13,0,2.0,14),f); fright(t,f,.9,.6,(0,.3*ss((t-.8)/.2))); camera(f,(.35-.2*k,-4.3+.3*k,1.05),(0,0,1.65),22,-3+5*k,2.2,9)
        else: q=ss((t-.15)/.3); go(blend(stagger(t,0,.05,0,1),stand(t,.18,la=(.20,-.22,1.60),ra=(-.16,-.25,1.58),look=(-10,0,0),tor=(-10,0,8),w=.22,x=0,y=.75,rz=0),q),f); scared(f,1,.9); [aim_arrow(o,f,(sx*.95,-1.0,3.0-.10*abs(sin(t*7))),(0,0,-1),ss((t-.75-.1*i)/.15)) for i,(o,sx) in enumerate(zip(A_,(-1,1)))]; camera(f,(-.45+.3*k,-6.4+.3*k,1.5),(0,0,2.15),24,3-5*k,2.8,10)
elif SHOT in 'WX':    # down, before it throws you
    H=room(F,lambda t:1.1,dw=None if SHOT=='X' else -1.25); table(H.e,1.35,.35) if SHOT!='X' else table(H.e,1.5,1.15); flutter(F,.006); ga=farrow(GRN(),.8); ga.parent=H.e; grit(F,[(.2*i,(R0.uniform(-.8,.8),.3,2.4),30,.4,(0,0,0),.3) for i in range(6)])
    if SHOT=='X': [hurl(book(i,R0,H.e)[0],.05+.2*i,((-1)**i*1.75,R0.uniform(.7,1.4),1.5),(-(-1)**i*R0.uniform(1.4,2.6),-.9,1.4)) for i in range(8)]; X_=empty('no'); pop(ga,0,0)
    def frame(t,f):
        k=t/T
        if SHOT=='W': q=ss((t-.35)/.42); go(blend(stagger(t,-.25,-.1,62,1,dz=.14),crawl(t*.25,-.15,-.1,62,low=.5,look=(-30,0,0)),q),f); fright(t,f,.8,.3); aim_arrow(ga,f,(.55,-.45,1.55-.05*abs(sin(t*6))),(0,0,-1),ss((t-.15)/.15)); camera(f,(.35-.3*k,-3.3+.35*k,1.0-.2*k),(-.02,0,.90-.28*q),25,-3+5*k,1.8,8)
        else: q=ss((t-.55)/.5)**1.4; go(blend(stagger(t,-.35,.1,40,1.4,dz=.12),prone(t,.25,-.15,.02,70,cover=.0),q),f); scared(f,1,.9); pop(X_,f,0); camera(f,(.55-.4*k,-3.3+.25*k,.85),(.05,0,.90-.45*q),25,5-9*k,2.4+4*exp(-abs(t-1.05)*8),8)
elif SHOT in 'YZb':   # cover, and hold on
    tx=.15; H=room(F,lambda t:1.1,dw=None if SHOT!='Y' else -1.9); tb=table(H.e,tx,.15,1.5,.95); flutter(F,.006); ga=farrow(GRN(),.75); ga.parent=H.e; lamp((tx-.1,-1.5,.55),16,.9,(84,0,4),(1,.93,.85),H.e); TH=[]
    if SHOT!='Z': bookcase(F,H.e,-.05,tip(.5 if SHOT=='Y' else -.9,.8,8,42 if SHOT=='Y' else 42),thr=(10,38),zf=.03) if SHOT=='b' else None
    for i in range(8): o=book(i,R0,H.e)[0] if i%3 else plate(H.e); hurl(o,.05+.17*i,(tx+(-1)**i*1.7,R0.uniform(.0,.7),1.7),(-(-1)**i*R0.uniform(1.7,2.6),-R0.uniform(.0,.3),1.5),.82 if i%3 else .05,(4,i%3,2)); TH.append(o)
    grit(F,[(.15*i,(tx+R0.uniform(-.5,.5),-.1,2.4),30,.4,(0,0,0),.3) for i in range(8)])
    sl=lambda t:.34*sin(t*3.4)*ss(t/.25) if SHOT=='b' else 0
    def under(t,x,low=1.0): return crawl(t*.01,x,.12,90,low=1.35,look=(-4,0,0),la=(x+.55,-.19,.40),ra=(x+.40,.18,.66),ph=.3)
    def frame(t,f):
        k=t/T; d_=sl(t); tb.location=(tx+d_,.15,0); key(tb,f)
        if SHOT=='Y': x=-1.05+.98*ss(t/1.5); go(crawl(t*1.3,x,.12,90,1,low=1.0,look=(-22,0,0)),f); fright(t,f,.8,.3); aim_arrow(ga,f,(-.95+.05*abs(sin(t*6)),-.55,.42),(1,0,0),.9*ss((t-.1)/.15)*(1-ss((t-1.3)/.2))); camera(f,(-.15+.1*k,-3.0+.25*k,.95),(-.05,.1,.72),25,-3+5*k,1.8,8)
        elif SHOT=='Z': go(hide_(t,tx-.10),f); fright(t,f,.8,.2); aim_arrow(ga,f,(tx+.18,-.62,1.3),(0,0,-1),1e-4); camera(f,(tx+.55-.15*k,-1.85+.12*k,.62),(tx+.02,.1,.45),25,3-5*k,1.8,6)
        else: go(hide_(t,tx-.10+d_),f); fright(t,f,.8,.25); aim_arrow(ga,f,(tx+d_+(.0),-.62,1.06),(1 if cos(t*3.4)>0 else -1,0,0),.9*abs(cos(t*3.4))**.4*ss((t-.25)/.15)); camera(f,(tx+.3-.35*k,-2.75+.15*k,.80),(tx,.1,.66),24,-3+5*k,1.8,8)
    def hide_(t,x): return crawl(t*.01,x,.12,90,low=1.25,look=(4,0,0),ra=(x+.60,-.17,.36+.01*quiver(t)),la=(x+.34,.14,.585),ph=.3)
elif SHOT=='a':       # the hand on the table leg
    H=room(F,lambda t:1.2,dw=None,wn=None); tb=table(H.e,.15,.15,1.5,.95); lamp((.2,-1.3,.6),14,.7,(84,0,4),(1,.93,.85),H.e); grit(F,[(.1*i,(.6,-.35,.9),26,.5,(0,-.2,0),.3) for i in range(8)],size=(.002,.007))
    def frame(t,f): k=t/T; x=.05; go(crawl(t*.01,x,.12,90,low=1.25,look=(4,0,0),ra=(x+.70,-.25,.42+.01*quiver(t)),la=(x+.34,.14,.585),ph=.3),f); [grip_(f)]; fright(t,f,.9,.2); camera(f,(1.30-.15*k,-1.25+.08*k,.55),(.72,-.12,.40),32,-4+6*k,2.0,5)
    grip_=lambda f:None
elif SHOT in 'ce':    # no table: an inside wall
    H=room(F,lambda t:1.1,dw=None,wn=2.0 if SHOT=='c' else None,x1=2.9); picture(H.e,-.95,1.95,.44,.56,5,F); flutter(F,.006); ga=farrow(GRN(),.8); ga.parent=H.e; grit(F,[(.2*i,(R0.uniform(-.8,.8),1.2,2.4),30,.4,(0,0,0),.3) for i in range(9)]); 
    def frame(t,f):
        k=t/T
        if SHOT=='c': q=ss((t-.55)/.5); go(blend(stagger(t,-.05,1.05-.0,-12,1,dz=.14),duck(t,-.05,1.52,-12),q),f); fright(t,f,.8,.3); aim_arrow(ga,f,(-.05,1.1,1.95-.05*abs(sin(t*6))),(0,0,-1),ss((t-1.0)/.15)); camera(f,(.45-.35*k,-1.9+.35*k,1.05),(.02,1.5,.90-.12*q),25,-3+5*k,1.8,8)
        else: go(duck(t,-.05,1.52,-20,1.3),f); pain(f,.7,.3); camera(f,(.45-.25*k,-.15,.85),(-.08,1.4,.72),27,4-6*k,2.0,6)
elif SHOT=='d':       # away from the glass
    H=room(F,dw=None,wn=.15); TE=.30; shards(H.e,F,TE,(.15,YB-.02,1.5),(.47,.52),(0,-2.6,.5),110); [(setattr(H.pane,'hide_render',f/FPS>=TE),H.pane.keyframe_insert('hide_render',frame=f)) for f in range(-1,F+2)]; X_=cross((.15,1.55,1.5),.85,RED(),90); X_.parent=H.e
    def frame(t,f): k=t/T; gone(f); pop(X_,f,ss((t-.40)/.13)); camera(f,(.6-.3*k,-1.35+.1*k,1.25),(.15,1.9,1.38),25,-4+6*k,2.0+3*exp(-abs(t-TE)*8),8)
elif SHOT in 'fg':    # in bed
    H=room(F,dw=None,wn=1.45,wall=((.26,.33,.46),(.30,.37,.50)),pics=False); b_=bed(.0,.85,0,col=(.72,.60,.34)); b_.parent=H.e; dress((.62,.64,.66),(.10,.13,.22)); waist(); pl=soft_((0,0,0),(.60,.42,.26),rough('pilw',(.80,.80,.78),(.86,.86,.84),4,.9,.3),H.e,.065); picture(H.e,-.55,1.95,.44,.56,5,F,.45 if SHOT=='f' else .2); grit(F,[(.2*i,(R0.uniform(-.5,.5),.9,2.4),36,.4,(0,0,0),.4) for i in range(8)]); lamp((0,-1.6,2.0),40,1.2,(52,0,0),(1,.95,.88),H.e); PZ=.50; soft_((0,.36,.62),(1.14,1.50,.40),rough('duvq',(.72,.56,.26),(.78,.62,.32),4,.9,.3),H.e,.10)
    if SHOT=='g': [hurl(book(i,R0,H.e)[0],.05+.2*i,((-1)**i*1.5,R0.uniform(.8,1.5),1.7),(-(-1)**i*R0.uniform(.9,1.7),-.3,1.3),.62 if i%2 else .04) for i in range(7)]
    def frame(t,f):
        k=t/T; q=quiver(t); P,m=prone(t,0,.72,PZ,180,cover=1,j=1.5); go((P,m),f); pain(f,.8,.2); h=m@P.get('head').to_translation(); u=ss((t-.10)/.35) if SHOT=='f' else 1; pl.location=(h.x+.5*(1-u)+.01*q,h.y+.02,h.z+.18+.35*(1-u)+.008*q); pl.rotation_euler=(rad(-6+3*q),rad(30*(1-u)+2*q),rad(3*q)); key(pl,f,'location','rotation_euler')
        camera(f,((1.25-.3*k,-2.15+.2*k,1.95) if SHOT=='f' else (.95-.3*k,.05,1.45)),((0,.75,.62) if SHOT=='f' else (0,1.45,.68)),25 if SHOT=='f' else 27,-4+6*k,1.8,8)
elif SHOT in 'hi':    # it stops. then it does not
    TE=.72; H=room(F,(lambda t:.03) if SHOT=='h' else (lambda t:.03+1.25*ss((t-TE)/.2)),dw=None); tb=table(H.e,.15,.15,1.5,.95); pd=pendant(H.e,.15,.15,.70); flutter(F,.004); lamp((.1,-1.5,.55),14,.9,(84,0,4),(1,.93,.85)); 
    for i in range(16): o=book(i,R0,H.e)[0]; o.location=(R0.uniform(-1.1,1.2),R0.choice((R0.uniform(-.75,-.45),R0.uniform(.9,1.6))),.03+.02*(i%3)); o.rotation_euler=(pi/2*(i%2),pi/2*(1-i%2),R0.uniform(0,6))
    motes(F,120,(1.4,1.4,1.2),(0,.3,1.2))
    def frame(t,f):
        k=t/T; q=1 if SHOT=='h' else max(0,t-TE); pd.rotation_euler=(0,rad(5*sin(t*3)*(1-.5*k)) if SHOT=='h' else rad(1.5*sin(t*3)+34*ss((t-TE)/.5)*sin((t-TE)*6.5)*(t>TE)),0); key(pd,f,'rotation_euler')
        if SHOT=='h': x=-.10+.30*ss(t/.9); go(crawl(t*.2,x,.10,82,low=1.0,look=(-34,0,-22*sin(t*2.4))),f); expr(f,mouth_open=.10,eyebrows_left_inner_up=.6,eyebrows_right_inner_up=.6); eyes(f,.25*sin(t*3),.1); camera(f,(.55-.25*k,-2.75+.2*k,.85),(.15,.1,.80),25,-1+2*k,.5,8)
        else: go(crawl(t*.01,.05-.15*ss((t-TE)/.3),.12,90,low=1.2,look=(-26+24*ss((t-TE)/.3),0,0),la=(.68,-.19,.36) if t>TE else None,ph=.3),f); fright(t,f,.5+.5*ss((t-TE)/.2),.1+.5*ss((t-TE)/.2),(0,.3)); camera(f,(-.25+.25*k,-2.95+.15*k,1.0),(.15,.1,1.02),24,2-5*k,.5+2.4*ss((t-TE)/.2),8)
s.cycles.transparent_max_bounces=32
for f in range(-1,F+2): frame(f/FPS,f)
after(); render(F,per)
