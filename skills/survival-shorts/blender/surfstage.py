"""A surf beach with a rip current: rows of waves break white over a sandbar, except in one calm, dark gap where the water runs back out to sea. Uses seastage.py's beach and noise. Sea toward +Y, beach toward -Y, waterline at y=0. Used by rip_current.py."""
sn=lambda x:(lambda t:t*t*(3-2*t))(np.clip(x,0,1))
def gapmask(X,Y,hw,x0=0): return np.exp(-(np.abs(X-x0-1.0*np.sin(Y*.07))/(hw*(1+.55*sn((Y-34)/16))))**4)*sn((Y-2.5)/5)*(1-sn((Y-50)/14))
def surffield(X,Y,t,hw=5,x0=0,big=1.0):
    bend=2.4*ftex(X/160+.3,np.full_like(X,.5))+1.3*np.sin(X*.045); yy=Y+bend; g=gapmask(X,Y,hw,x0) if hw else X*0; brk=sn((35-yy)/5)*(1-g); ph=(yy+3.1*t)/11.5; n_=np.floor(ph); u=ph-n_
    vary=.80+.45*ftex(X/75+n_*.37,n_*.213); prof=np.maximum(np.exp(-3.4*u),sn((u-.90)/.10)); far=sn((yy-46)/22); prof=prof*(1-far)+(.5+.5*np.cos(2*pi*ph))*far*.8
    A=np.where(yy>33,.26+.72*np.exp(-np.maximum(yy-33,0)/10),.20+.78*np.clip((yy-3)/30,0,1)**.8)*vary*(1-.80*g)*big; chop=.045*ftex(X/31,Y/31+t*.035)+.030*ftex(X/17+.4,Y/17-t*.05); z=(A*(prof-.28)+chop)*np.clip(Y/5+.15,0,1)
    n1=ftex(X/47+.1,Y/47+t*.02); n2=ftex(X/19+n_*.3,Y/60+.6); front=np.maximum(sn((u-.885)/.05),np.exp(-5.2*u)); fo=brk*(1.12*front*(1+.30*n2)+.17+.42*n1)-.12+g*(.10+.42*ftex(X/13,(Y-2.4*t)/70+.2))+.95*np.exp(-((Y-1.3-.9*np.sin(X*.21+t*.6)-.6*ftex(X/40,np.full_like(X,t*.05)))/1.0)**2)*(1-.5*g)
    return z,fo,g,yy
