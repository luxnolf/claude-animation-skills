"""Thunderstorm over a football pitch: a storm sky that lights up, branching bolts, a leader creeping down, hair that stands on end, leafy trees, a clubhouse, a granite dome. Used by lightning.py."""
SKYC=(.20,.23,.30); BOLT=(.72,.80,1.0)
def thunder(F,sun=(56,0,-30),e=1.5,low=(.50,.50,.56),mid=(.13,.15,.20),top=(.035,.042,.060),fl=None,k=1.0,seed=0,warm=(.92,.93,1)):   # rolling dark clouds painted on the sky; fl(t) lights them from inside
    nt=_t.nodes; c=nt.new('ShaderNodeTexCoord'); q=nt.new('ShaderNodeSeparateXYZ'); _t.links.new(c.outputs['Generated'],q.inputs[0]); Mt=_math(_t); d=Mt('ADD',Mt('ABSOLUTE',q.outputs[2]),.16); cb=nt.new('ShaderNodeCombineXYZ'); _t.links.new(Mt('DIVIDE',q.outputs[0],d),cb.inputs[0]); _t.links.new(Mt('DIVIDE',q.outputs[1],d),cb.inputs[1]); mp=nt.new('ShaderNodeMapping'); _t.links.new(cb.outputs[0],mp.inputs[0])
    for f in(-1,F+1): mp.inputs['Location'].default_value=(seed*3.1+.05*f/FPS,seed+.03*f/FPS,.03*f/FPS); mp.inputs['Location'].keyframe_insert('default_value',frame=f)
    no=nse(_t,.85,9,mp.outputs[0],.60); base=ramp(_t,q.outputs[2],[(0,low),(.045,low),(.20,mid),(.60,top)]); cl=ramp(_t,no,[(.34,(.45,)*3),(.50,(.95,)*3),(.66,(1.75,)*3)]); mx=nt.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; _t.links.new(base,mx.inputs[6]); _t.links.new(cl,mx.inputs[7]); _t.links.new(mx.outputs[2],BG.inputs[0]); BG.inputs[1].default_value=k
    if fl:
        for f in range(-1,F+2): BG.inputs[1].default_value=k*(1+1.5*fl(f/FPS)); BG.inputs[1].keyframe_insert('default_value',frame=f)
    bpy.ops.object.light_add(type='SUN',rotation=[rad(a) for a in sun]); l=bpy.context.object.data; l.energy=e; l.angle=.3; l.color=warm
def pulse(t,te,d=.34): return 0 if t<te-.03 else ss((t-te+.03)/.05)*exp(-max(0,t-te)/d)*(1 if t<te+1.3 else 0)   # one soft flash, never a strobe
def zig(p0,p1,seed=1,j=.16,n=6):   # a ragged line by halving
    R=np.random.default_rng(seed); P=[np.array(p0,float),np.array(p1,float)]; L=np.linalg.norm(P[1]-P[0])
    for k in range(n):
        Q_=[P[0]]
        for a,b in zip(P,P[1:]): d=b-a; l=np.linalg.norm(d); o=R.normal(size=3); o-=d*o.dot(d)/(l*l+1e-9); Q_+=[(a+b)/2+o*l*j*(1.0 if k<3 else .8),b]
        P=Q_
    return np.array(P)
def sheath(col=BOLT,k=5):   # the glow around a bolt
    m=bpy.data.materials.new('sheath'); m.use_nodes=True; t=m.node_tree; n=t.nodes; n.clear(); w_=n.new('ShaderNodeLayerWeight'); w_.inputs[0].default_value=.5; Mt=_math(t); a=Mt('MULTIPLY',Mt('POWER',Mt('SUBTRACT',1,w_.outputs['Facing']),3.0),.45); e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=(.35,.50,1,1); e.inputs[1].default_value=k; tr=n.new('ShaderNodeBsdfTransparent'); x=n.new('ShaderNodeMixShader'); t.links.new(a,x.inputs[0]); t.links.new(tr.outputs[0],x.inputs[1]); t.links.new(e.outputs[0],x.inputs[2]); o=n.new('ShaderNodeOutputMaterial'); t.links.new(x.outputs[0],o.inputs[0]); m['e']=1; return m
