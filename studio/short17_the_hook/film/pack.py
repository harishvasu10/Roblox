import numpy as np,json,sys
z=np.load('/tmp/f17/assets.npz'); lin=lambda c:0 if 0 else (c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4); o=[];b=[];n0=0
for k in sorted({k[:-2] for k in z.files}):
    nm,mat,col,em,i=k.split('|'); a=[z[k+'|'+q] for q in 'pnut']; o.append(dict(n=nm,m=mat,c=[lin(int(x)/255) for x in col.split(',')],em=int(em),nv=len(a[0]),nt=len(a[3]),o=n0))
    for j,v in enumerate(a): q=v.astype('f4' if j<3 else 'u4').tobytes(); b.append(q); n0+=len(q)
open('/tmp/f17/a.bin','wb').write(b''.join(b)); json.dump(o,open('/tmp/f17/a.json','w')); print(len(o),n0//1000000,'MB')
