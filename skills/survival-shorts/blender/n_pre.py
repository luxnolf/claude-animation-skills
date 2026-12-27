# shared start of the new widescreen scenes: python n_xxx.py <shot> <frame|f1,f2|all> <outdir> [width] [samples] [threads]
import os,sys,json
HERE=os.path.dirname(os.path.abspath(__file__)); SHOT=sys.argv[1]; FPS_=float(os.environ.get('FPS','30'))
SEC=dict(score=6.26,score1=5.65,score2=5.8,score3=5.48,score4=3.66,scoreall=1.89,phone=2.19,railpull=2.67,bettyrides=4.33,otis=4.65,otiscut=4.65,beach=1.91,firststep=1.91,firststep2=1.91,sandgrains=4.3,carlift=3.67,bag=3.26,road=1.48,road2=1.48,floating=2.25,floating2=2.25,dark=3.19,phoneout=3.03,nightcar=3.02,wreck=4.17,certificate=4.17,storm=3.96,seat=3.96,seat2=3.96,jungle=3.93,stream=3.93)
F=int(SEC[SHOT]*FPS_)+3; T=SEC[SHOT]; FONT=os.environ['WORK'].rstrip('/')+'/font/m.ttf'
def rd(n): return open(os.path.join(HERE,n)).read()
def text(body,p,size,mat,rot=(90,0,0),ext=.004,align='CENTER',par=None,font=FONT):
    bpy.ops.object.text_add(); o=bpy.context.object; o.data.body=body; o.data.align_x=align; o.data.align_y='CENTER'; o.data.size=size; o.data.extrude=ext; o.data.font=bpy.data.fonts.load(font,check_existing=True); o.data.materials.append(mat); o.location=p; o.rotation_euler=[math.radians(a) for a in rot]; o.parent=par; return o
