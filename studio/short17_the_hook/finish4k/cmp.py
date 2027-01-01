# cmp.py B64FILE FIRSTPIC NAME : small 4K copy against the review pieces, picture by picture; sheet of the worst
import sys,base64,subprocess,glob,re,numpy as np
from PIL import Image
b,f0,nm=sys.argv[1],int(sys.argv[2]),sys.argv[3]; m=f'/tmp/s4/{nm}.mp4'; open(m,'wb').write(base64.b64decode(open(b).read()))
import hashlib; print('sha',hashlib.sha256(open(m,'rb').read()).hexdigest()[:12])
def rd(p,W=270,H=480): 
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
    return np.frombuffer(r,'u1').reshape(-1,H,W,3)
A=rd(m); R={}
L=sorted((int(re.search(r'p_(\d+)',p)[1]),p) for p in glob.glob('/tmp/fp17r2/p_*.mp4'))
for i,(a,p) in enumerate(L):
    e=L[i+1][0] if i+1<len(L) else 4801
    if a<f0+len(A) and e>f0:
        for k,x in enumerate(rd(p)): R[a+k]=x
d=[]
for i,x in enumerate(A):
    q=np.abs(x.astype(int)-R[f0+i].astype(int)).max(2); d.append((float((q>40).mean()*100),float(q.mean()),f0+i,abs(float(x.mean())-float(R[f0+i].mean()))))
# one-picture jumps that the review does not have
j=[]
for i in range(1,len(A)-1):
    def t(S,o): a,b,c=[S[o+k].astype(int) for k in(-1,0,1)]; return np.minimum(np.abs(b-a).max(2),np.abs(b-c).max(2))
    u=t(A,i); v=t(R,f0+i); j.append((float(((u>45)&(v<20)).mean()*100),f0+i))
print(len(A),'pictures; worst area %',[(round(a,2),n) for a,_,n,_ in sorted(d)[::-1][:8]]); print('worst brightness',[(round(l,2),n) for _,_,n,l in sorted(d,key=lambda z:-z[3])[:4]]); print('flicker only in 4K %',[(round(a,2),n) for a,n in sorted(j)[::-1][:6]])
W=[n for *_,n,_ in sorted(d)[::-1]]; P=[]
for n in W:
    if all(abs(n-k)>8 for k in P): P.append(n)
    if len(P)==5: break
Image.fromarray(np.vstack([np.hstack([A[n-f0] for n in P]),np.hstack([R[n] for n in P])])).save(f'/tmp/s4/{nm}_worst.png')
S=np.linspace(0,len(A)-1,16).astype(int); Image.fromarray(np.vstack([np.hstack([A[i] for i in S[:8]]),np.hstack([A[i] for i in S[8:]])])).save(f'/tmp/s4/{nm}_all.png')
