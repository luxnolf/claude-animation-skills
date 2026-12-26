import os,numpy as np
from PIL import Image
B=os.environ['WORK'].rstrip('/')+'/'; W,H=2048,1024   # 4.8 m x 2.4 m
fx=np.fft.fftfreq(W)*W; fy=np.fft.fftfreq(H)*H*2; K=np.hypot(*np.meshgrid(fx,fy)); K[0,0]=1
def N(lo,hi,p,seed,sx=1): 
    r=np.random.default_rng(seed); k=np.hypot(np.meshgrid(fx,fy)[0]*sx,np.meshgrid(fx,fy)[1]); k[0,0]=1; a=np.fft.fft2(r.standard_normal((H,W)))*k**-p*(k>=lo)*(k<=hi); z=np.fft.ifft2(a).real; return z/z.std()
y=np.linspace(0,1,H)[:,None]; st=N(3,140,1.1,1,9); g=N(180,1000,.3,2); m=N(3,60,1.6,3); warp=y+.012*m
band=np.interp(warp,[0,.03,.05,.12,.3,.32,.5,.56,.75,.78,1],[.35,.4,.8,.95,1.05,.8,.95,.75,.85,.65,.55])
v=np.clip(band*(1+.07*st+.17*g+.10*m),.12,1.6)[...,None]; C=np.array([.36,.235,.125])*v
peb=N(26,90,.6,7); q=np.clip((peb-2.5)*2,0,1)[...,None]; C=C*(1-q)+np.array([.20,.17,.14])*q
h=g*.0012+st*.0016+q[...,0]*.006+m*.002; dx=(np.roll(h,-1,1)-np.roll(h,1,1))*W/4.8/2; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*W/4.8/2; z=1/np.sqrt(dx*dx+dy*dy+1); n=np.stack([-dx*z,dy*z,z],-1)*.5+.5
C=np.where(C<.0031,C*12.92,1.055*np.clip(C,0,1)**(1/2.4)-.055)
for x,f in((C,'sec_c'),(n,'sec_n')): Image.fromarray((np.clip(x,0,1)*255).astype('uint8')).save(B+f+'.png')
