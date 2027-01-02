import json,numpy as np,sys,collections,re,multiprocessing as mp
CL=[tuple(map(int,m)) for m in re.findall(r'\{(\d+), (\d+)\}',open('Data15.luau').read().split('clip = ')[1].split('\n')[0])]
WU=float(sys.argv[1]) if sys.argv[0].endswith("arm.py") and len(sys.argv)>1 else .95
def seg(p,q,w,ext=0):
    p,q=np.array(p,float),np.array(q,float); d=q-p; L=np.linalg.norm(d)+1e-9; u=d/L
    r=np.cross(u,[0,0,1.] if abs(u[2])<.9 else [1.,0,0]); r/=np.linalg.norm(r); s=np.cross(r,u)
    return ((p+q)/2,np.stack([r,u,s],1),np.array([w,L+ext,w])/2)
def boxes(a):
    z=a['z']; o={}
    for p,sz in (('Torso',(2,2,1)),('Head',(1.2,1.2,1.2)),('RL',(1,2,1)),('LL',(1,2,1))):
        if p not in a['F']: continue
        c=np.array(a['F'][p],float); o[p]=(c[:3],c[3:12].reshape(3,3),np.array(sz)*z/2)
    for s in 'RL':
        if s in a and a[s]:
            S,E,W,f=a[s][:4]; w=WU*z
            o[s+'up']=seg(S,E,w); o[s+'fore']=seg(E,W,w); W=np.array(W,float); o[s+'hand']=seg(W,W+np.array(f,float)*.55*z,.55*z)
    return o
def dep(A,B):
    ca,Ra,ha=A;cb,Rb,hb=B; t=cb-ca
    if np.linalg.norm(t)>np.linalg.norm(ha)+np.linalg.norm(hb): return 0
    ax=[Ra[:,i] for i in range(3)]+[Rb[:,i] for i in range(3)]
    for i in range(3):
        for j in range(3):
            c=np.cross(Ra[:,i],Rb[:,j]); n=np.linalg.norm(c)
            if n>1e-3: ax.append(c/n)
    X=np.array(ax); g=(np.abs(X@Ra)@ha+np.abs(X@Rb)@hb)-np.abs(X@t); return g.min()
def one(x):
    B={n:boxes(a) for n,a in x['act'].items()}; N=list(B); r=[]
    for i,n in enumerate(N):
        for m in N[i+1:]:
            if np.linalg.norm(B[n]['Torso'][0]-B[m]['Torso'][0])>6: continue
            for p,P in B[n].items():
                for q,Q in B[m].items():
                    d=dep(P,Q)
                    if d>.15: r.append(((n+' '+p,m+' '+q),d))
        for s in 'RL':
            for p in ('fore','hand'):
                if s+p not in B[n]: continue
                for q in ('Torso','Head','RL','LL'):
                    if q in B[n]:
                        d=dep(B[n][s+p],B[n][q])
                        if d>.3 : r.append(((n+' '+s+p,'own '+q),d))
    return x['tag'],x['f'],r
if __name__=='__main__':
    src=sys.argv[2] if len(sys.argv)>2 else 'full.json'
    o=json.load(open(src)); o=[x for x in o if x['f']%3==0]
    with mp.Pool() as p: R=p.map(one,o,64)
    G=collections.defaultdict(dict)
    for t,f,r in R:
        k=next(i+1 for i,(a,b) in enumerate(CL) if a<=f<b) if t.isdigit() else t.split('_')[0]
        for q,d in r:
            if d>G[k].get(q,(0,))[0]: G[k][q]=(d,f)
    for k,g in G.items():
        l=sorted(((d,f,q) for q,(d,f) in g.items() if d>.3),reverse=True)
        if l: print('clip',k,'; '.join(f'{q[0]}|{q[1]} {d:.2f}@{f}' for d,f,q in l[:9]))
