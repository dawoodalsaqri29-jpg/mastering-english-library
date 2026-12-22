import sys,numpy as np
from PIL import Image
f=open('out/film.bin','rb'); N,DX,nF,dt=np.frombuffer(f.read(16),'f4'); N=int(N); nF=int(nF)
ts=[float(x) for x in sys.argv[2:]]; ims=[]
for t in ts:
    k=min(int(t/dt),nF-1); f.seek(16+k*N*N*2); a=np.frombuffer(f.read(N*N*2),'u2').reshape(N,N)/20000.0
    if a.size==0: continue
    g=np.clip(a/0.5,0,1); rgb=np.stack([255*(1-0.3*g),255*(1-0.7*g),255*(1-g)],-1); rgb[a<0.03]=(40,40,60)
    ims.append(np.flipud(rgb).astype('u1')); print(t,'max',a.max(),'mean wet',a[a>0.03].mean() if (a>0.03).any() else 0)
Image.fromarray(np.concatenate(ims,1)).save(sys.argv[1])
