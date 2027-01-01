# kitpack.py : npz + textures -> text files (base64 of complete zips) for the kit page, each under 10 MB
import numpy as np,io,zipfile,base64,hashlib,glob,os,json
z=np.load('/tmp/f17/assets.npz'); ks=sorted({k[:-2] for k in z.files}); parts=[];cur=[];sz=0
def pack(l):
    b=io.BytesIO(); o={}
    for k in l:
        o[k+'|p']=np.round(z[k+'|p'],3).astype('f4'); o[k+'|n']=np.round(z[k+'|n'],2).astype('f4'); o[k+'|u']=np.round(z[k+'|u'],3).astype('f4'); o[k+'|t']=z[k+'|t'].astype('u2')
    np.savez_compressed(b,**o); return b.getvalue()
lim=9.0e6
for k in ks:
    n=sum(z[k+'|'+q].nbytes for q in 'pnut'); cur.append(k); sz+=n
    if sz>lim: parts.append(cur);cur=[];sz=0
if cur: parts.append(cur)
out={}
for i,l in enumerate(parts): out[f'mesh_{i+1}.npz']=pack(l)
b=io.BytesIO(); 
with zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED) as f:
    from PIL import Image
    for p in glob.glob('/tmp/f17/tx/*.png'): f.write(p,'tx/'+os.path.basename(p))
    f.write('/mnt/project-files/short20/film/clouds.json','clouds.json')
out['textures.zip']=b.getvalue(); L=[]
for n,d in out.items():
    s=base64.b64encode(d).decode()
    for j in range(0,len(s),9_000_000): fn=f'{n}.b64.{j//9_000_000+1}.txt'; open('/tmp/kit/kit/'+fn,'w').write(s[j:j+9_000_000]); L.append(fn)
    print(n,len(d)//1024,'KB',hashlib.sha256(d).hexdigest()[:12])
json.dump({n:hashlib.sha256(d).hexdigest() for n,d in out.items()},open('/tmp/kit/kit/sha.json','w')); print(L)
