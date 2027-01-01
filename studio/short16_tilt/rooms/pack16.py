import numpy as np,glob,io,zipfile,base64,os,re
from PIL import Image
OUT='/tmp/kit/'; MF='/tmp/pv/new/TiltProps.luau.txt'; s=open(MF).read(); LIM=19900
def tang(p,n,t,i):
    e1=p[i[:,1]]-p[i[:,0]]; e2=p[i[:,2]]-p[i[:,0]]; u1=t[i[:,1]]-t[i[:,0]]; u2=t[i[:,2]]-t[i[:,0]]
    return None
A={}
for f in sorted(glob.glob('/home/user/rooms/out_*.npz')):
    N=os.path.basename(f)[4:-4]; d=np.load(f); p,n,t,i=[d[k] for k in 'pnti']
    if len(i)<=LIM and len(p)<65000: A[N]=(p,n,t,i); continue
    k=-(-len(i)//LIM); o=np.argsort(p[i].mean(1)[:,0],kind='stable'); m=re.search(r'\t'+N+r' = \{V\(([^)]*)\), V\(([^)]*)\), "(\w+)", "\w+"\},\n',s); c0=np.array([float(x) for x in m.group(2).split(',')]); L=''
    for j,q in enumerate(np.array_split(o,k)):
        ii=i[q]; v,inv=np.unique(ii,return_inverse=True); pp=p[v]; lo,hi=pp.min(0),pp.max(0); c=(lo+hi)/2; nm=N+(str(j+1) if j else '')
        A[nm]=(pp-c,n[v],t[v],inv.reshape(-1,3)); L+='\t%s = {V(%s), V(%s), "%s", "%s"},\n'%(nm,','.join('%.4f'%x for x in hi-lo),','.join('%.4f'%x for x in c+c0),m.group(3),nm)
    s=s.replace(m.group(0),L); print(N,'split',k)
open(MF,'w').write(s)
Z={}
for N,(p,n,t,i) in A.items(): assert len(p)<65536,N; Z[N+'_p']=p.astype('f4'); Z[N+'_n']=np.clip(np.round(n*127),-127,127).astype('i1'); Z[N+'_t']=t.astype('f4'); Z[N+'_i']=i.astype('u2')
b=io.BytesIO(); np.savez_compressed(b,**Z); raw=b.getvalue(); print(len(A),'meshes',len(raw)); open(OUT+'tilt_meshes.b64.txt','w').write(base64.b64encode(raw).decode())
mx=max(len(v[3]) for v in A.values()); print('max tris',mx)
