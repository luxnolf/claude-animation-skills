import os
B=os.environ['WORK'].rstrip('/')+'/'
import numpy as np
from PIL import Image
n=2048; r=np.random.default_rng(4); fx=np.fft.fftfreq(n)*n; K=np.hypot(*np.meshgrid(fx,fx)); K[0,0]=1
def N(lo,hi,p,seed):
    r=np.random.default_rng(seed); a=np.fft.fft2(r.standard_normal((n,n)))*K**-p*(K>=lo)*(K<=hi); z=np.fft.ifft2(a).real; return z/z.std()
big=N(2,40,1.9,1); mid=N(12,160,1.6,2); fine=N(120,900,1.0,3); col=N(3,500,1.5,4)
h=big*.020+mid*.0075+fine*.0011; h=np.where(h<-.017,-.017+(h+.017)*.12,h)   # flat puddles in the low spots
wet=np.clip((-.004-h)/.012,0,1); L=6.; dx=(np.roll(h,-1,1)-np.roll(h,1,1))*n/L/2; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*n/L/2; z=1/np.sqrt(dx*dx+dy*dy+1); nm=np.stack([-dx*z,dy*z,z],-1)*.5+.5
c=np.clip(.5+col*.2,0,1)[...,None]; a,b,d=[np.array(x) for x in((.075,.050,.030),(.125,.087,.054),(.205,.150,.095))]; C=np.where(c<.5,a+(b-a)*c*2,b+(d-b)*(c-.5)*2)*(1-.45*wet[...,None]); C=np.where(C<.0031,C*12.92,1.055*C**(1/2.4)-.055)
R=.62-.54*wet**.7+.05*fine*.3
for x,f in((C,'mud_c'),(nm,'mud_n'),(np.repeat(R[...,None],3,2),'mud_r')): Image.fromarray((np.clip(x,0,1)*255).astype('uint8')).save(B+f+'.png')
# plain coloured shirt over the supplied clothes picture (removes its printed logo)
i=Image.open(B+'mha/base/clothes/male_casualsuit06/male_casualsuit06_diffuse.png').convert('RGB').resize((1024,1024),Image.LANCZOS)
q=Image.effect_noise((1024,424),26).convert('L'); i.paste(Image.merge('RGB',[q.point(lambda x,c=c:int(c*(.93+.14*x/255))) for c in (214,150,28)]),(0,0)); i.save(B+'shirt.png')
