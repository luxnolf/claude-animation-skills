"""Through the ice, 29 shots.  python thin_ice.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]"""
import os,sys
ST=dict(A=0,B=.95,C=1.84,D=3.9,E=6.39,F=8.3,G=10.6,H=11.9,I=13.19,J=14.75,K=16.65,L=18.8,M=21.18,N=23.4,O=25.56,P=26.5,Q=27.68,R=29.4,S=31.12,T=33.1,U=35.28,V=37.43,W=40.1,X=42.84,Y=44.7,Z=46.92,a=48.9,b=50.08,c=51.75,end=53.3)
_k=list(ST); FRAMES={k:round(ST[_k[i+1]]*30)-round(ST[k]*30) for i,k in enumerate(_k[:-1])}
SHOT=sys.argv[1]; BLEND='skier.blend' if SHOT in 'UVWXYZa' else 'icer.blend'; HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'air.py')).read()); exec(open(os.path.join(HERE,'icestage.py')).read()); F=int(os.environ.get('LF',0)) or FRAMES[SHOT]; T=F/FPS; after=lambda:None
HAT=winterwear() if BLEND=='icer.blend' else None; RSH=REST['upperarm_l'].to_translation().z
def go_(P,m,f): put(P,f,m); (stick(HAT,P,m,'head',f) if HAT else None)
def out(turn=60,sun=(62,0,-48),e=3.6,snow=.5,hole=True,trees=True,arc=(20,160)): day(turn,sun,e); BG.inputs[1].default_value=.80; lake(snow,hole); (shoreline(arc=arc) if trees else None)
def dunk(t,y=-.30,dz=0,la=None,ra=None,look=(0,0,0),tor=(0,0,0),a=0,rz=0,kick=0,x=0,curl=.35):   # upright in the hole, chest against the edge; hands are given in the world, a = how far the legs have swung up
    piv=V((x,y,.04+dz+.015*sin(t*3))); m=M.Translation(piv)@M.Rotation(rad(rz),4,'Z')@M.Rotation(rad(a),4,'X')@M.Translation((0,0,-RSH)); iv=m.inverted(); L_=lambda p:tuple(iv@V(p)); la=la or (x+.27,y-.40,.06); ra=ra or (x-.27,y-.40,.06); ph=t*9
    P=body((0,0,0),tor,look,L_(la),L_(ra),(.14,-.10+kick*.26*sin(ph),ANK+.12),(-.14,.02-kick*.26*sin(ph),ANK+.12),curl=curl,flat=.0,el=[(1.0,-.25,RSH-.25),(-1.0,-.25,RSH-.25)],toes=[(.1,-.5,-.85),(-.1,-.5,-.85)]); return P,m
mouth=lambda P,m:m@P.get('head')@REST['head'].inverted()@V((0,-.21,TOP-.06))
def splash(ev,F,n=1,seed=5): W_=flat('spray',(.80,.90,.94),.12,em=.12); bits(ev,F,[W_],seed,(.004,.022),stretch=.5)
# ---------- the shots
if SHOT=='A':      # it gives way
    out(40,(60,0,-40),3.8,.52); cracks(F,te=-.12,v=9,n=12,L=3.4,r0=.55,w_=.020); mv=pool(F,1.6); slabs(F,.0,8,amp=.03); splash([(.24,(0,0,-.05),240,3.0,(0,0,2.6),.30),(.34,(0,0,-.05),170,2.2,(0,0,3.4),.22)],F); st_=steps((0,7),(0,.75),12)
    def frame(t,f): k=t/T; u=t+.25; z=-.15*u-2.0*u*u; q=ss(u/.25); go_(body((0,0,0),(-4,0,0),(10-16*q,0,0),(.50+.1*q,-.20,1.20+.50*q),(-.50-.1*q,-.16,1.10+.62*q),(.17,-.25*q,ANK+.18*q),(-.15,.12*q,ANK+.06*q),curl=.15,toes=[(.1,-.8,-.6),(-.1,-.8,-.6)]),M.Translation((0,0,z)),f); scared(f,1,.75); eyes(f,0,-.2); camera(f,(1.05-.15*k,-3.5+.2*k,.95),(0,0,.62-.32*k),27,-6+6*k,2.4,5)
    per=lambda t,f:mv(t,hit=.22,amp=.03)
elif SHOT=='B':    # and the water closes over him, seen from below
    fin=under(F); bubbles([(.0+.02*i,(.0,.0,-.5-.05*i),16,1.6,(0,0,-1.4),.22) for i in range(20)],F,(.006,.045)); motes(F)
    def frame(t,f): k=t/T; u=t+.12; z=-.55-1.9*(1-exp(-u*2.3)); go_(body((0,0,0),(-4,0,0),(-20,0,0),(.62,-.10,1.62+.1*sin(t*5)),(-.60,-.16,1.55),(.20,-.28+.2*sin(t*7),ANK+.24),(-.18,.10-.2*sin(t*7),ANK+.12),curl=.15,toes=[(.1,-.5,-.85),(-.1,-.5,-.85)]),M.Translation((0,0,z)),f); scared(f,1,.4); eyes(f,0,.3); camera(f,(.8-.3*k,-2.6,-3.0+.2*k),(0,0,-1.15-.35*k),24,8-14*k,2,6)
    after=fin
