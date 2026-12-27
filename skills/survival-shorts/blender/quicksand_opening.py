import os,bpy,sys,time,math,random
import numpy as np
from mathutils import Vector as V, Matrix as M, Quaternion as Q, noise
B=os.environ['WORK'].rstrip('/')+'/'; FPS=float(os.environ.get('FPS','30')); CAM2=[float(x) for x in os.environ['CAM2'].split(',')] if os.environ.get('CAM2') else None
SHOT=sys.argv[1]; FR=sys.argv[2]; OUT=sys.argv[3]; RX=int(sys.argv[4]) if len(sys.argv)>4 else 540; WIDE=os.environ.get('WIDE','0')=='1'
bpy.ops.wm.open_mainfile(filepath=B+'man2.blend'); s=bpy.context.scene; rig=bpy.data.objects['rig']
bpy.data.materials['teeth'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.12; bpy.data.materials['teeth'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.93,.8,1)
# ---------- helpers
clamp=lambda x,a=0,b=1:max(a,min(b,x)); ss=lambda x:(lambda t:t*t*(3-2*t))(clamp(x))
def keys(t,ks):   # smooth curve through poses (Catmull-Rom), so motion never stops dead
    if t<=ks[0][0]: return ks[0][1]
    if t>=ks[-1][0]: return ks[-1][1]
    i=max(k for k in range(len(ks)-1) if ks[k][0]<=t); p=[np.array(ks[max(0,min(len(ks)-1,j))][1],float) for j in (i-1,i,i+1,i+2)]; T=[ks[max(0,min(len(ks)-1,j))][0] for j in (i-1,i,i+1,i+2)]
    h=T[2]-T[1]; u=(t-T[1])/h; m1=(p[2]-p[0])/max(1e-6,T[2]-T[0])*h; m2=(p[3]-p[1])/max(1e-6,T[3]-T[1])*h
    r=(2*u**3-3*u*u+1)*p[1]+(u**3-2*u*u+u)*m1+(-2*u**3+3*u*u)*p[2]+(u**3-u*u)*m2; return r if r.ndim else float(r)
nz=lambda t,f,k: noise.noise((t*f,k*7.3,1.7))
# ---------- posing by direction, so no bone-axis guesswork
bones=rig.data.bones; REST={b.name:b.matrix_local.copy() for b in bones}; ORDER=[b.name for b in bones]
class Pose:
    def __init__(p): p.m={}; p.b={}
    def par(p,n):
        q=bones[n].parent; return (p.get(q.name)@(REST[q.name].inverted()@REST[n])) if q else REST[n].copy()
    def get(p,n):
        if n not in p.m: p.m[n]=p.par(n); p.b[n]=M()
        return p.m[n]
    def set(p,n,w): p.b[n]=p.par(n).inverted()@w; p.m[n]=w
    def turn(p,n,x=0,y=0,z=0):   # degrees about the rig's own axes, around the joint
        w=p.par(n); o=w.to_translation(); r=(M.Rotation(math.radians(z),4,'Z')@M.Rotation(math.radians(y),4,'Y')@M.Rotation(math.radians(x),4,'X')); p.set(n,M.Translation(o)@r@M.Translation(-o)@w)
    def aim(p,n,d,twist=0):
        w=p.par(n); o=w.to_translation(); q=w.to_quaternion(); y=q@V((0,1,0)); d=V(d).normalized(); r=y.rotation_difference(d)@q; r=Q(d,math.radians(twist))@r; p.set(n,M.LocRotScale(o,r,None))
    def limb(p,a,b,c,target,pole,hand=None,twist=0):   # two-bone reach
        o=p.par(a).to_translation(); la=(REST[b].to_translation()-REST[a].to_translation()).length; lb=(REST[c].to_translation()-REST[b].to_translation()).length
        v=V(target)-o; d=min(v.length,(la+lb)*.995); v.normalize(); ca=clamp((la*la+d*d-lb*lb)/(2*la*d),-1,1); pl=V(pole)-o; pl=(pl-v*pl.dot(v)).normalized()
        e=o+v*la*ca+pl*la*math.sqrt(max(0,1-ca*ca)); p.aim(a,e-o,twist); p.aim(b,(o+v*d)-e,twist*.5)
        if hand is not None: p.aim(c,hand)
def face(o,vals,f):
    for ob in bpy.data.objects:
        k=ob.type=='MESH' and ob.data.shape_keys
        if k:
            for n,x in vals.items():
                kb=k.key_blocks.get(n)
                if kb: kb.value=clamp(x); kb.keyframe_insert('value',frame=f)
def fear(k,op): return {'mouth-open':op*.62,'mouth-depression-retraction':.45*k,'mouth-retraction':.35*k,'eye-left-opened-up':.9*k,'eye-right-opened-up':.9*k,'eyebrows-left-inner-up':k,'eyebrows-right-inner-up':k,'eyebrows-left-up':.35*k,'eyebrows-right-up':.35*k,'neck-platysma':.5*k*op,'nose-compression':.2*k}
SPL={'thumb':(0,0),'index':(8,6),'middle':(12,0),'ring':(16,-5),'pinky':(20,-12)}
def struggle(P,t,sink,amp,la,ra,lean,look):
    """la/ra: hand targets (rig space), lean: torso (x fwd, y side, z twist), look: head (x,y,z)"""
    P.turn('pelvis',lean[0]*.25,lean[1]*.35,lean[2]*.2)
    for n,k in(('spine_01',.25),('spine_02',.3),('spine_03',.2)): P.turn(n,lean[0]*k,lean[1]*k*.8,lean[2]*k)
    P.turn('neck_01',look[0]*.4,look[1]*.4,look[2]*.4); P.turn('head',look[0]*.6,look[1]*.6,look[2]*.6)
    for sd,k,h in(('l',1,la),('r',-1,ra)):
        up=clamp((h[2]-1.2)/.5,-1,1); P.turn('clavicle_'+sd,0,-k*(6+12*max(0,up)),0)
        P.limb('upperarm_'+sd,'lowerarm_'+sd,'hand_'+sd,h,(k*.9,.5,h[2]-.5),None)
        flat=clamp(1-abs(h[2]-sink-.06)/.22); fa=P.m['lowerarm_'+sd].to_quaternion()@V((0,1,0)); P.aim('hand_'+sd,fa.lerp(V((k*.35,-1,.08)),flat*.85))
        for fn,(c,sp) in SPL.items():
            for i in '123':
                b=fn+'_0'+i+'_'+sd
                if b in REST:
                    w=P.par(b); ax=(w.to_quaternion()@V((1,0,0))); P.set(b,w@M.Rotation(math.radians(c*.6*(1-flat)),4,'X'))
        lg=k; ph=t*5.2+(0 if k>0 else math.pi); P.aim('thigh_'+sd,(k*.12,-.12-.22*amp*math.sin(ph),-1)); P.aim('calf_'+sd,(k*.05,.18+.2*amp*math.cos(ph),-1))
def bake(P,f,loc,rz):
    rig.location=loc; rig.rotation_euler=(0,0,rz); rig.keyframe_insert('location',frame=f); rig.keyframe_insert('rotation_euler',frame=f)
    for n in ORDER:
        P.get(n); b=rig.pose.bones[n]; b.rotation_mode='QUATERNION'; l,q,_=P.b[n].decompose(); b.rotation_quaternion=q; b.location=l
        if n in LAST and LAST[n].dot(q)<0: b.rotation_quaternion=-q; q=-q
        LAST[n]=q.copy(); b.keyframe_insert('rotation_quaternion',frame=f); b.keyframe_insert('location',frame=f)
LAST={}
def eyes(f,x,z):
    for n in('eye_l','eye_r'): o=bpy.data.objects[n]; o.rotation_euler=(EB[n][0]-z,EB[n][1],EB[n][2]+x); o.keyframe_insert('rotation_euler',frame=f)
EB={n:tuple(bpy.data.objects[n].rotation_euler) for n in('eye_l','eye_r')}
cd=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cd); s.collection.objects.link(cam); s.camera=cam; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.dof.use_dof=True; cd.dof.aperture_fstop=2.8; cam.rotation_mode='QUATERNION'
def camera(f,p,t,lens,roll=0,shake=1,fs=2.8):
    if CAM2: _v=V(p)-V(t); _v=M.Rotation(math.radians(CAM2[0]),3,'Z')@_v; _v.z+=CAM2[1]*_v.length; p=V(t)+_v; lens*=CAM2[2]; roll=-roll
    tt=f/FPS; p=V(p)+V((nz(tt,1.1,1),nz(tt,1.3,2),nz(tt,1.2,3)))*.02*shake; q=(V(t)-p).to_track_quat('-Z','Y')@Q((0,0,1),math.radians(roll+shake*1.0*nz(tt,.9,4))); cam.location=p; cam.rotation_quaternion=q; cd.lens=lens*(1.25 if WIDE else 1); cd.dof.focus_distance=(V(t)-p).length; cd.dof.aperture_fstop=fs
    cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_quaternion',frame=f); cd.keyframe_insert('lens',frame=f); cd.dof.keyframe_insert('focus_distance',frame=f)
