# things against things: vertices of mesh A inside mesh B (winding number), for chosen name parts.  tt.py "regexA" "regexB"
import numpy as np,json,re,sys,os
A,B=sys.argv[1:3]; ms={}
def mesh(k):
    if k not in ms: j=json.load(open(f'tex/K_{k}.json' if os.path.exists(f'tex/K_{k}.json') else f'tex/{k}.json')); ms[k]=(np.array(j['p']).reshape(-1,3),np.array(j['i']).reshape(-1,3),np.array(j['size']))
    return ms[k]
g=lambda s:np.array(list(map(float,s.split(','))))
fr={};cur=None;FING=len(sys.argv)>3;cnt={}
for l in open('scene.txt'):
    p=l.split()
    if l.startswith('F '): cur=(int(p[1]),int(p[2])); fr[cur]=[]
    elif l.startswith('K ') and (re.search(A,p[1]) or re.search(B,p[1])):
        P,I,S=mesh(p[1]); c=g(p[2]); s=g(p[3])/S
        if FING and not (abs(s[0]-.84)<.01): continue
        nn=p[1]
        if FING: cnt[cur]=cnt.get(cur,0)+1; nn=f'G{(cnt[cur]+1)//2}__'+p[1]
        fr[cur].append((nn,(P*s)@c[3:].reshape(3,3).T+c[:3],I))
def inside(q,V,I):
    T=V[I]; a=T[None,:,0]-q[:,None]; b=T[None,:,1]-q[:,None]; c=T[None,:,2]-q[:,None]; la,lb,lc=[np.linalg.norm(x,axis=2) for x in(a,b,c)]
    n=np.einsum('ijk,ijk->ij',a,np.cross(b,c)); d=la*lb*lc+(a*b).sum(2)*lc+(b*c).sum(2)*la+(c*a).sum(2)*lb
    return abs(np.arctan2(n,d).sum(1)*2/(4*np.pi))>.5
out={}
for k,L in fr.items():
    for a in L:
        for b in L:
            if a is b or not re.search(A,a[0]) or not re.search(B,b[0]) or a[0].split('__')[0]==b[0].split('__')[0]: continue
            lo,hi=b[1].min(0),b[1].max(0); q=a[1][((a[1]>lo)&(a[1]<hi)).all(1)]
            if len(q):
                w=inside(q,b[1],b[2])
                if w.any():
                    dep=max(np.sqrt(((b[1]-x)**2).sum(1)).min() for x in q[w]); o=out.setdefault((k[0],a[0],b[0]),[0,0]); o[0]+=1; o[1]=max(o[1],round(float(dep),2))
print(len(fr),'pictures'); 
for k,v in sorted(out.items()): print(k,v)