elif SHOT in 'CEF': # head up at the edge of the hole
    out(40 if SHOT!='E' else 70,(62,0,-42),3.6,.50); mv=pool(F,1.3 if SHOT=='C' else 1); slabs(F,0,6); flakes(F); cold(.12 if SHOT=='C' else .22); ts={'C':[(.12,1.1),(.55,1),(.95,1.1),(1.35,1),(1.75,1)],'E':[(.2,.9),(1.0,1)],'F':[(.55,1.5),(1.75,1.5)]}[SHOT]; frost(bpy.data.materials['clothes'],.10)
    splash([(.05,(.1,-.35,-.05),70,1.6,(0,0,1.0),.2),(.7,(-.2,-.25,-.05),40,1.4,(0,0,1.0),.2)] if SHOT=='C' else [(.1,(.1,-.3,-.05),16,.8,(0,0,.6),.2)],F); G_={}
    def frame(t,f):
        k=t/T
        if SHOT=='C': j=abs(sin(t*7.4)); P,m=dunk(t,-.05,-.17-.05*sin(t*6),(.44,-.42+.1*nz(t,5,1),-.02+.16*j),(-.44,-.38+.1*nz(t,5,2),.02+.14*abs(sin(t*6.6))),(-20+5*nz(t,5,3),6*nz(t,3,4),10*nz(t,2,5)),curl=.2); go_(P,m,f); scared(f,1,.55+.45*abs(sin(t*7.6)),blink(t,.9)); eyes(f,.2*sin(t*5),.05); camera(f,(.40-.3*k,-1.60+.12*k,.42),(0,-.06,.14),35,-7+10*k,2,4)
        elif SHOT=='E': q=ss((t-.2)/.7); P,m=dunk(t,-.26,-.06*(1-q),None,None,(-6-6*q,0,6*nz(t,1.5,1))); go_(P,m,f); scared(f,.7,.4+.3*abs(sin(t*4)),blink(t,1.1)); eyes(f,.15*sin(t*2),0); camera(f,(-1.35+.8*k,-3.5+.4*k,.95-.1*k),(0,-.25,.10),29,4-6*k,1,5)
        else: b=sin((t-.35)*2*pi/1.2); P,m=dunk(t,-.27,.012*b,None,None,(-8+3*b,0,0)); go_(P,m,f); q=.5-.5*b; c=max(blink(t,.3),.0); face(0,{'mouth-open':.12+.26*q,'mouth-compression':.0,'eyebrows-left-inner-up':.55,'eyebrows-right-inner-up':.55,'eye-left-closure':c+.12,'eye-right-closure':c+.12,'mouth-parling':.4*q},f); eyes(f,0,0); camera(f,(.32-.4*k,-1.42+.22*k,.38),(0,-.26,.265),37,-3+5*k,.8,3.6)
        G_[f]=mouth(P,m)
    per=lambda t,f:mv(t,0,-.1,.026 if SHOT=='C' else .012)
    after=lambda:breath(F,ts,lambda t:G_[int(t*FPS)],.24 if SHOT=='F' else .18,.13)
elif SHOT=='D':    # face under: what a gasp costs
    fin=under(F,5.0); bubbles([(.05+.09*i,(.02,-.18,-.62),7,.7,(0,-.7,.2),.02) for i in range(int(T/.09))],F,(.004,.026)); motes(F,200); fill(.8,(75,0,-10),(.6,.95,1)); cold(.2)
    def frame(t,f): k=t/T; P=body((0,0,0),(4,0,0),(-6+6*nz(t,3,1),4*nz(t,3,2),8*nz(t,2,3)),(.50,-.30+.1*sin(t*4),1.55),(-.46,-.34-.1*sin(t*4),1.50),(.17,-.18+.18*sin(t*6),ANK+.2),(-.17,.05-.18*sin(t*6),ANK+.12),curl=.25,toes=[(.1,-.5,-.85),(-.1,-.5,-.85)]); go_(P,M.Translation((0,0,-2.22+.05*sin(t*3))),f); scared(f,1,.75+.15*nz(t,7,1),blink(t,.6,1.7)); eyes(f,0,.15); camera(f,(-.45+.5*k,-1.28+.05*k,-1.02+.14*k),(0,-.02,-.56),32,8-13*k,1.8,4)
    after=fin
elif SHOT in 'GJ': # ahead: thin dark ice. behind: his own footprints
    out(60,(56,0,-30 if SHOT=='G' else 150),3.6,.44 if SHOT=='G' else .40,arc=(-160,-20) if SHOT=='G' else (20,160)); mv=pool(F); slabs(F,0,6); red=glow('red',(.85,.015,.01),.9); gr=glow('gr',(.02,.62,.13),1.0); steps((0,9.5),(0,.85),17); A_=[arrow(red if SHOT=='G' else gr,.42) for _ in range(1 if SHOT=='G' else 4)]
    def frame(t,f):
        k=t/T
        if SHOT=='G': go_(*dunk(t,-.28,0,None,None,(0,0,18*sin(t*3.4))),f); expr(f); eyes(f,0,0); z=ss((t-.35)/.2); aim_arrow(A_[0],f,(0,-1.25-.06*sin(t*8),.14),(0,-1,.0),4.2*z); camera(f,(.7-.35*k,2.3-.2*k,2.7),(0,-.8,.0),29,-5+7*k,1,6)
        else:
            go_(*dunk(t,.28,0,(-.27,.68,.06),(.27,.68,.06),(0,0,0),rz=180),f); expr(f); eyes(f,0,0)
            for i,o in enumerate(A_): aim_arrow(o,f,(0,1.35+1.5*i+.05*sin(t*7),.14),(0,1,0),3.6*ss((t-.25-.18*i)/.22))
            camera(f,(-.75+.4*k,-2.2+.5*k,2.9-.1*k),(0,1.5,.0),28,5-7*k,.9,8)
    per=lambda t,f:mv(t,0,-.2 if SHOT=='G' else .2)
