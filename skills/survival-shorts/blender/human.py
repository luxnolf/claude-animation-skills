"""Builds a realistic, riggable person from MakeHuman's data files (body, skin, clothes, hair, face shapes).
python human.py out.blend [suit] [shoes] [hair]"""
import bpy, sys, os, json, gzip, glob, re
import numpy as np
from mathutils import Vector as V
B=os.environ['WORK'].rstrip('/')+'/'; D=B+'mpfb2/src/mpfb/data/'; A=B+'mha/base/'
import os as _o; RACE=_o.environ.get('RACE','caucasian'); SKIN=_o.environ.get('SKIN','young_lightskinned_male_diffuse.png'); PLAIN=_o.environ.get('PLAIN','1')=='1'; GEN=_o.environ.get('GEN','male'); AGE=_o.environ.get('AGE','young')
out,suit,shoes,hair=(sys.argv[1:]+['man.blend','male_casualsuit06','shoes04','short02'][len(sys.argv)-1:])[:4]
S=.1
def rd(p): return (gzip.open(p,'rt') if p.endswith('.gz') else open(p,encoding='utf8',errors='ignore')).read().splitlines()
def obj(p):
    v,vt,f,g=[],[],[],None
    for l in rd(p):
        a=l.split()
        if not a: continue
        if a[0]=='v': v.append([float(x) for x in a[1:4]])
        elif a[0]=='vt': vt.append([float(x) for x in a[1:3]])
        elif a[0]=='g': g=a[1] if len(a)>1 else None
        elif a[0]=='f':
            c=[x.split('/') for x in a[1:]]; f.append((g,[int(x[0])-1 for x in c],[int(x[1])-1 if len(x)>1 and x[1] else -1 for x in c]))
    return np.array(v),vt,f
def target(name):
    d=np.zeros((N,3))
    for l in rd(D+'targets/'+name+'.target.gz'):
        a=l.split()
        if len(a)==4 and a[0][0]!='#': d[int(a[0])]=[float(x) for x in a[1:]]
    return d
v,vt,F=obj(D+'3dobjs/base.obj'); N=len(v)
U='macrodetails/universal-'+GEN+'-'+AGE+'-'
for n,w in {'macrodetails/'+RACE+'-'+GEN+'-'+AGE:1,U+'averagemuscle-averageweight':.6 if GEN=='male' else 1,U+'maxmuscle-averageweight':.4 if GEN=='male' else 0}.items(): v=v+(w*target(n) if w else 0)
for p in glob.glob(D+'targets/macrodetails/proportions/'+GEN+'-'+AGE+'-averagemuscle-averageweight-idealproportions*'): v=v+.6*target(os.path.relpath(p,D+'targets/')[:-10])
gr={}
for g,f,_ in F: gr.setdefault(g,set()).update(f)
v[:,1]-=v[list(gr['body'])][:,1].min()
conv=lambda a: np.stack([a[:,0],-a[:,2],a[:,1]],1)*S
UN='expression/units/caucasian/'
KEYS={k:target(UN+k) for k in ['mouth-open','mouth-depression-retraction','mouth-retraction','mouth-corner-puller','mouth-elevation','mouth-compression','mouth-parling','eye-left-opened-up','eye-right-opened-up','eye-left-closure','eye-right-closure','eye-left-slit','eye-right-slit','eyebrows-left-inner-up','eyebrows-right-inner-up','eyebrows-left-up','eyebrows-right-up','eyebrows-left-down','eyebrows-right-down','nose-compression','neck-platysma']}
bpy.ops.wm.read_factory_settings(use_empty=True); col=bpy.context.scene.collection
# skeleton
R=json.load(open(D+'rigs/standard/rig.game_engine.json')); R=R.get('bones',R)
def at(p):
    s=p['strategy']
    q=v[list(gr[p['cube_name']])].mean(0) if s=='CUBE' else v[p['vertex_index']] if s=='VERTEX' else v[p['vertex_indices']].mean(0) if s=='MEAN' else None
    return V(conv(np.array([q]))[0]) if q is not None else V((p['default_position']))
ad=bpy.data.armatures.new('rig'); rig=bpy.data.objects.new('rig',ad); col.objects.link(rig); bpy.context.view_layer.objects.active=rig; bpy.ops.object.mode_set(mode='EDIT')
for n,b in R.items():
    e=ad.edit_bones.new(n); e.head=at(b['head']); e.tail=at(b['tail']); e.roll=b.get('roll',0)
    if (e.tail-e.head).length<.005: e.tail=e.head+V((0,0,.05))