def surfmat(name='surfm',alpha=None,D=1500,c_bar=((.030,.235,.235),(.085,.40,.37)),c_deep=((.006,.050,.066),(.014,.092,.108)),c_far=((.010,.105,.160),(.022,.19,.25))):
    m,t,n,p=nodes(name); Mt=_math(t)
    def at(a): q=n.new('ShaderNodeAttribute'); q.attribute_name=a; return q
    v=at('q').outputs['Vector']; f1=nse(t,.55,9,v,.70); f2=nse(t,2.6,7,v,.72); f3=nse(t,7.5,6,v,.7); fo=at('foam').outputs['Fac']; k=Mt('ADD',Mt('ADD',fo,Mt('MULTIPLY',Mt('SUBTRACT',f2,.5),1.3)),Mt('ADD',Mt('MULTIPLY',Mt('SUBTRACT',f1,.5),.8),Mt('MULTIPLY',Mt('SUBTRACT',f3,.5),.7)))
    def mix(a,b,f): x=n.new('ShaderNodeMix'); x.data_type='RGBA'; t.links.new(f,x.inputs[0]); t.links.new(a,x.inputs[6]); t.links.new(b,x.inputs[7]); return x.outputs[2]
    two=lambda c:ramp(t,f1,[(.3,c[0]),(.7,c[1])]); base=mix(mix(two(c_bar),two(c_far),at('far').outputs['Fac']),two(c_deep),at('gap').outputs['Fac']); wh=ramp(t,k,[(.40,(0,)*3),(.64,(1,)*3)]); fc=ramp(t,f3,[(.3,(.62,.70,.70)),(.62,(.93,.95,.95))]); col=mix(base,fc,wh); t.links.new(col,p.inputs['Base Color']); t.links.new(Mt('MULTIPLY_ADD',wh,.72,.09),p.inputs['Roughness'])
    b=n.new('ShaderNodeBump'); t.links.new(Mt('MULTIPLY_ADD',at('calm').outputs['Fac'],-.72,.75),b.inputs['Strength']); b.inputs['Distance'].default_value=.12; t.links.new(Mt('ADD',Mt('ADD',f2,Mt('MULTIPLY',f1,1.1)),Mt('MULTIPLY',f3,.35)),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); t.links.new(col,p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.05
    if alpha is not None: t.links.new(Mt('MAXIMUM',Mt('MULTIPLY',wh,.80),alpha),p.inputs['Alpha']); return m
    return haze(m,D,AIRB,.95)
def sinkbed(d=1.2):   # push the sand down under the surf, so no patch shows through between waves
    o=bpy.data.objects['bsand']; co=np.zeros(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); co[:,2]-=d*sn((co[:,1]-.6)/2.5); o.data.vertices.foreach_set('co',co.ravel()); o.data.update()
class Surf:
    def __init__(o,hw=5,x0=0,alpha=None,xc=0,W=300,yn=300,big=1.0,near=None):   # near=(x,y,r): extra detail around the swimmer
        o.hw,o.x0,o.big=hw,x0,big; xs=np.linspace(-1,1,330); xs=xc+np.sign(xs)*(np.abs(xs)*34+np.abs(xs)**5*(W-34)); ys=np.unique(np.r_[np.linspace(-3,52,yn),52+np.linspace(0,1,70)**2.6*5000])
        if near: x_,y_,r=near; xs=np.unique(np.r_[xs,np.linspace(x_-r,x_+r,150)]); ys=np.unique(np.r_[ys,np.linspace(y_-r,y_+r,150)])
        o.X,o.Y=np.meshgrid(xs,ys); o.X=o.X+(o.X-xc)*np.maximum(o.Y-52,0)/90; o.o=grid('surf',o.X,o.Y,surfmat('surfm',alpha)); A=o.o.data.attributes; o.a={k:A.new(k,'FLOAT','POINT') for k in('foam','gap','far','calm')}; o.q=A.new('q','FLOAT_VECTOR','POINT'); o.wake=lambda t:[]; o.tint=1.0
    def h(o,x,y,t): return float(surffield(np.array([[x]],float),np.array([[y]],float),t,o.hw,o.x0,o.big)[0][0,0])
    def mv(o,t):
        z,fo,g,yy=surffield(o.X,o.Y,t,o.hw,o.x0,o.big)
        for x,y,r,k in o.wake(t): d=np.hypot(o.X-x,o.Y-y); fo=fo+k*np.exp(-(d/r)**2); z=z+.035*k*np.exp(-(d/r)**2)*np.sin(d*9-t*11)
        me=o.o.data; me.vertices.foreach_set('co',np.stack([o.X,o.Y,z],-1).ravel()); put_=lambda k,v:o.a[k].data.foreach_set('value',v.ravel().astype('f')); put_('foam',fo); put_('gap',np.clip(g*1.05*o.tint,0,1)); put_('far',sn((yy-33)/22)); put_('calm',np.clip((yy-55)/130,0,1)); o.q.data.foreach_set('vector',np.stack([o.X,o.Y+.8*t*(1-g)-2.6*t*g,np.full_like(o.X,t*.30)],-1).ravel().astype('f')); me.update()
def barbed(hw=5,x0=0,k=2.0):   # the sand under a see-through sea: a long bar with one gap cut through it; deep sand is dark, the bar is bright
    o=bpy.data.objects['bsand']; co=np.zeros(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); co[:,2]-=7*sn(co[:,1]/1.5); o.data.vertices.foreach_set('co',co.ravel()); o.data.update()
    m,t,n,p=nodes('barsand'); q=n.new('ShaderNodeSeparateXYZ'); g_=n.new('ShaderNodeNewGeometry').outputs['Position']; t.links.new(g_,q.inputs[0]); Mt=_math(t); hh=Mt('ADD',Mt('MULTIPLY_ADD',q.outputs[2],.30,1.02),Mt('MULTIPLY',Mt('SUBTRACT',nse(t,.8,7,g_,.65),.5),.22)); c_=ramp(t,hh,[(.10,(.006,.070,.100)),(.42,(.030,.20,.21)),(.70,(.50,.43,.26)),(.92,(.86,.72,.46))]); t.links.new(c_,p.inputs['Base Color']); t.links.new(c_,p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.12; p.inputs['Roughness'].default_value=.95; X,Y=np.meshgrid(np.linspace(-70,70,220),np.r_[np.linspace(0,80,200),80+np.linspace(0,1,24)[1:]**2*4900]); X=X*(1+.6*sn(Y/30)+np.maximum(Y-50,0)/60); g=np.exp(-(np.abs(X-x0-1.0*np.sin(Y*.07))/hw)**4); z=-.055*k*np.minimum(Y,75)-.02+(.95*k)*np.exp(-((Y-23+1.5*np.sin(X*.06))/7.5)**2)*(1-g)-.25*k*g*sn((Y-4)/8)+.10*ftex(X/40,Y/40); o=grid('bar',X,Y,m); o.data.vertices.foreach_set('co',np.stack([X,Y,z],-1).ravel()); o.data.update(); return o
def flow(paths,mat,size,F,speed=.45,n=3,t0=0,grow=.35,flat_=False):   # arrows that run along each path, one after another
    O=[]
    for j,P_ in enumerate(paths):
        for i in range(n):
            a=garrow(mat,size,size*.62) if flat_ else farrow(mat,size); a.rotation_mode='QUATERNION'; O.append(a)
            for f in range(-1,F+2):
                t=f/FPS; u=((i/n)+t*speed+j*.13)%1; p,q=np.array(P_(u)),np.array(P_(min(1,u+.02))); e=min(1,u/.14)*min(1,(1-u)/.14)*ss((t-t0-j*.05)/grow); d=V(q-p) if u<.98 else V(p-np.array(P_(u-.02))); a.location=p; a.rotation_quaternion=d.to_track_quat('Y','Z') if flat_ else d.to_track_quat('Z','Y'); a.scale=(max(1e-3,e),)*3; key(a,f,'location','rotation_quaternion','scale')
    return O
# ---------- people in the water. h is the water level at the swimmer
def freestyle(t,x,y,h,rz=0,f=1.0,tilt=80,look=(-58,0,0),k=1.0,ph=0,deep_=0):   # front crawl, head toward -Y at rz=0; k<1: tired arms
    p=2*pi*f*t+ph; S=lambda a:sin(a); arm=lambda sd,a:(sd*(.21+.12*max(0,-S(a))),(-.50 if S(a)>0 else -.36)*S(a)*k-.02,TOP-.10+.62*cos(a)*(.55+.45*k)); el=lambda sd,a:(sd*1.05,.40-.55*S(a),TOP-.15); kk=lambda a:.10*sin(p*2.6+a)
    P=body((0,0,9*S(p)),(-9,0,17*S(p)),(look[0],look[1],look[2]-20*S(p)*.5),arm(1,p),arm(-1,p+pi),(.10,.10+kk(0),ANK+.03),(-.10,.10+kk(pi),ANK+.03),curl=.10,el=[el(1,p),el(-1,p+pi)],kn=[(.2,-2.5,.5),(-.2,-2.5,.5)],toes=[(.05,.25,-1),(-.05,.25,-1)])
    return P,M.Translation((x,y,h-.03-deep_))@M.Rotation(rad(rz),4,'Z')@M.Rotation(rad(tilt),4,'X')@M.Translation((0,0,-TOP+.12))
def treading(t,x,y,h,rz=0,look=(-6,0,0),la=None,ra=None,k=1.0,sink=0,tor=(5,0,0)):   # upright in deep water, arms sculling at the surface
    a=t*5.0*k; L=TOP-.20; la=la or (.52+.13*sin(a),-.24+.10*cos(a),L+.03*sin(a*1.3)); ra=ra or (-.52-.13*sin(a+.6),-.24+.10*cos(a+.6),L+.03*sin(a*1.3+1)); b=.13*sin(a*.9); return body((0,0,4*sin(a*.5)),(tor[0],3*sin(a*.6)+tor[1],tor[2]),look,la,ra,(.17,.10+b,ANK+.07+b*.4),(-.17,.10-b,ANK+.07-b*.4),curl=.15,kn=[(.4,-2.5,.5),(-.4,-2.5,.5)],toes=[(.1,-.5,-.85),(-.1,-.5,-.85)]),M.Translation((x,y,h-(TOP-.13)-sink+.025*sin(t*3.1)))@M.Rotation(rad(rz),4,'Z')
def onback(t,x,y,h,rz=0,ra=None,la=None,look=(-4,0,0),k=1,flat=-84,reach=.64):   # floating face up, arms wide; head toward +Y at rz=0
    j=.03*sin(t*2.2); la=la or (reach,(-.13 if reach<.7 else -.03)+j,TOP-.06); ra=ra or (-reach,(-.13 if reach<.7 else -.03)-j,TOP-.06); return body((0,0,0),(-5,0,0),look,la,ra,(.17,.07+j*.5,ANK+.02),(-.17,.07-j*.5,ANK+.02),curl=.12,el=[(.7,-.8,TOP-.4),(-.7,-.8,TOP-.4)],kn=[(.3,-2.5,.5),(-.3,-2.5,.5)],toes=[(.25,-.6,-.75),(-.25,-.6,-.75)]),M.Translation((x,y,h+.025+.02*sin(t*1.9)))@M.Rotation(rad(rz),4,'Z')@M.Rotation(rad(flat),4,'X')@M.Translation((0,0,-TOP+.25))
def spray(F,fn,rate=60,seed=3,sp=1.7,size=(.003,.010),spr=.12,up=.6): m=bpy.data.materials.get('drop') or flat('drop',(.86,.93,.95),.1,em=.25); R=random.Random(seed); T_=F/FPS; bits([(te,fn(te),1,sp,(0,0,up),spr) for te in(R.uniform(-.4,T_) for _ in range(int(rate*(T_+.4))))],F,[m],seed,size,stretch=1.0)
def wet(k=.22):   # darker hair and shiny skin
    p=PB(bpy.data.materials['skin']); p.inputs['Coat Weight'].default_value=.35; p.inputs['Coat Roughness'].default_value=.18; PB(bpy.data.materials['clothes']).inputs['Roughness'].default_value=.38
    h=bpy.data.materials['hair']; q=PB(h); q.inputs['Roughness'].default_value=.30; l=q.inputs['Base Color'].links; t=h.node_tree
    if l: o_=l[0].from_socket; x=t.nodes.new('ShaderNodeHueSaturation'); x.inputs['Value'].default_value=.45; t.links.new(o_,x.inputs['Color']); t.links.new(x.outputs[0],q.inputs['Base Color'])