# ---------- place: a wet tidal flat, sea and hills behind
def nodes(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; return m,t,t.nodes,t.nodes['Principled BSDF']
def ramp(t,src,stops):
    r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position,e[0].color=stops[0][0],(*stops[0][1],1); e[1].position,e[1].color=stops[-1][0],(*stops[-1][1],1)
    for q,c in stops[1:-1]: x=e.new(q); x.color=(*c,1)
    t.links.new(src,r.inputs[0]); return r.outputs[0]
def nse(t,sc,det=6,vec=None,rough=.55,dim=None):
    n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=rough
    if vec: t.links.new(vec,n.inputs['Vector'])
    return n.outputs[0]
def mud():
    m,t,n,p=nodes('mud'); g=n.new('ShaderNodeNewGeometry').outputs['Position']; mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/6,1/6,1/6); mp.inputs['Rotation'].default_value=(0,0,.4); t.links.new(g,mp.inputs[0])
    def im(f,d): x=n.new('ShaderNodeTexImage'); x.image=bpy.data.images.load(B+f); x.image.colorspace_settings.name='Non-Color' if d else 'sRGB'; t.links.new(mp.outputs[0],x.inputs[0]); return x.outputs[0]
    t.links.new(im('mud_c.png',0),p.inputs['Base Color']); t.links.new(im('mud_r.png',1),p.inputs['Roughness']); q=n.new('ShaderNodeNormalMap'); q.space='WORLD'; t.links.new(im('mud_n.png',1),q.inputs[1])
    g2=n.new('ShaderNodeNewGeometry'); a=n.new('ShaderNodeVectorMath'); t.links.new(q.outputs[0],a.inputs[0]); t.links.new(g2.outputs['Normal'],a.inputs[1]); u=n.new('ShaderNodeVectorMath'); u.operation='SUBTRACT'; t.links.new(a.outputs[0],u.inputs[0]); u.inputs[1].default_value=(0,0,1); w_=n.new('ShaderNodeVectorMath'); w_.operation='NORMALIZE'; t.links.new(u.outputs[0],w_.inputs[0]); t.links.new(w_.outputs[0],p.inputs['Normal']); return m