elif SHOT=='H':    # he leans on it, and it breaks
    out(60,(62,0,-42),3.6,.55); mv=pool(F,1.5,1.25); slabs(F,0,5); TE=.55; cracks(F,(0,-.75),TE-.12,8,7,1.1,5,.012); ed=bpy.data.materials['edge']; pl=[]; R=random.Random(8)
    for i in range(3): x=-.42+.42*i; v=[(x-.21,-.52,0),(x+.20,-.50,0),(x+.24,-.98-.06*i,0),(x-.02,-1.06,0),(x-.23,-.96,0)]; v=v+[(a,b,-.10) for a,b,_ in v]; o=mesh('pl',[(a-x,b+.75,c) for a,b,c in v],[(0,1,2,3,4),(9,8,7,6,5)]+[(j,5+j,5+(j+1)%5,(j+1)%5) for j in range(5)],icemat(.55,'icep') if not i else bpy.data.materials['icep']); pl.append((o,x))
    splash([(TE+.08,(0,-.7,-.05),120,2.0,(0,-.4,1.6),.28)],F)
    def frame(t,f):
        k=t/T; u=max(0,t-TE); d=ss(u/.22)
        for i,(o,x) in enumerate(pl): o.location=(x+.06*(i-1)*d,-.75-.05*d,.012-.16*d+.05*exp(-u*2)*sin(u*12+i)*d); o.rotation_euler=(rad(-(34+10*i)*d*(1-.4*ss((u-.3)/.5))),rad(14*(i-1)*d),0); key(o,f,'location','rotation_euler')
        go_(*dunk(t,-.30-.22*d,.12*(1-d)-.12*d,(.30,-.86-.1*d,.08-.12*d),(-.30,-.84-.1*d,.08-.10*d),(4-14*d,0,0),(12,0,0)),f); scared(f,.4+.6*d,.2+.6*d); eyes(f,0,-.2); camera(f,(.95-.3*k,-2.9+.1*k,.72),(0,-.55,.10),30,5-8*k,1.2+4*d*exp(-u*4),5)
    per=lambda t,f:mv(t,0,-.4,.02,TE)
elif SHOT=='I':    # he turns round
    out(60,(60,0,-120),3.6,.46); mv=pool(F,1.3); slabs(F,0,6); steps((0,9.5),(0,.85),17); splash([(.2*i,(.2*(-1)**i,0,-.05),14,1.0,(0,0,.8),.15) for i in range(6)],F)
    def frame(t,f): k=t/T; q=ss((t-.05)/.95); a=180*q; c=lambda s_:(s_*.42*cos(rad(a))+.33*sin(rad(a))*1,s_*.42*sin(rad(a))-.33*cos(rad(a)),.0+.05*abs(sin(t*8+s_))); go_(*dunk(t,-.10+.22*q,-.05,c(1),c(-1),(0,0,28*sin(pi*q)),rz=a),f); scared(f,.5,.35); eyes(f,.2,0); camera(f,(1.5-1.1*k,-1.5-.3*k,2.6),(0,.35*k,.0),27,10-14*k,1,6)
    per=lambda t,f:mv(t,0,0,.022)
elif SHOT=='K':    # wet hands, slick edge
    out(60,(64,0,-42),3.6,.60); mv=pool(F); slabs(F,0,4); frost(bpy.data.materials['clothes'],.12); cold(.2); G_={}; ts=[(.35,1.1),(1.2,1.1)]; wt=flat('drip',(.35,.55,.62),.04,coat=1); [setattr(ball((x+.02*i,-.88+.09*i,.002),.03+.012*(i%3),wt,None,(1.4,1,.16),20),'visible_shadow',False) for x in(-.30,.24) for i in range(5)]
    def frame(t,f):
        k=t/T; u=t%1.08; g=ss(u/.30)*(1-ss((u-.42)/.42)); lift=.13*g; r=.62+.26*(ss(u/.22))-.34*ss((u-.42)/.45); P,m=dunk(t,-.29,-.04+lift,(.27,-.29-r*.72,.055),(-.27,-.27-r*.72,.055),(4-14*g,0,0),(6*g,0,0),curl=.55); go_(P,m,f); pain(f,.75*g+.15,.25+.35*(1-g)); eyes(f,0,-.2); G_[f]=mouth(P,m); camera(f,(.62-.3*k,-1.95+.15*k,.52),(0,-.5,.10),33,-5+7*k,1.3,4)
    per=lambda t,f:mv(t,0,-.2,.02); after=lambda:breath(F,ts,lambda t:G_[int(t*FPS)],.18,.13)
elif SHOT in 'LM': # from below: heavy legs hang; then they swing up and kick
    fin=under(F,6.0); motes(F,160); bubbles([(.1*i,(.1*(-1)**i,.1,-1.5 if SHOT=='L' else -.6),4 if SHOT=='L' else 11,.5,(0,.3 if SHOT=='M' else 0,-.1),.12) for i in range(int(T/.1))],F,(.004,.022)); red=glow('red',(.85,.015,.01),.9); up=glow('up',(.02,.42,.85),1.1); A_=[arrow(red,.30) for _ in range(2)] if SHOT=='L' else [arrow(up,.32)]; fill(1.2,(80,0,70),(.6,.95,1))
    def frame(t,f):
        k=t/T
        if SHOT=='L':
            P,m=dunk(t,-.34,-.02+.05*sin(t*5),None,None,(-6,0,0),a=4+3*sin(t*2)); go_(P,m,f); [aim_arrow(o,f,(.02,-.12+sx*.62,-.75+.03*sin(t*6)),(0,0,-1),1.9*ss((t-.45)/.25)) for o,sx in zip(A_,(-1,1))]; camera(f,(3.0-.2*k,-1.2+.5*k,-1.1),(0,-.10,-.72),25,-4+6*k,1,7)
        else:
            q=ss((t-.1)/.85); P,m=dunk(t,-.34-.10*ss((t-1.2)/.8),-.03+.05*q,None,None,(-10*q,0,0),a=4+70*q+4*sin(t*4)*q,kick=.35+.65*q); go_(P,m,f); aim_arrow(A_[0],f,(.05,.50,-.84),(0,-.93,.36),2.6*ss((t-1.0)/.25)*(1+.05*sin(t*9))); camera(f,(3.0-.3*k,-.6+.6*k,-1.0),(0,.18,-.50),25,-3+6*k,1.2,7)
        expr(f); eyes(f,0,0)
    after=fin