for n,b in R.items():
    if b.get('parent'): ad.edit_bones[n].parent=ad.edit_bones[b['parent']]
bpy.ops.object.mode_set(mode='OBJECT')
W=json.load(open(D+'rigs/standard/weights.game_engine.json'))['weights']; bn=list(W); wm=np.zeros((N,len(bn)))
for i,n in enumerate(bn):
    for a,x in W[n]: wm[a,i]=x
def img(p,data=False):
    i=bpy.data.images.load(p); i.pack(); i.colorspace_settings.name='Non-Color' if data else 'sRGB'; return i
def material(name,diff,normal=None,rough=.8,alpha=False,sss=0,bump=0,tint=None,ns=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; p.inputs['Roughness'].default_value=rough
    x=t.nodes.new('ShaderNodeTexImage'); x.image=img(diff); c=x.outputs[0]
    if tint: h=t.nodes.new('ShaderNodeMix'); h.data_type='RGBA'; h.blend_type='MULTIPLY'; h.inputs[0].default_value=1; h.inputs[7].default_value=(*tint,1); t.links.new(c,h.inputs[6]); c=h.outputs[2]
    t.links.new(c,p.inputs['Base Color'])
    if alpha: t.links.new(x.outputs[1],p.inputs['Alpha'])
    if normal: y=t.nodes.new('ShaderNodeTexImage'); y.image=img(normal,True); z=t.nodes.new('ShaderNodeNormalMap'); z.inputs[0].default_value=ns; t.links.new(y.outputs[0],z.inputs[1]); t.links.new(z.outputs[0],p.inputs['Normal'])
    if sss: p.inputs['Subsurface Weight'].default_value=sss; p.inputs['Subsurface Radius'].default_value=(1,.35,.2); p.inputs['Subsurface Scale'].default_value=.012
    if bump: y=t.nodes.new('ShaderNodeTexNoise'); y.inputs['Scale'].default_value=420; z=t.nodes.new('ShaderNodeBump'); z.inputs['Strength'].default_value=bump; z.inputs['Distance'].default_value=.001; t.links.new(y.outputs[0],z.inputs['Height']); t.links.new(z.outputs[0],p.inputs['Normal'])
    return m
def build(name,co,vt,faces,wt,keys,mat,sub=1):
    used=sorted({i for _,f,_ in faces for i in f}); mp={o:i for i,o in enumerate(used)}
    me=bpy.data.meshes.new(name); me.from_pydata(conv(co[used]).tolist(),[],[[mp[i] for i in f] for _,f,_ in faces])
    uv=me.uv_layers.new(); k=0
    for _,f,t in faces:
        for j in t: uv.data[k].uv=vt[j] if j>=0 else (0,0); k+=1
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(name,me); col.objects.link(o); me.materials.append(mat)
    wu=wt[used]
    for i,n in enumerate(bn):
        ix=np.nonzero(wu[:,i]>.001)[0]
        if len(ix):
            g=o.vertex_groups.new(name=n)
            for a in ix: g.add([int(a)],float(wu[a,i]),'REPLACE')
    base=conv(co[used])
    for n,d in keys.items():
        dd=conv(d[used])
        if np.abs(dd).max()<1e-5: continue
        if not me.shape_keys: o.shape_key_add(name='Basis')
        sk=o.shape_key_add(name=n); sk.data.foreach_set('co',(base+dd).ravel()); sk.value=0
    m=o.modifiers.new('arm','ARMATURE'); m.object=rig; o.parent=rig
    if sub: m=o.modifiers.new('sub','SUBSURF'); m.levels=0; m.render_levels=sub
    return o
gone=set()
def asset(folder,name,mat,sub=1,cover=True):
    p=A+folder+'/'; mc=glob.glob(p+'*.mhclo')[0]; sc={}; rows=[]; sec=None; of=None
    for l in rd(mc):
        a=l.split()
        if not a or a[0][0]=='#': continue
        if a[0] in('x_scale','y_scale','z_scale'): i='xyz'.index(a[0][0]); sc[i]=abs(v[int(a[1])][i]-v[int(a[2])][i])/float(a[3])
        elif a[0]=='obj_file': of=a[1]
        elif a[0]=='verts': sec='v'
        elif a[0]=='delete_verts': sec='d'
        elif sec=='v' and re.match(r'^\d',a[0]): rows.append([int(a[0])]*3+[1,0,0,0,0,0] if len(a)==1 else [int(x) for x in a[:3]]+[float(x) for x in a[3:9]])
        elif sec=='d' and cover:
            q=' '.join(a).replace(' - ','-').split()
            for x in q:
                if re.match(r'^\d+-\d+$',x): s,e=map(int,x.split('-')); gone.update(range(s,e+1))
                elif x.isdigit(): gone.add(int(x))
        elif a[0][0].isalpha() and a[0] not in('material','vertexboneweights_file'): sec=None
    r=np.array(rows); ix=r[:,:3].astype(int); w=r[:,3:6]; s=np.array([sc.get(i,1) for i in range(3)])
    lerp=lambda a: (a[ix]*w[:,:,None]).sum(1)
    _,t,f=obj(p+of); return build(name,lerp(v)+r[:,6:9]*s,t,f,lerp(wm),{k:lerp(d) for k,d in KEYS.items()},mat,sub)
pic=lambda f,k: (glob.glob(A+f+'/*'+k+'.png')+[None])[0]
SH=B+'shirt.png' if PLAIN else pic('clothes/'+suit,'diffuse')
asset('clothes/'+suit,'clothes',material('clothes',SH,pic('clothes/'+suit,'normal'),.85,ns=1.4))
asset('clothes/'+shoes,'shoes',material('shoes',pic('clothes/'+shoes,'diffuse'),pic('clothes/'+shoes,'normal'),.5))
asset('hair/'+hair,'hair',material('hair',pic('hair/'+hair,'diffuse'),None,.5,True),0,False)
asset('eyebrows/eyebrow001','brows',material('brows',glob.glob(A+'eyebrows/eyebrow001/*.png')[0],None,.8,True),0,False)
asset('eyelashes/eyelashes01','lashes',material('lashes',glob.glob(A+'eyelashes/eyelashes01/*.png')[0],None,.6,True),0,False)
asset('teeth/teeth_base','teeth',material('teeth',glob.glob(A+'teeth/**/teeth*.png',recursive=True)[0],None,.25),1,False)
skin=material('skin',A+'skins/textures/'+SKIN,None,.47,sss=.16,bump=.12)
body=build('body',v,vt,[x for x in F if x[0]=='body' and not all(i in gone for i in x[1])],wm,KEYS,skin)
# eyes: real spheres with an iris, so he can look around
def eyemat():
    m=bpy.data.materials.new('eye'); m.use_nodes=True; t=m.node_tree; n=t.nodes; p=n['Principled BSDF']; p.inputs['Roughness'].default_value=.04; p.inputs['Coat Weight'].default_value=1
    c=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); t.links.new(c.outputs['Object'],sp.inputs[0]); a=n.new('ShaderNodeCombineXYZ'); t.links.new(sp.outputs[0],a.inputs[0]); t.links.new(sp.outputs[2],a.inputs[1])
    l=n.new('ShaderNodeVectorMath'); l.operation='LENGTH'; t.links.new(a.outputs[0],l.inputs[0]); r=n.new('ShaderNodeValToRGB'); t.links.new(l.outputs['Value'],r.inputs[0]); e=r.color_ramp.elements
    e[0].position=0; e[0].color=(.004,.004,.004,1); e[1].position=.17; e[1].color=(.005,.004,.004,1)
    for q,k in [(.19,(.16,.075,.03,1)),(.33,(.1,.045,.018,1)),(.42,(.03,.015,.01,1)),(.46,(.75,.7,.66,1)),(.9,(.72,.6,.56,1))]: x=e.new(q); x.color=k
    t.links.new(r.outputs[0],p.inputs['Base Color']); return m
em=eyemat()
for s_ in 'lr':
    q=conv(v[list(gr['helper-%s-eye'%s_])]); c=(q.max(0)+q.min(0))/2; rad=(q[:,0].max()-q[:,0].min())/2
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=1,location=c); o=bpy.context.object; o.name='eye_'+s_; o.scale=[rad]*3; o.data.materials.append(em); bpy.ops.object.shade_smooth()
    w=o.matrix_world.copy(); bpy.context.view_layer.update(); o.parent=rig; o.parent_type='BONE'; o.parent_bone='head'; bpy.context.view_layer.update(); o.matrix_world=bpy.data.objects['eye_'+s_].matrix_world.__class__.LocRotScale(V(c),None,V([rad]*3)); o.rotation_mode='XYZ'
print({o.name:len(o.data.vertices) for o in bpy.data.objects if o.type=='MESH'}, 'hidden',len(gone))
bpy.ops.wm.save_as_mainfile(filepath=B+out)
