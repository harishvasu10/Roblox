import numpy as np,json,collections,subprocess,sys,os
# python3 hit16.py STEP [clips...]: legs, torso and head of everybody against every mesh of the real street, flower and things
step=int(sys.argv[1]); only=sys.argv[2:]; pre=f'STEP={step} ONLY='+('{'+','.join(f'[{c}]=true' for c in only)+'}' if only else 'nil')+'\n'
open('hit_run.luau','w').write(open('head16.luau').read()+pre+open('hit.luau').read()); env=dict(os.environ,REAL='1'); r=subprocess.run(['python3','run.py','hit_run.luau','16'],capture_output=True,text=True,env=env); print(r.stdout[-300:] if r.returncode else '',r.stderr[-300:])
ms={}
def mesh(k):
    if k not in ms: j=json.load(open(f'tex/K_{k}.json' if os.path.exists(f'tex/K_{k}.json') else f'tex/{k}.json')); p=np.array(j['p']).reshape(-1,3); ms[k]=(p[np.array(j['i']).reshape(-1,3)],np.array(j['size']))
    return ms[k]
HS=[('body',np.array([1,1,.5])),('head',np.array([.62,.62,.62])),('leg',np.array([.5,1,.5])),('leg',np.array([.5,1,.5]))]
def tb(T,h):
    # triangles (n,3,3) against the box +-h: which cut it
    k=(T.min(1)<h).all(1)&(T.max(1)>-h).all(1); T=T[k]
    if not len(T): return 0
    e=T-np.roll(T,-1,1); ok=np.ones(len(T),bool); n=np.cross(e[:,0],e[:,1]); ok&=abs((n*T[:,0]).sum(1))<=(abs(n)*h).sum(1)
    for a in np.eye(3):
        for j in range(3): x=np.cross(a,e[:,j]); d=np.einsum('nk,nvk->nv',x,T); q=(abs(x)*h).sum(1); ok&=(d.min(1)<=q)&(d.max(1)>=-q)
    return int(ok.sum())
R=collections.defaultdict(list); P=[];cur=None
def g(s): return np.array(list(map(float,s.split(','))))
near=collections.defaultdict(list)
for l in open('scene.txt'):
    p=l.split()
    if l.startswith('ERR'): print(l.strip()[:300])
    elif l.startswith('F '): cur=(int(p[1]),int(p[2])); P=[]
    elif l.startswith('W '): P.append((p[1],float(p[2]),[g(x) for x in p[3:7]]))
    elif l.startswith('K '):
        T,S0=mesh(p[1]); c=g(p[2]); s=g(p[3])/S0; M=c[3:].reshape(3,3); r=np.linalg.norm(g(p[3]))/2
        W=None
        for who,z,B in P:
            for (nm,h),b in zip(HS,B):
                if np.linalg.norm(b[:3]-c[:3])>r+1.5: continue
                if W is None: W=(T*s)@M.T+c[:3]
                L=(W-b[:3])@b[3:].reshape(3,3); hh=h*z
                if tb(L,np.maximum(hh-.06,.02)):
                    d=.06
                    for q in (.15,.3,.45):
                        if tb(L,np.maximum(hh-q,.02)): d=q
                    R[(cur[0],who,nm,p[1])].append((cur[1],d))
for k,v in sorted(R.items(),key=lambda x:(x[0][0],-max(q[1] for q in x[1]))): print(k[0],k[1],k[2],k[3],'deep>=%.2f'%max(q[1] for q in v),len(v),'pics',v[0][0],'-',v[-1][0])