elif SHOT=='N':    # up and out
    out(60,(62,0,-42),3.6,.52); mv=pool(F,1.6); slabs(F,0,5); frost(bpy.data.materials['clothes'],.15); cold(.2); splash([(.09*i,(.14*(-1)**i,.40,-.02),24,1.6,(0,.4,1.9),.12) for i in range(16)],F)
    def frame(t,f):
        k=t/T; q=ss(t/1.75); w_=.5+.5*sin(t*9); y=-.34-1.02*q; z=-.03+.11*ss(t/.9); a=62+27*ss(t/1.1); r=lambda s_:(s_*.30,y-.46-.16*(s_*sin(t*6)>0)*abs(sin(t*6)),.055); go_(*dunk(t,y,z,r(1),r(-1),(-26,0,5*sin(t*6)),(0,0,4*sin(t*6)),a=a,kick=1-.6*q),f); pain(f,.7,.45); eyes(f,0,0); camera(f,(1.35-.5*k,-3.5+.1*k,.62),(0,-.95-.35*k,.08),29,-5+8*k,1.3,5)
    per=lambda t,f:mv(t,0,.3,.035)
elif SHOT in 'OPQR': # on the ice
    out(60,(60,0,-42),3.7,.50,arc=(20,160)); mv=pool(F); slabs(F,0,6); frost(bpy.data.materials['clothes'],.22); cold(.2); wt=None; pud=None if 1 else mesh('pud',[((.34+.12*noise.noise((cos(a)*2,sin(a)*2,1)))*cos(a),-1.25+(.95+.2*noise.noise((cos(a)*2,sin(a)*2,5)))*sin(a),.0028) for a in np.linspace(0,2*pi,60)[:-1]],[tuple(range(59))],wt); G_={}; ts=[]
    prone=lambda x,y,roll=0,z=.150,rz=0:M.Translation((x,y,z))@M.Rotation(rad(rz),4,'Z')@M.Rotation(rad(roll),4,'Y')@M.Rotation(rad(90),4,'X')@M.Translation((0,0,-.95)); LY=-1.45
    if SHOT=='O':
        ts=[(.05,1.1),(.5,1.1)]
        def frame(t,f): k=t/T; m=prone(0,LY); P=body((0,0,0),(-22-2*sin(t*7),0,0),(-62,0,10*sin(t*2)),(.42,-.02,1.55),(-.40,-.02,1.50),(.18,.0,ANK),(-.18,.05,ANK),curl=.2,el=[(.9,.05,1.25),(-.9,.05,1.25)],kn=[(.2,-2.5,.5),(-.2,-2.5,.5)],toes=[(.1,.4,-.9),(-.1,.4,-.9)]); go_(P,m,f); face(0,{'mouth-open':.45+.25*sin(t*8),'mouth-corner-puller':.45,'eyebrows-left-up':.6,'eyebrows-right-up':.6,'eye-left-closure':blink(t,.4),'eye-right-closure':blink(t,.4)},f); eyes(f,0,0); G_[f]=mouth(P,m); camera(f,(.55-.3*k,-4.05+.1*k,.42),(0,-2.2,.20),36,-4+5*k,1,4)
    elif SHOT=='P':
        cracks(F,(0,-1.75),.42,7,11,1.7,4,.016); red=glow('red',(.85,.015,.01),.9); A_=[arrow(red,.30) for _ in range(2)]
        def frame(t,f): k=t/T; q=keys(t,[(0,.50),(.35,.40),(.62,.33),(1.2,.36)]); go_(*stand(t,q,(.46,-.44,.95+.2*k),(-.46,-.40,.92+.2*k),(14-24*ss((t-.45)/.2),0,0),(26-8*k,0,0),w=.17,y=-1.72),f); scared(f,ss((t-.4)/.2),.5*ss((t-.4)/.2)); eyes(f,0,-.3); [aim_arrow(o,f,(x,-1.80,.62),(0,0,-1),1.7*ss((t-.35)/.18)) for o,x in zip(A_,(-.44,.44))]; camera(f,(1.0-.3*k,-4.4+.2*k,.62),(0,-1.7,.48),28,4-6*k,1.4+2*exp(-abs(t-.45)*8),5)
    elif SHOT=='Q':
        up=glow('up',(.02,.42,.85),1); A_=[arrow(up,.20) for _ in range(8)]
        def frame(t,f):
            k=t/T; m=prone(0,LY,0,.150,0); P=body((0,0,0),(-6,0,0),(-24,0,55),(.52,.10,1.58),(-.52,.10,1.50),(.26,.02,ANK),(-.26,.02,ANK),curl=.12,el=[(.95,.1,1.2),(-.95,.1,1.2)],kn=[(.2,-2.5,.5),(-.2,-2.5,.5)],toes=[(.4,.4,-.8),(-.4,.4,-.8)]); go_(P,m,f); expr(f,mouth_open=.2,eye_left_closure=blink(t,.7),eye_right_closure=blink(t,.7)); eyes(f,0,0)
            for i,o in enumerate(A_): sx=1 if i%2 else -1; yy=-2.25+.52*(i//2); aim_arrow(o,f,(sx*(.42+.10*((i//2)==0)),yy,.62),(0,0,-1),1.35*ss((t-.2-.08*(i//2))/.2)*(1+.05*sin(t*8+i)))
            camera(f,(1.9-.5*k,-4.1+.3*k,1.55),(0,-1.45,.16),27,-5+7*k,.8,6)
    else:
        def frame(t,f): k=t/T; a=-330*ss(t/1.9)-20*k; x=.215*rad(-a); m=prone(x,LY+.0*k,-a,.165+.025*abs(sin(rad(a)*2)),0); P=body((0,0,0),(0,0,5*sin(t*4)),(-4,0,0),(.12,-.05,2.02),(-.12,-.05,2.0),(.10,.02,ANK),(-.10,.02,ANK),curl=.35,el=[(.45,.1,1.7),(-.45,.1,1.7)],kn=[(.2,-2.5,.5),(-.2,-2.5,.5)],toes=[(.1,.2,-1),(-.1,.2,-1)]); go_(P,m,f); pain(f,.35,.25); eyes(f,0,0); camera(f,(-1.5+1.3*k,-4.0,1.25),(.35+.45*k,-1.35,.12),27,5-8*k,1.3,6)
    per=lambda t,f:mv(t); after=lambda:breath(F,ts,lambda t:G_[int(t*FPS)],.18,.13) if ts else None
elif SHOT=='S':    # fingers that no longer close
    out(60,(62,0,-42),3.6,.56); mv=pool(F); cold(.42); frost(bpy.data.materials['skin'],.16); frost(bpy.data.materials['clothes'],.25); flakes(F,120,(1.5,1.5,1),(0,-.8,.6),r=.004)
    def frame(t,f):
        k=t/T; c=.55+.16*sin(t*2.2)*(1-k)+.02*nz(t,18,1); P,m=dunk(t,-.29,-.04,(.20,-.78,.075+.006*nz(t,17,2)),(-.24,-.70,.06+.005*nz(t,17,3)),(12,0,0),curl=c); go_(P,m,f); pain(f,.4,.2); eyes(f,0,-.3); h=m@P.get('hand_l').to_translation(); camera(f,(h.x+.30-.25*k,h.y-.62+.04*k,h.z+.32),(h.x-.02,h.y-.07,h.z+.03),40,-7+10*k,1,3.6)
    per=lambda t,f:mv(t)
elif SHOT=='T':    # running out of time
    out(20,(74,0,-30),2.4,.50); BG.inputs[1].default_value=.55; mv=pool(F,.6); slabs(F,0,6); cold(.45); frost(bpy.data.materials['clothes'],.35); frost(bpy.data.materials['brows'],.6) if 0 else None; flakes(F,260,(2.2,2.2,1.6),(0,-.6,.9)); G_={}; ts=[(.5,.7),(1.5,.6)]
    def frame(t,f): k=t/T; q=ss(t/1.9); P,m=dunk(t,-.29,-.03-.07*q,(.30,-.82,.055),(-.30,-.80,.055),(16*q+2,14*q,0),(4,0,0)); go_(P,m,f); b=max(.25+.62*q,blink(t,.4)); face(0,{'mouth-open':.18,'eye-left-closure':b,'eye-right-closure':b,'eyebrows-left-inner-up':.7,'eyebrows-right-inner-up':.7,'mouth-retraction':.25},f); eyes(f,0,-.2); G_[f]=mouth(P,m); camera(f,(-.45+.35*k,-1.75-.35*k,.48+.15*k),(0,-.36,.14),34,-3+4*k,.7,4)
    per=lambda t,f:mv(t); after=lambda:breath(F,ts,lambda t:G_[int(t*FPS)],.16,.12)
elif SHOT in 'UV': # Norway, 1999
    dress((.62,.30,.02),(.03,.05,.12)); day(80,(58,0,-50 if SHOT=='U' else -30),4.2); BG.inputs[1].default_value=.85; sn=rough('snowf',(.70,.75,.83),(.84,.87,.93),.8,.85,.35); sl=lambda x,y:(.26*(y) if y>-1.5 else .26*-1.5+.05*(y+1.5))+.22*noise.noise((x*.22,y*.22,1.3))+.05*noise.noise((x*1.1,y*1.1,2.2)); ys=np.r_[np.linspace(-9,24,150),np.linspace(26,90,24)]; X,Y=np.meshgrid(np.linspace(-26,26,150),ys); g=grid('slope',X,Y,sn); z=np.array([[sl(x,y) for x in X[0]] for y in Y[:,0]]); g.data.vertices.foreach_set('co',np.stack([X,Y,z],-1).ravel())
    pinemats((.035,.085,.035),.8); T_=[pine(9,s_,1,.42,'p%d'%s_) for s_ in(1,2,3)]; R=random.Random(6); plant(T_,[(x,y,sl(x,y)-.1) for x,y in((R.choice((-1,1))*R.uniform(4.0,19),R.uniform(4,34)) for _ in range(44))],6,(.5,1.1)); sk=flat('ski',(.62,.03,.03),.25,coat=1); S_=[]
    for i in range(2): o=mesh('ski',[(sx*w_,y,z+h) for y,z,w_ in((-.98,.13,.030),(-.90,.065,.042),(-.78,.015,.045),(-.5,0,.040),(0,0,.034),(.5,0,.040),(.80,0,.043),(.86,0,.040)) for sx in(-1,1) for h in(0,.014)],[(a*4+i0,a*4+i1,a*4+4+i1,a*4+4+i0) for a in range(7) for i0,i1 in((0,1),(1,3),(3,2),(2,0))]+[(0,1,3,2),(28,29,31,30)],sk); S_.append(o)
    pol=[]; pm_=flat('pole',(.08,.08,.09),.3,.6)
    for i in range(2): e=empty('pole'); cyl((0,0,.08),(0,0,-1.08),.008,pm_,e,8); ring((0,0,-1.0),.045,.006,pm_,e,'z',20); e.rotation_mode='QUATERNION'; pol.append(e)
    if SHOT=='V':   # the stream at the foot of the slope, frozen over
        ic=icemat(.62,'stream'); mesh('str',[(x,(yy:=(-4.9+.6*sin(x*.35))*(1-w)+(-2.0+.5*sin(x*.3+1))*w),sl(x,yy)+.045*sin(pi*w)-.012) for x in np.linspace(-14,14,160) for w in np.linspace(0,1,16)],[(16*i+j,16*i+16+j,16*i+17+j,16*i+j+1) for i in range(159) for j in range(15)],ic,None,True)
    yp=(lambda t:13.5-5.2*t) if SHOT=='U' else (lambda t:8.2-3.7*t-.25*t*t); xp=lambda t:.95*sin(t*1.7+(.4 if SHOT=='U' else 1.8)); W_=flat('pow',(.90,.93,.98),.8,em=.15); bits([(.05*i,(xp(.05*i),yp(.05*i)+.5,sl(xp(.05*i),yp(.05*i))+.04),9,1.1,(.5*cos(.05*i*1.7),1.0,.9),.10) for i in range(int(T/.05))],F,[W_],size=(.006,.028),stretch=0,drag=1.2)
    def frame(t,f):
        k=t/T; x,y=xp(t),yp(t); vx=(xp(t+.05)-xp(t-.05))/.1; sp_=5.2 if SHOT=='U' else 3.7+.5*t; rz=math.degrees(math.atan2(vx,sp_)); pt=14.5 if y>-1.2 else 3; w_=0 if SHOT=='U' else ss((t-1.75)/.5); z=sl(x,y); rl=-vx*8+26*w_*sin(t*8); up=.035
        if SHOT=='V': # skis ride on top of whatever is under them: slope, bank or bulging ice
            q=ss((-.4-y)/1.0); pt+=(math.degrees(math.atan((sl(x,y+.8)-sl(x,y-.8))/1.6))-pt)*q; up+=q*(max(sl(x,y+d)+(.04 if y+d<-1.7 else 0)-z-d*math.tan(rad(pt)) for d in np.linspace(-.9,.9,13))+.16*abs(sin(rad(rl))))
        m=M.Translation((x,y,z+up))@M.Rotation(rad(rz),4,'Z')@M.Rotation(rad(pt),4,'X')@M.Rotation(rad(rl),4,'Y')
        P=body((0,0,0),(24+8*w_,0,0),(-22,0,0),(.40+.18*w_,-.42,.98+.38*w_),(-.40-.2*w_,-.42,.98+.30*w_),(.14,.10,ANK+.22),(-.14,.10,ANK+.22),curl=.9,kn=[(.2,-2.5,.6),(-.2,-2.5,.6)],toes=[(.0,-1,-.32),(-.0,-1,-.32)]); m=m@M.Translation((0,-.08,-.20)); put(P,f,m); scared(f,.9*w_,.5*w_) if w_>0 else expr(f,mouth_corner_puller=.4,eye_left_slit=.3,eye_right_slit=.3); eyes(f,0,0)
        for o,sd,sx in zip(S_,'lr',(1,-1)): q=(m@M.Translation((sx*.14,.03,.185))); o.rotation_mode='QUATERNION'; o.location=q.to_translation(); o.rotation_quaternion=q.to_quaternion(); key(o,f,'location','rotation_quaternion')
        for e,sd,sx in zip(pol,'lr',(1,-1)): h=m@P.get('hand_'+sd); e.location=h.to_translation()+h.to_quaternion()@V((0,.07,0)); e.rotation_quaternion=m.to_quaternion()@Q((1,0,0),rad(-48))@Q((0,1,0),rad(sx*-10)); key(e,f,'location','rotation_quaternion')
        if SHOT=='U': camera(f,(2.2-1.4*k,y-5.6,z+.75+.2*k),(x*.7,y,z+.95),27,-5+8*k,1.6,6)
        else: camera(f,(2.7-.6*k,-7.6+.3*k,sl(0,-3.4)+1.35),(x*.6,y-.4,z+.62),24,4-6*k,1.4+2*w_,8)
elif SHOT in 'WX': # held under the ice, beside a pocket of air
    dress((.62,.30,.02),(.03,.05,.12)); fin=under(F,4.6,(.010,.060,.095),-1.55,hole=False); motes(F,260,(3,3,.7),(0,0,-.8)); cold(.35 if SHOT=='W' else .5); fill(1.0,(60,0,-20),(.55,.85,1)); lamp((-.3,-.5,-.17),12 if SHOT=='W' else 16,.7,(0,0,0),(.6,.92,1)); ap=flat('topair',(.66,.92,.98),.05,em=.12,emc=(.45,.8,.9)); PB(ap).inputs['Alpha'].default_value=.6; a_=ball((.05,-.72,-.12),1,ap,None,(.34,.24,.055)) if SHOT=='W' else None; bubbles([(.25*i,(.02,-.86,-.36),6,.35,(0,0,.1),.03) for i in range(int(T/.25))],F,(.004,.02)); R=random.Random(3)
    for i in range(26): b_=ball((R.gauss(0,1.2),R.gauss(-.3,1.1),-.135),R.uniform(.02,.09),ap,None,(1,1,.22),20); b_.visible_shadow=False
    if SHOT=='W': bubbles([(.09*i,(.0,-.80,-.42),5,.25,(0,-.15,.1),.02) for i in range(int(T/.09))],F,(.004,.018),7)
    def frame(t,f):
        k=t/T; dr=.03*sin(t*1.6); m=M.Translation((.03*sin(t),dr,-.44+.02*sin(t*2)))@M.Rotation(rad(-90+(6 if SHOT=='W' else 3)),4,'X')@M.Rotation(rad(180),4,'Z')@M.Translation((0,0,-.95)); m=M.Translation((.03*sin(t),dr,-.47+.02*sin(t*2)))@M.Rotation(rad(180),4,'Z')@M.Rotation(rad(-84),4,'X')@M.Translation((0,0,-.95))
        up_=1 if SHOT=='W' else 0; P=body((0,0,0),(4,0,0),(-10,0,6*sin(t*1.3)),(.34,-.30*up_-.02+.03*sin(t*2),.95+.62*up_),(-.42,-.04+.03*sin(t*1.7),1.0),(.18,-.05+.03*sin(t*1.5),ANK),(-.16,.03-.03*sin(t*1.4),ANK),curl=.25,toes=[(.1,-.4,-.9),(-.1,-.4,-.9)]); put(P,f,m)
        if SHOT=='W': scared(f,.75,.25,blink(t,.8,1.9)); eyes(f,.15*sin(t*2),0)
        else: b=ss((t-.35)/.7); face(0,{'mouth-open':.10,'eye-left-closure':min(1,.25+.75*b),'eye-right-closure':min(1,.25+.75*b),'eyebrows-left-inner-up':.4*(1-b),'eyebrows-right-inner-up':.4*(1-b)},f); eyes(f,0,0)
        hd=m@P.get('head')@REST['head'].inverted()@V((0,-.05,TOP+.05))
        if SHOT=='W': camera(f,(1.9-.4*k,-.75+.55*k,-.98),(0,-.40,-.40),27,-7+10*k,.9,6)
        else: camera(f,(hd.x+.62-.10*k,hd.y+.34-.08*k,hd.z+.07),(hd.x,hd.y+.03,hd.z-.01),32,6-7*k,.5,4)
    after=fin
elif SHOT=='Y':    # her heat, draining away
    world_col((.010,.028,.060),1); hs=[]
    for nm in('clothes','skin','shoes','hair'):
        mm=flat('th_'+nm,(.01,.01,.02),.8); t_=mm.node_tree; fc=t_.nodes.new('ShaderNodeLayerWeight'); fc.inputs[0].default_value=.45; g=t_.nodes.new('ShaderNodeNewGeometry').outputs['Position']; sp=t_.nodes.new('ShaderNodeVectorMath'); sp.operation='DISTANCE'; t_.links.new(g,sp.inputs[0]); sp.inputs[1].default_value=(0,0,.30); a1=t_.nodes.new('ShaderNodeMath'); a1.operation='MULTIPLY_ADD'; t_.links.new(sp.outputs['Value'],a1.inputs[0]); a1.inputs[1].default_value=.55; t_.links.new(fc.outputs['Facing'],a1.inputs[2]); a2=t_.nodes.new('ShaderNodeMath'); t_.links.new(a1.outputs[0],a2.inputs[0]); hs.append(a2.inputs[1]); t_.links.new(ramp(t_,a2.outputs[0],[(0,(1,.80,.30)),(.16,(1,.30,.03)),(.36,(.65,.03,.10)),(.58,(.16,.03,.36)),(.82,(.015,.07,.34)),(1,(.006,.03,.12))]),PB(mm).inputs['Emission Color']); PB(mm).inputs['Emission Strength'].default_value=1.0
        for o in HERO:
            if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name==nm: o.data.materials[0]=mm
    for f in range(-1,F+2):
        v_=-.22+.70*ss((f/FPS-.15)/1.75)
        for q in hs: q.default_value=v_; q.keyframe_insert('default_value',frame=f)
    motes(F,200,(2.5,2.5,2.5),(0,.3,0)); PB(bpy.data.materials['mote']).inputs['Emission Color'].default_value=(.10,.25,.6,1); hide([o for o in HERO if o.name.startswith('eye')]) 
    def frame(t,f): k=t/T; put(floaty(t,(-8,0,10),.8,3),f,spin((0,0,0),6,-6+8*k,14-22*k)); expr(f,eye_left_closure=1,eye_right_closure=1); eyes(f,0,0); camera(f,(.5-.7*k,-2.35+.45*k,.12),(0,0,.12),29,-4+6*k,.6,8)
elif SHOT in 'Za': # nine hours later
    dress((.42,.55,.60),(.42,.55,.60)); world_col((.55,.7,.85),.18 if SHOT=='Z' else .35); wl=flat('wallh',(.30,.42,.44),.7); box((0,2.6,1.5),(9,.1,4),wl); box((0,0,-.05),(9,9,.1),tiles('flh',(.42,.46,.47),(.38,.42,.43),.6,.6,(.25,.28,.29),.25,0,.006)); sh=rough('sheet',(.62,.68,.72),(.72,.77,.80),5,.9,.5); fr_=brushed('bedf',(.6,.62,.64),.3); box((0,0,.66),(.95,2.15,.18),sh,None,.05); box((0,0,.50),(.90,2.1,.08),fr_,None,.02); [cyl((x,y,0),(x,y,.5),.022,fr_) for x in(-.40,.40) for y in(-.95,.95)]; soft_((0,.86,.80),(.62,.38,.13),flat('pil',(.80,.83,.85),.9),None,.05)
    X,Y=np.meshgrid(np.linspace(-.56,.56,60),np.linspace(-1.08,.36,70)); bl=grid('blank',X,Y,rough('blk3',(.10,.30,.42),(.14,.38,.50),9,.95,.6)); z=np.array([[.775+.24*exp(-(x/.27)**2)*(1 if y>-.95 else .7)+.012*noise.noise((x*9,y*7,0))+.17*exp(-((y+.86)/.16)**2)*exp(-(x/.27)**2)-.30*ss((abs(x)-.44)/.12) for x in X[0]] for y in Y[:,0]]); bl.data.vertices.foreach_set('co',np.stack([X,Y,z],-1).ravel())
    mon=box((-1.35 if SHOT=='Z' else -.9,1.9,1.65),(.62,.10,.44),flat('monb',(.05,.055,.06),.4),None,.02); cyl((-1.35 if SHOT=='Z' else -.9,1.9,0),(-1.35 if SHOT=='Z' else -.9,1.9,1.45),.025,fr_); gl_=glow('grn',(.05,.95,.35),3); X0=mon.location.x; tube([(X0-.27+.54*u,1.845,1.68+(.13*exp(-((u*4%1-.5)/.05)**2)-.05*exp(-((u*4%1-.62)/.04)**2))) for u in np.linspace(0,1,260)],.005,gl_,None,260); IV=cyl((.85,1.1,0),(.85,1.1,2.0),.014,fr_); bg_=ball((.85,1.08,1.82),1,flat('bagiv',(.75,.82,.80),.15,em=.1),None,(.07,.03,.12),24)
    lamp((0,-.2,2.75),95 if SHOT=='Z' else 40,.8,(0,0,0),(1,.97,.90)); lamp((1.8,-2.2,2.2),40,1.2,(55,0,38),(.75,.9,1)); 
    if SHOT=='a': lamp((2.0,.6,1.6),70,.8,(80,0,100),(1,.80,.55)); hide([bg_,IV])
    hide([o for o in HERO if o.name.split('.')[0]=='shoes']); bed=M.Translation((0,.12,.905))@M.Rotation(rad(-90),4,'X')@M.Translation((0,0,-.95)); LP=lambda t,lk:body((0,0,0),(-1+1.0*sin(t*2.6),0,0),lk,(.30,-.06,.88),(-.30,-.06,.88),(.12,.02,ANK),(-.12,.02,ANK),curl=.25,kn=[(.2,-2.5,.5),(-.2,-2.5,.5)],toes=[(.15,-.9,-.35),(-.15,-.9,-.35)])
    if SHOT=='Z':
        D_=[]
        for nm,c in(('office.blend',(.03,.30,.30)),('betty.blend',(.03,.30,.30))):
            g=guest(nm); who(g); Kc=[o for o in g.children if o.name.split('.')[0]=='clothes'][0]; Kc.data.materials[0]=flat('scr',c,.9); D_.append((g,TOP)); K2={o.name.split('.')[0]:o for o in g.children}; mk=[v_.co for v_ in K2['body'].data.vertices if v_.co.z>REST['head'].to_translation().z]; cp=empty('cap'); zt=max(q.z for q in mk); yc=(max(q.y for q in mk)+min(q.y for q in mk))/2; ry=(max(q.y for q in mk)-min(q.y for q in mk))/2; zh=REST['head'].to_translation().z; ball((0,yc+.02,zt-.055),1,bpy.data.materials['scr'],cp,(.092,ry*.98,.082)); ball((0,min(q.y for q in mk)+.052,zh+.022),1,flat('mask',(.55,.75,.80),.9),cp,(.056,.050,.050)); D_[-1]=(g,cp); K2['hair'].hide_render=True
        who(hero)
    def frame(t,f):
        k=t/T; who(hero) if SHOT=='Z' else None
        if SHOT=='Z':
            put(LP(t,(0,0,0)),f,bed); face(0,{'eye-left-closure':1,'eye-right-closure':1},f); eyes(f,0,0); pu=.03*sin(t*11)
            for i,(g,cp) in enumerate(D_): who(g); sx=(-1,1)[i]; mg=M.Translation((sx*.74,.34+.20*i,0))@M.Rotation(rad(sx*90),4,'Z'); iv=mg.inverted(); h1,h2=(V((sx*.12-.05,.47+.05*i,1.06+(pu if i==0 else .02*sin(t*4)))),V((sx*.12+.04,.40+.20*i,1.08+(pu if i==0 else .02*sin(t*3))))); a_,b_=(iv@h1,iv@h2); a_,b_=(a_,b_) if a_.x>b_.x else (b_,a_); Pg=body((0,0,0),(26,0,0),(16,0,4*sin(t*2+i)),tuple(a_),tuple(b_),(.13,.05,ANK),(-.13,.05,ANK),curl=.5,toes=[(.12,-1,-.38),(-.12,-1,-.38)]); put(Pg,f,mg); stick(cp,Pg,mg,'head',f); face(0,{'eye-left-closure':blink(t,.6+.3*i),'eye-right-closure':blink(t,.6+.3*i)},f); eyes(f,0,-.3)
            who(hero); camera(f,(.9-.6*k,-3.6+.4*k,2.05),(0,.25,1.12),27,-4+6*k,.8,6)
        else:
            q=ss((t-.28)/.22); b=(1-q)*.98+q*blink(t,.75); P=LP(t,(-3,0,-10+14*ss((t-.3)/.7))); put(P,f,bed); face(0,{'eye-left-closure':b,'eye-right-closure':b,'mouth-corner-puller':.55*ss((t-.55)/.35),'eyebrows-left-up':.3*q,'eyebrows-right-up':.3*q,'mouth-open':.08},f); eyes(f,.15*q,0); hd=bed@P.get('head').to_translation(); camera(f,(hd.x+.62-.12*k,hd.y-.55,hd.z+.62),(hd.x,hd.y+.06,hd.z+.03),38,9-5*k,.6,3.6)
elif SHOT in 'bc': # so: it cracks. which way?
    out(60,(60,0,-42),3.7,.46,hole=False); steps((0,8),(0,.25),13); flakes(F,130); cracks(F,(.05,-.12),.55 if SHOT=='b' else -.4,4.5 if SHOT=='b' else 5.0,9 if SHOT=='b' else 13,1.5 if SHOT=='b' else 3.4,11,.011 if SHOT=='b' else .017)
    def frame(t,f):
        k=t/T
        if SHOT=='b': u=min(t,.62)/.62; sw=(1-u); lf=.10*sin(pi*min(1,u*1.0)); q=ss((t-.62)/.25); P=body((0,0,0),(5,0,0),(8+22*q,0,0),(.30+.16*q,-.12-.10*sw+(-.05*q),.92+.14*q),(-.30-.16*q,.02+.16*sw-.10*q,.90+.16*q),(.13,.10*sw,ANK),(-.13,.42*sw-.02,ANK+lf*(u<1)),curl=.35,toes=[(.12,-1,-.38),(-.12,-1,-.38-.4*sw)]); go_(P,M.Translation((0,.38*sw,0)),f); scared(f,.8*q,.3*q,blink(t,.3)); eyes(f,0,-.45*q); camera(f,(.75-.35*k,-1.9+.1*k,.38+.15*k),(0,.05,.72),24,-5+7*k,1.2,5)
        else: a=sin(clamp(t-.25,0,2)*4.2); go_(*stand(t,.05,(.50,-.22,1.12+.03*nz(t,4,1)),(-.50,-.22,1.10+.03*nz(t,4,2)),(16-10*ss((t-.2)/.3),0,42*a),(6,0,14*a),w=.18),f); scared(f,.9,.35,blink(t,.2)); eyes(f,.35*a,-.1); camera(f,(.35-.25*k,-2.1-.9*k,2.75),(0,-.05,.62),26,6-9*k,1.2,6)
s.cycles.transparent_max_bounces=30
for f in range(-1,F+2): frame(f/FPS,f)
after(); render(F,per)