def skybolt(F,p0,p1,te=0,r=.10,seed=1,nb=7,d=.34,hold=0,light=3e4,lz=.25,j=.16,blen=.38,sh=5.5,par=None):   # a strike: main channel, branches, glow, its own light. hold: seconds it stays lit
    core=glow('bolt_c',BOLT,26); hal=sheath(); P=zig(p0,p1,seed,j); O=[tube(P,r,core,par,260),tube(P,r*sh,hal,par,260)]; R=np.random.default_rng(seed+5); D_=P[-1]-P[0]; L=np.linalg.norm(D_)
    for i in range(nb):
        k=int(len(P)*R.uniform(.10,.78)); a=P[k]; v=R.normal(size=3); v-=D_*v.dot(D_)/L**2; v/=np.linalg.norm(v); l=L*blen*R.uniform(.35,1)*(1-k/len(P)*.6); q=zig(a,a+(D_/L*.72+v*.75)*l,seed*31+i,j,5); O+=[tube(q,r*.42,core,par,90),tube(q,r*2.0,hal,par,90)]
        if R.random()<.6: a2=q[len(q)//2]; v2=R.normal(size=3); v2/=np.linalg.norm(v2); O.append(tube(zig(a2,a2+(D_/L*.6+v2*.6)*l*.45,seed*77+i,j,4),r*.24,core,par,50))
    g=lambda t:pulse(t,te,d) if t<te or not hold else (1 if t<te+hold else exp(-(t-te-hold)/d))
    ce=PB(core).inputs['Emission Strength']; he=[n for n in hal.node_tree.nodes if n.type=='EMISSION'][0].inputs[1]; la=lamp(tuple(np.array(P[-1])+np.array((0,0,lz*L*.3))),0,L*.10,(0,0,0),(.78,.85,1),par,kind='POINT')
    for o in O: o.visible_shadow=False; o.visible_diffuse=False
    for f in range(-1,F+2):
        t=f/FPS; q=g(t)*(.92+.08*sin(t*31)); ce.default_value=34*q; he.default_value=5.5*q; ce.keyframe_insert('default_value',frame=f); he.keyframe_insert('default_value',frame=f); la.data.energy=light*.30*q; la.data.keyframe_insert('energy',frame=f)
        for o in O: h=q<.05; o.hide_render=h; o.keyframe_insert('hide_render',frame=f)
    return g
class Leader:   # the faint feeler that creeps down before the strike; set(u) draws the first part of it
    def __init__(L_,p0,p1,r=.05,seed=3,nb=5,e=9,j=.16,col=(.62,.62,1.0)):
        m=glow('lead%d'%seed,col,e); P=zig(p0,p1,seed,j); L_.P=[(P,0.0)]; R=np.random.default_rng(seed+2); D_=P[-1]-P[0]; L=np.linalg.norm(D_)
        for i in range(nb): u=R.uniform(.12,.75); a=P[int(u*(len(P)-1))]; v=R.normal(size=3); v/=np.linalg.norm(v); L_.P.append((zig(a,a+(D_/L*.8+v*.6)*L*R.uniform(.14,.30),seed*13+i,j,5),u))
        L_.L=L; L_.C=[Cable(r*(1 if i==0 else .5),m,150 if i==0 else 60,6) for i in range(nb+1)]; [setattr(c.o,'visible_shadow',False) for c in L_.C]
    def set(L_,u):
        for (P,s0),c in zip(L_.P,L_.C):
            q=clamp(u if s0==0 else (u-s0)/.30); k=q*(len(P)-1); i=int(k)
            if q<.01: c.set([(0,0,-60),(0,0,-60.01)]); continue
            c.set(np.vstack([P[:i+1],P[i]+(P[min(i+1,len(P)-1)]-P[i])*(k-i)]) if i>0 else [P[0],P[0]+(P[1]-P[0])*max(.05,k)])
def hairup(F,g=lambda t:1,r=None,n=1500,L=(.10,.24),col=(.085,.045,.022),seed=1,w_=.0017):   # charged hair: every strand pushes away from the others
    r=r or hero; h=[c for c in r.children if c.name.split('.')[0]=='hair'][0]; co=np.array([v.co for v in h.data.vertices]); B0=RESTS[r.name]['head'].to_translation(); tp=co[:,2].max(); C0=np.array((0,co[:,1].min()*.45+co[:,1].max()*.55-.005,tp-.085)); R=np.random.default_rng(seed); V_=[];V1=[];V2=[];q=[]
    for i in range(n):
        d=R.normal(size=3); d[2]=abs(d[2])*.9-.30*(d[1]>-.25); d/=np.linalg.norm(d)
        if d[1]<-.45 and d[2]<.62: d[1]*=-.6; d/=np.linalg.norm(d)   # no strands out of the face
        p=C0+d*np.array((.074,.098,.082)); u_=d*np.array((.85,.75,.6))+np.array((0,0,.62))+R.normal(size=3)*.13; u_/=np.linalg.norm(u_); l=R.uniform(*L); s_=np.cross(u_,R.normal(size=3)); s_/=np.linalg.norm(s_); bd=R.normal(size=3)*.10; dn=d*np.array((1,1,.2)); dn/=np.linalg.norm(dn)+1e-9; b=len(V_); wv=R.uniform(.5,1.3)
        for k in range(6):
            a=k/5; c=p+u_*l*a+bd*l*a*a; w=w_*(1-.75*a); lay=p+(d*.16*a+np.array((0,.35,-1))*a*.45*(l if d[2]>-1 else 0)*.3+dn*.02*a)*.35
            for sg in(-1,1): V_.append(lay+s_*w*sg); V1.append(c+s_*w*sg); V2.append(c+s_*w*sg+np.array((.10,.035,0))*a*a*l*wv)
        q+=[(b+2*k,b+2*k+1,b+2*k+3,b+2*k+2) for k in range(5)]
    m=bpy.data.materials.get('strand%s'%(col,)) or flat('strand%s'%(col,),col,.5); o=mesh('strands',V_,q,m,r); o.shape_key_add(name='Basis'); k1=o.shape_key_add(name='up'); k1.data.foreach_set('co',np.array(V1,'f').ravel()); k2=o.shape_key_add(name='sway'); k2.data.foreach_set('co',(np.array(V2)-np.array(V1)+np.array(V_)).astype('f').ravel()); vg=o.vertex_groups.new(name='head'); vg.add(list(range(len(V_))),1,'REPLACE'); a=o.modifiers.new('a','ARMATURE'); a.object=r; k2.slider_min=-2; k2.slider_max=2
    for f in range(-1,F+2): t=f/FPS; k1.value=clamp(g(t)+.03*sin(t*19)*g(t)); k1.keyframe_insert('value',frame=f); k2.value=g(t)*(.5*sin(t*6.1+seed)+.35*sin(t*14.3)); k2.keyframe_insert('value',frame=f)
    return o
# ---------- leafy trees
_lf={}
def oak(seed=1,H=11,n=15000,col=((.018,.040,.010),(.045,.085,.018),(.085,.13,.030)),ls=.20,name='oak'):   # trunk, forking limbs and thousands of leaves, one mesh
    R=np.random.default_rng(seed); bk=bpy.data.materials.get('obark') or haze(rough('obark',(.040,.030,.022),(.115,.085,.062),9,.95,1.0),420,SKYC,.9); tips=[]; V_=[];Q_=[];nv=0
    def limb(a,d,l,r,dep):
        nonlocal nv; n_=7 if dep<2 else 5; ring=10 if dep<1 else 6; P=[a]; dd=d.copy()
        for k in range(n_-1): dd=dd+R.normal(size=3)*.13+np.array((0,0,.05)); dd/=np.linalg.norm(dd); P.append(P[-1]+dd*l/(n_-1))
        for k,p in enumerate(P):
            t_=P[min(k+1,n_-1)]-P[max(0,k-1)]; t_/=np.linalg.norm(t_); u=np.cross(t_,(.3,1,.1)); u/=np.linalg.norm(u); w=np.cross(t_,u); rr=r*(1-.45*k/(n_-1))*(1.35 if dep==0 and k==0 else 1); an=np.arange(ring)*2*pi/ring; V_.append(p+rr*(np.cos(an)[:,None]*u+np.sin(an)[:,None]*w))
            if k: b0=nv+(k-1)*ring; Q_.extend([(b0+i,b0+(i+1)%ring,b0+ring+(i+1)%ring,b0+ring+i) for i in range(ring)])
        nv+=n_*ring
        if dep>=3: tips.extend(P[2:]); return
        for i in range((4,4,3)[dep]): a_=2*pi*(i+R.random()*.6)/(4 if dep<2 else 3); o=np.cross(dd,(cos(a_),sin(a_),.2)); o/=np.linalg.norm(o); e=dd*R.uniform(.35,.75)+o*R.uniform(.6,1.0)+np.array((0,0,.18)); e/=np.linalg.norm(e); limb(P[-1] if i%2 or dep==0 else P[-2],e,l*R.uniform(.58,.80),r*.52,dep+1)
    limb(np.array((0,0,-.2)),np.array((.04,.02,1.)),H*.30,H*.034,0); T=np.array(tips); c=T[R.integers(0,len(T),n)]+R.normal(size=(n,3))*H*.040; a=R.normal(size=(n,3)); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(a,R.normal(size=(n,3))); b/=np.linalg.norm(b,axis=1)[:,None]; s_=ls*R.uniform(.6,1.3,n)[:,None]; L=np.stack([c-a*s_,c+b*s_*.5,c+a*s_,c-b*s_*.5],1).reshape(-1,3); N0=nv; v=np.vstack(V_+[L]); q=Q_+[tuple(N0+4*i+k for k in range(4)) for i in range(n)]
    lf=bpy.data.materials.get('oleaf')
    if not lf: lf,t,nn,p=nodes('oleaf'); at=nn.new('ShaderNodeAttribute'); at.attribute_name='rv'; t.links.new(ramp(t,at.outputs['Fac'],[(0,col[0]),(.55,col[1]),(1,col[2])]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=.6; haze(lf,420,SKYC,.9)
    me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],q); me.materials.append(bk); me.materials.append(lf); mi=np.r_[np.zeros(len(Q_),int),np.ones(n,int)]; me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',mi==0); r_=np.r_[np.zeros(N0),np.repeat(R.random(n)*.6+.4*np.clip((c[:,2]-H*.45)/(H*.5),0,1),4)]; at=me.attributes.new('rv','FLOAT','POINT'); at.data.foreach_set('value',r_.astype('f')); me.update(); return me
def tree_at(me,x,y,k=1,rz=0,z=0): o=bpy.data.objects.new('tr',me); s.collection.objects.link(o); o.location=(x,y,z); o.scale=(k,)*3; o.rotation_euler=(0,0,rz); return o
def sway(o,F,k=1.3): 
    for f in range(-1,F+2): t=f/FPS; o.rotation_euler=(rad(k*.6*sin(t*2.6)),rad(k*sin(t*2.1+1)),o.rotation_euler.z); key(o,f,'rotation_euler')
# ---------- the pitch: it runs along Y, the far goal at +Y
def pitch(goal=32,trees=True,lights=True,stripes=True,seed=2):
    m,t,n,p=nodes('turf'); g=n.new('ShaderNodeNewGeometry').outputs['Position']; sp=n.new('ShaderNodeSeparateXYZ'); t.links.new(g,sp.inputs[0]); Mt=_math(t); fr=Mt('GREATER_THAN',Mt('FRACT',Mt('MULTIPLY',Mt('ADD',sp.outputs[1],500),1/11)),.5); nn=nse(t,.9,9,g,.7); a=ramp(t,nn,[(.3,(.016,.046,.010)),(.7,(.040,.090,.020))]); b=ramp(t,nn,[(.3,(.026,.066,.014)),(.7,(.060,.122,.028))]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(fr,mx.inputs[0]); t.links.new(a,mx.inputs[6]); t.links.new(b,mx.inputs[7]); t.links.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.85; bu=n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.7; bu.inputs['Distance'].default_value=.03; t.links.new(nse(t,22,5,g,.75),bu.inputs['Height']); t.links.new(bu.outputs[0],p.inputs['Normal']); haze(m,420,SKYC,.9)
    c=2500; mesh('turf',[(-c,-c,0),(c,-c,0),(c,c,0),(-c,c,0)],[(0,1,2,3)],m); wl=haze(flat('chalk',(.62,.64,.62),.9),420,SKYC,.9); W=24; G=goal; LN=lambda x0,y0,x1,y1:box(((x0+x1)/2,(y0+y1)/2,.004),(max(.12,abs(x1-x0)),max(.12,abs(y1-y0)),.006),wl)
    for a_ in((-W,G,W,G),(-W,-60,-W,G),(W,-60,W,G),(-W,-18,W,-18),(-9,G-5.5,9,G-5.5),(-9,G-5.5,-9,G),(9,G-5.5,9,G),(-16,G-16,16,G-16),(-16,G-16,-16,G),(16,G-16,16,G)): LN(*a_)
    wh=haze(flat('post',(.72,.73,.74),.35),420,SKYC,.9); [cyl((x,G,0),(x,G,2.44),.06,wh) for x in(-3.66,3.66)]; cyl((-3.66,G,2.44),(3.66,G,2.44),.06,wh); nt=haze(flat('net',(.42,.44,.46),.8),420,SKYC,.9)
    [cyl((x,G,2.44),(x,G+1.9,0),.010,nt,None,4) for x in np.linspace(-3.66,3.66,31)]; [cyl((-3.66,G+1.9*u,2.44*(1-u)),(3.66,G+1.9*u,2.44*(1-u)),.010,nt,None,4) for u in np.linspace(.08,1,11)]
    if lights:
        gy=haze(flat('mast',(.16,.17,.18),.5,.4),420,SKYC,.9); lh=glow('mlamp',(1,.95,.82),5)
        for x,y in((-29,-10),(29,-10),(-29,24),(29,24)):
            cyl((x,y,0),(x,y,15),.16,gy); box((x,y,15.2),(2.6,.3,1.5),gy); sx=-1 if x>0 else 1; [box((x+sx*.1+q*.58,y-.18,14.85+k*.62),(.42,.05,.42),lh) for q in(-1.5,-.5,.5,1.5) for k in(0,1)]
    if trees:
        T_=[oak(i,10+i) for i in(1,2,3)]; R=random.Random(seed); _lf['T']=T_
        for i in range(74):
            y=R.uniform(G+12,G+34) if i<40 else R.uniform(-60,G+20); x=R.uniform(-70,70) if i<40 else R.choice((-1,1))*R.uniform(40,62); tree_at(R.choice(T_),x,y,R.uniform(.75,1.35),R.uniform(0,6))
def turf(F,c=(0,1),R_=(8,8),h=.055,keep=lambda x,y:True,seed=1):   # short blades around the action, thinning out toward the edge
    c=(0,c[1]+.5); R_=(8,8); q=random.Random(seed+9); thin=lambda x,y:q.random()>clamp((max(abs(x-c[0])/R_[0],abs(y-c[1])/R_[1])-.55)/.45)
    grass(F,c,R_,h=h,wind=(.35,.25),keep=lambda x,y:keep(x,y) and thin(x,y),dens=1500,col=((.018,.050,.010),(.045,.100,.022),(.100,.155,.045)),hf=lambda x,y:.045,seed=seed)
def rainfall(F,c=(0,-3,2),b=(5,6,3),n=170,al=.20,seed=1): streaks(F,n,-10.5,b,c,.0011,.13,seed,al)
# ---------- shelter
def club(x,y,rz=0,lit=True):   # a low brick clubhouse, its front toward local -Y
    e=empty('club'); br_=tiles('cbr',(.30,.155,.095),(.37,.205,.13),.24,.08,(.34,.31,.27),.9,.5,.010,'x') if 0 else rough('cbr',(.30,.24,.18),(.42,.35,.27),3,.9,.3); tr=flat('ctr',(.05,.13,.10),.5); rf=rough('crf',(.035,.060,.055),(.060,.095,.085),4,.7,.5); gl=glow('cgl',(1,.80,.52),1.6) if lit else flat('cgl',(.03,.04,.05),.08,coat=1); wh=flat('cwh',(.60,.60,.57),.6)
    box((0,3.5,1.6),(16,7,3.2),br_,e); mesh('crf',[(-8.7,-1.0,3.15),(8.7,-1.0,3.15),(8.7,8.0,3.15),(-8.7,8.0,3.15),(-8.7,3.5,5.4),(8.7,3.5,5.4)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],rf,e); box((0,-.98,3.10),(17.4,.10,.28),wh,e); box((0,-.02,.35),(16.1,.10,.7),tr,e)
    for q in(-5.8,-3.2,3.2,5.8): box((q,-.04,1.85),(1.75,.10,1.45),wh,e); box((q,-.09,1.85),(1.55,.06,1.25),gl,e); box((q,-.125,1.85),(.05,.03,1.25),wh,e); box((q,-.125,1.85),(1.55,.03,.05),wh,e)
    box((0,-.04,1.15),(2.3,.12,2.3),wh,e); box((0,-.10,1.12),(2.05,.06,2.15),gl,e); box((0,-.14,1.12),(.07,.04,2.15),wh,e); box((0,-1.1,.03),(4.5,2.2,.10),rough('cst',(.20,.20,.19),(.32,.32,.30),2,.9,.3),e); lamp((0,-1.0,2.7),110,1.0,(0,0,0),(1,.82,.58),e); e.location=(x,y,0); e.rotation_euler=(0,0,rad(rz)); return e
# ---------- a bare granite dome above mountain country
def dz(x,y): r2=x*x+y*y; return -r2/46+.16*noise.noise((x*.22,y*.22,2))+.05*noise.noise((x*.9,y*.9,5))+.018*noise.noise((x*3.1,y*3.1,7))
def dome(F=0,D=3800,col=(.44,.50,.60)):
    g=rough('granite',(.20,.195,.185),(.44,.425,.40),1.3,.9,.6); t=g.node_tree; X,Y=np.meshgrid(np.linspace(-26,26,210),np.linspace(-26,26,210)); o=grid('dome',X,Y,g); Z=np.array([[dz(x,y) for x in X[0]] for y in Y[:,0]]); o.data.vertices.foreach_set('co',np.stack([X,Y,Z],-1).ravel()); o.data.update()
    m=haze(rough('ridge',(.050,.070,.045),(.19,.20,.16),.012,1,.9),D,col,.9); hx=np.linspace(-5200,5200,240); hy=np.linspace(700,7600,130); HX,HY=np.meshgrid(hx,hy); z=np.array([[-430+(y-700)*.055+(260+y*.085)*max(0,noise.fractal((x*.0011,y*.0011,3.3),1,2.1,7)+.42) for x in hx] for y in hy]); q=grid('ridge',HX,HY,m); q.data.vertices.foreach_set('co',np.stack([HX,HY,z],-1).ravel()); q.data.update(); mesh('vall',[(-9000,-9000,-430),(9000,-9000,-430),(9000,9000,-430),(-9000,9000,-430)],[(0,1,2,3)],m)
