# finger + palm of Rattlecoat against heads, bodies, arms. python3 hf.py full.json [lim]
import json,sys,numpy as np,collections,re
o=json.load(open(sys.argv[1])); lim=float(sys.argv[2]) if len(sys.argv)>2 else .1
Z=dict(Head=(1.2,1.2,1.2),Torso=(2,2,1))
def one(x):
    r=x.get('rc'); out=[]
    if not r: return out
    for s in 'RL':
        if s not in r: continue
        h=r[s]; a=np.array(h['at'],float); f=np.array(h['f'],float); f/=np.linalg.norm(f)+1e-9
        k=h.get('k'); L=dict(point=1.75,open=1.35).get(k,.7)
        P=np.array([a+f*L*t for t in np.linspace(0,1,8)]); rad=np.where(np.linspace(0,1,8)<.35,.55,.24 if k=='point' else .4)
        for n,c in x['act'].items():
            for p,q in c['F'].items():
                if p not in Z or len(q)<12: continue
                M=np.array(q[3:12]).reshape(3,3); v=(P-np.array(q[:3]))@M; hs=np.array(Z[p])*c['z']/2; d=np.abs(v)-hs
                sd=np.linalg.norm(np.maximum(d,0),axis=1)+np.minimum(d.max(1),0); dep=(rad-sd).max()
                if dep>lim: out.append((n,p,s,k,round(float(dep),2)))
    return out
if __name__=='__main__':
    cl=[tuple(map(int,m)) for m in re.findall(r'\{(\d+), (\d+)\}',open('Data15.luau').read().split('clip = ')[1])]
    G={}
    for x in o:
        k=next((i for i,(p,q) in enumerate(cl,1) if p<=x['f']<q),0) if x['tag'].isdigit() else x['tag'].split('_')[0]
        for n,p,s,kk,d in one(x):
            q=(k,n,p,s,kk); g=G.setdefault(q,[0,0,0]); g[2]+=1
            if d>g[0]: g[0],g[1]=d,x['f']
    for k,v in sorted(G.items(),key=lambda t:-t[1][0]): print(*k,v)
