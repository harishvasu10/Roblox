# python3 view.py SHIP.npz '{"out.jpg":[camx,y,z,lookx,y,z,fov,w,h]}'
import numpy as np,json,sys,subprocess,os
z=np.load(sys.argv[1]); o=[]; buf=[]; n0=0
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
for k in sorted({k[:-2] for k in z.files}):
    part,mat,em=k.split('|'); a=[z[k+'|'+q] for q in 'pncut']; a[2]=lin(a[2]); o.append(dict(mat=mat,em=int(em),nv=len(a[0]),nt=len(a[4]),o=n0))
    for i,v in enumerate(a): b=v.astype('f4' if i<4 else 'u4').tobytes(); buf.append(b); n0+=len(b)
K=os.environ.get('VK','s'); open(f'/tmp/wm/{K}.bin','wb').write(b''.join(buf)); json.dump(dict(o=o),open(f'/tmp/wm/{K}.json','w'))
subprocess.run(['node',os.path.dirname(os.path.abspath(__file__))+'/view.mjs',sys.argv[2]],check=True)
