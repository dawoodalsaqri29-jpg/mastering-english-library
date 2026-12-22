import struct,sys,numpy as np
from PIL import Image,ImageDraw
d=open('out/jet.bin','rb').read(); o=0
nOut,dtOut,L,R0=struct.unpack_from('4f',d,o); o+=16; nOut=int(nOut)
frames=[]
for k in range(nOut):
    np_,=struct.unpack_from('i',d,o); o+=4; ps=[]
    for i in range(np_):
        n,fl=struct.unpack_from('2i',d,o); o+=8
        z=np.frombuffer(d,'f4',n,o); o+=4*n; r=np.frombuffer(d,'f4',n,o); o+=4*n; ps.append((z,r,fl))
    q,aL=struct.unpack_from('2f',d,o); o+=8; frames.append((ps,q,aL))
times=[float(x) for x in sys.argv[2:]]
S=60; W=int(1.6*S); H=int(11.2*S)
img=Image.new('RGB',(W*len(times),H),'white'); dr=ImageDraw.Draw(img)
for ti,t in enumerate(times):
    ps,q,aL=frames[min(int(t/dtOut),nOut-1)]
    cx=ti*W+W//2
    for z,r,fl in ps:
        pts=[(cx+r[j]*S,z[j]*S) for j in range(len(z))]+[(cx-r[j]*S,z[j]*S) for j in range(len(z)-1,-1,-1)]
        dr.polygon(pts,fill=(180,100,20))
    dr.text((ti*W+2,H-12),"%.2f q%.1f"%(t,q),fill=(0,0,0))
img.save(sys.argv[1])
