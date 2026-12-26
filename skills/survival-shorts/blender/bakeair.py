"""Ground picture and cloud sprites for the sky shots."""
import numpy as np,sys,bpy,math
from PIL import Image
import os; B=os.environ['WORK'].rstrip('/')+'/'
n=4096; r=np.random.default_rng(4); k=np.hypot(*np.meshgrid(np.fft.fftfreq(n)*n,np.fft.rfftfreq(n)*n,indexing='ij'))
def nz(lo,hi,p,seed):   # smooth noise between two scales (cycles over the picture)
    q=np.random.default_rng(seed).standard_normal((n,n)); f=np.fft.rfft2(q)*np.where((k>=lo)&(k<=hi),np.maximum(k,1)**-p,0); a=np.fft.irfft2(f,(n,n)); return a/a.std()
W=8000; x=(np.arange(n)+.5)/n*W-W/2; X,Y=np.meshgrid(x,-x)
big=nz(1,60,1.6,1); med=nz(8,300,1.2,2); fine=nz(300,1500,.4,3); trees=nz(700,1700,.1,4)
sh=np.hypot((X+850)/900,(Y-50)/1150)+.13*big+.02*med; lake=np.clip((1-sh)/.012,0,1); beach=np.clip(1-np.abs(sh-1.012)/.014,0,1)
river=np.clip(1-np.abs(Y-(600*np.sin(X/900)+900+90*big))/22,0,1)*(X<-300); lake=np.maximum(lake,river)
fm=np.clip((np.tanh((X-120)/260)+.5*big+.25*med+.35)/.10,0,1); 
c=lambda *a:np.array(a,np.float32)
forest=c(.022,.052,.020)*(1+.38*trees+.22*fine+.18*med)[...,None].clip(.25,2.4)
# fields: patchwork
fx=np.floor((X*.96+Y*.28)/310+.22*big); fy=np.floor((Y*.96-X*.28)/230+.1*big); h=(np.sin(fx*12.9898+fy*78.233)*43758.5453)%1; pal=np.array([(.12,.15,.045),(.20,.19,.07),(.085,.13,.035),(.27,.23,.11),(.10,.16,.05),(.17,.13,.075)],np.float32); field=pal[(h*6).astype(int)]*(1+.07*fine+.10*med)[...,None].clip(.5,1.6)
ed=np.minimum(np.abs(((X*.96+Y*.28)/310+.22*big)%1-.5),np.abs(((Y*.96-X*.28)/230+.1*big)%1-.5)); hedge=np.clip((ed-.482)/.008,0,1)[...,None]; field=field*(1-hedge)+c(.03,.06,.022)*hedge
col=field*(1-fm[...,None])+forest*fm[...,None]; col=col*(1-beach[...,None])+c(.34,.30,.20)*beach[...,None]
dp=np.clip((1-sh)/.35,0,1)[...,None]; wat=c(.035,.17,.18)*(1-dp)+c(.008,.05,.085)*dp; col=col*(1-lake[...,None])+wat*lake[...,None]
e=np.clip((np.maximum(abs(X),abs(Y))-3300)/650,0,1)[...,None]; col=col*(1-e)+c(.07,.10,.045)*(1+.2*med[...,None])*e; lake=lake*(1-e[...,0])
s=np.where(col<.0031308,col*12.92,1.055*np.clip(col,1e-6,1)**(1/2.4)-.055); Image.fromarray((np.clip(s,0,1)*255).astype('u1')).save(B+'pf/ground.png'); Image.fromarray((lake*255).astype('u1')).save(B+'pf/lake.png'); Image.fromarray((np.clip(s,0,1)*255).astype('u1')).resize((800,800)).save(B+'pf/ground_s.jpg')
# cloud sprites from a real volume
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; r=s.render; r.engine='CYCLES'; r.film_transparent=True; r.resolution_x,r.resolution_y=640,420; s.cycles.samples=40; s.cycles.use_denoising=True; s.cycles.volume_bounces=4; s.cycles.max_bounces=5; r.threads_mode='FIXED'; r.threads=4
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.60,.95,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(48),0,math.radians(-38))); bpy.context.object.data.energy=5
bpy.ops.mesh.primitive_cube_add(size=2,location=(0,0,0)); o=bpy.context.object; o.scale=(3.2,1.8,1.9)
m=bpy.data.materials.new('c'); m.use_nodes=True; t=m.node_tree; N=t.nodes; N.clear(); out=N.new('ShaderNodeOutputMaterial'); v=N.new('ShaderNodeVolumePrincipled'); t.links.new(v.outputs[0],out.inputs['Volume']); v.inputs['Color'].default_value=(1,1,1,1); v.inputs['Anisotropy'].default_value=.3
g=N.new('ShaderNodeNewGeometry').outputs['Position']; ad=N.new('ShaderNodeVectorMath'); t.links.new(g,ad.inputs[0]); nn=N.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value=.85; nn.inputs['Detail'].default_value=9; nn.inputs['Roughness'].default_value=.62; t.links.new(ad.outputs[0],nn.inputs['Vector'])
mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/3,1/1.7,1/1.5); mp.inputs['Location'].default_value=(0,0,.22); t.links.new(g,mp.inputs[0]); ln=N.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; t.links.new(mp.outputs[0],ln.inputs[0])
a=N.new('ShaderNodeMath'); a.operation='SUBTRACT'; t.links.new(nn.outputs[0],a.inputs[0]); b=N.new('ShaderNodeMath'); b.operation='MULTIPLY_ADD'; t.links.new(ln.outputs['Value'],b.inputs[0]); b.inputs[1].default_value=.42; b.inputs[2].default_value=.17; t.links.new(b.outputs[0],a.inputs[1]); mr=N.new('ShaderNodeMapRange'); t.links.new(a.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.09; mr.inputs[3].default_value=0; mr.inputs[4].default_value=9; t.links.new(mr.outputs[0],v.inputs['Density']); o.data.materials.append(m)
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); s.collection.objects.link(cam); s.camera=cam; cam.location=(0,-20,0); cam.rotation_euler=(math.pi/2,0,0); cd.type='ORTHO'; cd.ortho_scale=6.6
r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_mode='RGBA'
for i in range(4):
    ad.inputs[1].default_value=(i*13.7,i*5.1,i*3.3); r.filepath=B+f'pf/cloud{i}.exr'; bpy.ops.render.render(write_still=True); im=bpy.data.images.load(r.filepath); p=np.array(im.pixels[:],np.float32).reshape(420,640,4)[::-1]; np.save(B+f'pf/cloud{i}.npy',p); print('cloud',i,p[...,3].mean(),p.max(),flush=True)
    bgk=np.array([.25,.42,.7]); q=p[...,:3]+(1-p[...,3:])*bgk; Image.fromarray((np.clip(q,0,1)**.45*255).astype('u1')).save(B+f'pf/cloud{i}.jpg')
