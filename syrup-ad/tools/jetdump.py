import struct,sys,numpy as np
d=open('out/jet.bin','rb').read(); o=0
nOut,dtOut,L,R0=struct.unpack_from('4f',d,o); o+=16; nOut=int(nOut)
t=float(sys.argv[1]); k0=int(t/dtOut)
for k in range(nOut):
    np_,=struct.unpack_from('i',d,o); o+=4
    for i in range(np_):
        n,fl=struct.unpack_from('2i',d,o); o+=8
        z=np.frombuffer(d,'f4',n,o); o+=4*n; r=np.frombuffer(d,'f4',n,o); o+=4*n
        if k==k0: print(' '.join("%.2f:%.3f"%(a,b) for a,b in zip(z[::3],r[::3])))
    o+=8