MUD=mud()
GN=230; GS=2.6; xs=np.linspace(-1,1,GN); xs=np.sign(xs)*np.abs(xs)**1.35*GS; GX,GY=np.meshgrid(xs,xs); RR=np.hypot(GX,GY)
def grid(name,X,Y,mat):
    n,mm=X.shape; vs=np.stack([X.ravel(),Y.ravel(),np.zeros(X.size)],1); i=np.arange(X.size).reshape(n,mm); q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); me=bpy.data.meshes.new(name); me.from_pydata(vs.tolist(),[],q.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(name,me); s.collection.objects.link(o); me.materials.append(mat); return o
pool=grid('pool',GX,GY,MUD)
L=np.array([[noise.fractal((x*5,y*5,.3),1,2,4) for x in xs] for y in xs])
a=np.r_[np.linspace(-60,-GS,14),np.linspace(GS,60,14)]
def ring(name,mat):
    me=bpy.data.meshes.new(name); o=60; g=GS; v_=[(-o,-o,0),(o,-o,0),(o,o,0),(-o,o,0),(-g,-g,0),(g,-g,0),(g,g,0),(-g,g,0)]; me.from_pydata(v_,[],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); ob=bpy.data.objects.new(name,me); s.collection.objects.link(ob); me.materials.append(mat)
ring('flat',MUD)
def sea():
    m,t,n,p=nodes('sea'); p.inputs['Base Color'].default_value=(.03,.13,.17,1); p.inputs['Roughness'].default_value=.12; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.6; b.inputs['Distance'].default_value=.5; g=n.new('ShaderNodeNewGeometry').outputs['Position']; t.links.new(nse(t,.5,6,g),b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal']); return m
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,560,.02)); o=bpy.context.object; o.scale=(2400,1000,1); o.data.materials.append(sea())
m,t,n,p=nodes('hill'); g=n.new('ShaderNodeNewGeometry').outputs['Position']; t.links.new(ramp(t,nse(t,.012,8,g,.65),[(.35,(.07,.12,.10)),(.5,(.13,.18,.13)),(.68,(.25,.26,.22))]),p.inputs['Base Color']); p.inputs['Roughness'].default_value=1; p.inputs['Emission Color'].default_value=(.30,.46,.68,1); p.inputs['Emission Strength'].default_value=.24; hill=m
hx=np.linspace(-700,700,150); hy=np.linspace(620,1000,40); HX,HY=np.meshgrid(hx,hy); ho=grid('hills',HX,HY,hill); z=np.array([[max(5,(130*noise.fractal((x*.0042,y*.0042,4.2),1,2.1,6)+58)*math.sin(math.pi*clamp((y-600)/400))) for x in hx] for y in hy]); co=np.zeros(HX.size*3); ho.data.vertices.foreach_get('co',co); co[2::3]=z.ravel(); ho.data.vertices.foreach_set('co',co)
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; t=w.node_tree; n=t.nodes; bg=n['Background']; sk=n.new('ShaderNodeTexSky'); print('sky',sk.sky_type)
sk.sun_elevation=math.radians(38); sk.sun_rotation=math.radians(215); sk.sun_disc=False; t.links.new(sk.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.13
# soft clouds
tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,3.2); t.links.new(tc.outputs['Generated'],mp.inputs[0]); cl=ramp(t,nse(t,2.3,9,mp.outputs[0],.6),[(.5,(0,)*3),(.72,(.85,)*3)]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(cl,mx.inputs[0]); t.links.new(sk.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(7,7.2,7.5,1); t.links.new(mx.outputs[2],bg.inputs[0])
import os
if SHOT=='SKY':
    for o in list(bpy.data.objects):
        if o.type=='MESH': o.hide_render=True
    cd.type='PANO'; cd.panorama_type='EQUIRECTANGULAR'; cam.rotation_mode='XYZ'; cam.rotation_euler=(math.pi/2,0,0); r=s.render; r.engine='CYCLES'; s.cycles.samples=8; r.resolution_x,r.resolution_y=4096,2048; s.view_settings.view_transform='Raw'; r.image_settings.file_format='HDR'; r.filepath=B+'sky.hdr'; bpy.ops.render.render(write_still=True); sys.exit()
e_=n.new('ShaderNodeTexEnvironment'); e_.image=bpy.data.images.load(B+'sky.hdr'); t.links.new(e_.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.0; bpy.data.materials['hair'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.72; w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=256
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(50),0,math.radians(-38))); l=bpy.context.object.data; l.energy=4.2; l.angle=.02; l.color=(1,.93,.83)
for nm_,k_ in(('clothes',1.25),('skin',1.12)):
    t=bpy.data.materials[nm_].node_tree; p=t.nodes['Principled BSDF']; o_=p.inputs['Base Color'].links[0].from_socket; q=t.nodes.new('ShaderNodeHueSaturation'); q.inputs['Saturation'].default_value=k_; t.links.new(o_,q.inputs['Color']); t.links.new(q.outputs[0],p.inputs['Base Color'])
# wet mud on his clothes and arms, below a wavy line
for nm in('clothes','skin'):
    t=bpy.data.materials[nm].node_tree; p=t.nodes['Principled BSDF']; g=t.nodes.new('ShaderNodeNewGeometry').outputs['Position']; sp=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(g,sp.inputs[0]); a=t.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; t.links.new(nse(t,9,5,g),a.inputs[0]); a.inputs[1].default_value=-.55; t.links.new(sp.outputs[2],a.inputs[2]); mr=t.nodes.new('ShaderNodeMapRange'); t.links.new(a.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=-.19 if nm=='clothes' else -.26; mr.inputs[2].default_value=-.13 if nm=='clothes' else -.22; mr.inputs[3].default_value=1; mr.inputs[4].default_value=0
    old=p.inputs['Base Color'].links[0].from_socket; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(mr.outputs[0],mx.inputs[0]); t.links.new(old,mx.inputs[6]); mx.inputs[7].default_value=(.17,.115,.068,1); t.links.new(mx.outputs[2],p.inputs['Base Color'])
    rr=t.nodes.new('ShaderNodeMix'); t.links.new(mr.outputs[0],rr.inputs[0]); rr.inputs[2].default_value=p.inputs['Roughness'].default_value; rr.inputs[3].default_value=.2; t.links.new(rr.outputs[0],p.inputs['Roughness'])
def brown(m):   # short01 is printed near-black; read its strands as brown
    t=m.node_tree; p=t.nodes['Principled BSDF']; o=p.inputs['Base Color'].links[0].from_socket; t.links.new(ramp(t,o,[(0,(.022,.012,.007)),(.05,(.075,.040,.020)),(.22,(.20,.115,.06))]),p.inputs['Base Color'])
brown(bpy.data.materials['hair'])
# ---------- mud thrown up: stretched, wet, falls back
def throw(events,F):
    r=random.Random(3); me=bpy.data.meshes.new('blob'); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); src=bpy.context.object; src.data.materials.append(MUD); bpy.ops.object.shade_smooth()
    for q in src.data.vertices: q.co*=1+.5*noise.noise(q.co*1.6)
    base=src.data; src.hide_render=True
    for (te,x,y,n_,sp) in events:
        for i in range(n_):
            a=r.random()*6.283; v0=V((math.cos(a)*sp*r.uniform(.15,.7),math.sin(a)*sp*r.uniform(.15,.7),sp*r.uniform(.5,1.25))); sz=.006+.03*r.random()**3.2; o=bpy.data.objects.new('b',base); s.collection.objects.link(o); o.rotation_mode='QUATERNION'; tl=2*v0.z/9.8; p0=V((x+math.cos(a)*.16,y+math.sin(a)*.13,-.02))
            for f in range(F+2):
                t=f/FPS-te; on=0<=t<=tl; tt=clamp(t,0,tl); q=p0+v0*tt-V((0,0,4.9*tt*tt)); vv=v0-V((0,0,9.8*tt)); st=1+min(1.6,vv.length*.28)
                if -.1<t<tl+.1: o.location=q; o.rotation_quaternion=vv.to_track_quat('Z','Y'); k=sz if on else 0; o.scale=(k/st**.5,k/st**.5,k*st); [o.keyframe_insert(c,frame=f) for c in('location','rotation_quaternion','scale')]
            o.animation_data or setattr(o,'hide_render',True)
def surface(t,amp,hits,rad=(.185,.13),cx=(0,0)):
    x=(GX-cx[0])/rad[0]; y=(GY-cx[1])/rad[1]; e=np.hypot(x,y); d=np.maximum(0,e-1)*.2
    h=.012*L-.02*np.exp(-(d/.02)**2)+(.018+.012*amp)*np.exp(-((d-.04)/.035)**2)*(1+1.3*L)
    for te,k in hits:
        u=t-te
        if u>0: fr=u*1.0; h=h+k*.034*np.exp(-u*2.0)*np.cos((d-fr)*24)*np.exp(-((d-fr)/.15)**2)*(1+.6*L)
    h=h+.007*amp*np.sin(d*30-t*13)*np.exp(-d*3.2); h*=np.clip((GS-RR)/.7,0,1); co=np.zeros(GX.size*3); pool.data.vertices.foreach_get('co',co); co[2::3]=h.ravel(); pool.data.vertices.foreach_set('co',co); pool.data.update()
# ---------- the shots
RZ=0
if SHOT in 'AD':    # thrashing, low tilted camera moving in
    T=2.0 if SHOT=='A' else 2.2; hits=[(-.35,.8),(.42,1.),(1.08,1.),(1.7,.8)]; ev=[(-.25,.2,-.1,26,2.0),(.42,.38,-.3,44,2.7),(1.08,-.38,-.3,44,2.7),(1.7,.2,-.25,30,2.2)]; amp=lambda t:1
    def frame(t,f):
        t0=t; t=t if SHOT=='A' else 2.15-t if False else t
        sk=keys(t,[(0,-.62),(.42,-.60),(.62,-.66),(1.08,-.655),(1.3,-.71),(2.1,-.74)]); S0=-sk
        la=keys(t,[(-.3,(.62,-.1,1.5)),(.12,(.5,-.18,1.78)),(.42,(.46,-.42,S0+.06)),(.7,(.48,-.44,S0+.03)),(1.08,(.66,.0,1.42)),(1.4,(.5,-.2,1.72)),(1.7,(.44,-.42,S0+.06)),(2.1,(.46,-.4,S0+.05))])
        ra=keys(t,[(-.3,(-.46,-.4,S0+.05)),(.12,(-.5,-.4,S0+.04)),(.5,(-.66,.02,1.45)),(.8,(-.5,-.16,1.76)),(1.08,(-.45,-.42,S0+.06)),(1.4,(-.47,-.43,S0+.03)),(1.75,(-.64,0,1.4)),(2.1,(-.55,-.1,1.6))])
        le=keys(t,[(-.3,(4,8,6)),(.12,(-6,10,14)),(.45,(20,-9,-12)),(.75,(12,-13,-8)),(.95,(-4,-10,-14)),(1.12,(21,10,13)),(1.42,(10,13,8)),(1.75,(18,-8,-10)),(2.1,(8,-10,-6))])
        lk=keys(t,[(-.3,(0,0,0)),(.2,(-14,4,-10)),(.55,(16,-4,14)),(.95,(-10,-6,18)),(1.25,(16,4,-14)),(1.7,(4,0,-4)),(2.1,(-4,0,4))])
        P=Pose(); struggle(P,t,S0,1,la,ra,le,lk); bake(P,f,(0,0,sk),0); face(0,fear(1,.62+.38*math.sin(t*7.5)),f); eyes(f,.25*nz(t,2.2,8),-.1+.2*nz(t,1.7,9))
        k=ss(t/2.1); camera(f,(1.35-.55*k,-2.75+.35*k,.34+.1*k),(.02,0,.50),40,-7,1.6) if SHOT=='A' else camera(f,(-1.05+.3*k,-1.75+.1*k,.16+.05*k),*(((0,-.1,.42),27,5) if WIDE else ((0,-.1,.30),36,8)),2.2,2.2)
elif SHOT=='B':  # freezes: panting, looks down, then straight at us
    T=1.4; hits=[(-.5,.5)]; ev=[]; amp=lambda t:.25*math.exp(-t*1.5)
    def frame(t,f):
        br=math.sin(t*8.2); sk=-.735-.003*t; S0=-sk; P=Pose(); la=(.47,-.36,S0+.05+.006*br); ra=(-.47,-.36,S0+.05-.004*br)
        lk=keys(t,[(-.2,(6,2,10)),(.25,(20,3,6)),(.75,(22,0,-6)),(1.05,(3,-3,-3)),(1.5,(1,-4,-5)),(2,(3,-3,-4))]); struggle(P,t,S0,.06,la,ra,(10+1.8*br,1.5*nz(t,1.1,5),2*nz(t,.8,6)),lk+np.array([1.2*br,0,2*nz(t,2,3)])); bake(P,f,(0,0,sk),0)
        F=fear(.95,.38+.16*br); bl=max(math.exp(-((t-.95)/.045)**2),math.exp(-((t-1.62)/.045)**2)); F.update({'eye-left-closure':bl,'eye-right-closure':bl,'eye-left-opened-up':.9*(1-bl),'eye-right-opened-up':.9*(1-bl)}); face(0,F,f)
        eyes(f,keys(t,[(0,.2),(.4,-.15),(.8,.1),(1.02,.08),(1.3,.06),(2,.06)]),keys(t,[(0,-.3),(.8,-.35),(1.02,-.02),(2,0)]))
        k=ss(t/1.4); camera(f,(.38-.1*k,-1.35+.22*k,.86),(.02,-.12,.83),58,3,1.0,2.2)
else:            # drops: knees, thighs, waist
    T=2.7; hits=[(1.0,1.1),(1.5,1.1),(2.08,1.3)]; ev=[(1.0,0,0,44,2.0),(1.5,0,0,44,2.0),(2.08,0,0,64,2.5)]; amp=lambda t:.8
    def frame(t,f):
        sk=keys(t,[(0,-.30),(.5,-.32),(.97,-.33),(1.11,-.55),(1.21,-.525),(1.47,-.535),(1.61,-.76),(1.72,-.735),(2.05,-.745),(2.2,-1.0),(2.33,-.965),(2.9,-.985)]); v=0
        for te in(1.0,1.5,2.08): u=t-te; v+=math.exp(-u*5)*ss(u/.12) if u>0 else 0
        S0=-sk; hgt=1.42+.34*v; w=.62-.05*v; sw=.06*math.sin(t*9); dn=ss((t-2.4)/.4); la=np.array((w,-.12+sw,hgt))*(1-dn)+np.array((.5,-.36,S0+.05))*dn; ra=np.array((-w,-.12-sw,hgt+.03*math.sin(t*11)))*(1-dn)+np.array((-.5,-.36,S0+.05))*dn
        P=Pose(); struggle(P,t,S0,.7,la,ra,(4+15*v,5*math.sin(t*3.4),6*math.sin(t*2.7)),(16-26*v,0,8*math.sin(t*3))); bake(P,f,(0,0,sk),0); face(0,fear(1,.35+.65*v),f); eyes(f,.1*nz(t,2,8),-.25+.25*v)
        k=ss(t/2.7); camera(f,(-1.5+.35*k,-3.1+.35*k,1.42-.2*k),(0,0,.62-.2*k),40,4,1.6)
F=int(os.environ.get('LF',0)) or int(T*FPS); throw(ev,F)
for f in range(-1,F+2): frame(f/FPS,f)
r=s.render; r.engine='CYCLES'; s.cycles.samples=int(sys.argv[5]) if len(sys.argv)>5 else 14; r.threads_mode='FIXED'; r.threads=int(sys.argv[6]) if len(sys.argv)>6 else 4; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.06; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.denoising_quality='BALANCED'; s.cycles.denoising_prefilter='FAST'; s.cycles.max_bounces=3; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=2; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; r.use_persistent_data=True; r.resolution_x,r.resolution_y=RX,RX*(9 if WIDE else 16)//(16 if WIDE else 9); r.use_motion_blur=True; r.motion_blur_shutter=.5
s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; s.view_settings.exposure=-.12; r.image_settings.file_format='JPEG'; r.image_settings.quality=96
fr=[int(x) for x in FR.strip(',').split(',')] if ',' in FR else ([int(FR)] if FR[:3]!='all' else range(F))
for f in fr:
    surface(f/FPS,amp(f/FPS),hits); s.frame_set(f); r.filepath=f'{OUT}/{SHOT}_{f:04d}.jpg'; t0=time.time(); bpy.ops.render.render(write_still=True); print('done',SHOT,f,round(time.time()-t0,1),flush=True)
