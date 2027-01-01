# after rodfix.py: clips 82, 99: rod follows the fist during the glide; clips 126-128: the boy keeps holding the rod, the line runs from its tip to the giant's hook
import json,numpy as np
V=lambda x:np.array(x,float); P='/tmp/f17/all.txt'; R=lambda v:[round(float(x),3) for x in v]
Q=[json.loads(l) for l in open(P)]; A={q['f']:q for q in Q}; ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)); un=lambda v:v/np.linalg.norm(v)
def basis(d,up=V([0,1,0])): z=-d; x=un(np.cross(up,z)); return np.stack([x,np.cross(z,x),z],1)
def put(q,g,rot=np.eye(3)):
    m=q['mesh']['rd'][1]; p0=V(m[:3]); q['mesh']['rd'][1]=R(g)+[round(float(v),4) for v in (rot@V(m[3:]).reshape(3,3)).reshape(-1)]
    t=q['rope']['rdt'][0]; t[:]=[R(rot@(V(p)-p0)+g) for p in t]; return V(t[-1])
for a,b in((2950,2964),(3647,3659)):
    o=[V(A[f]['mesh']['rd'][1][:3])-V(A[f]['act']['Hero']['L'][2]) for f in(a,b)]
    for f in range(a+1,b):
        q=A[f]; k=(f-a)/(b-a); old=V(q['rope']['rdt'][0][-1]); tip=put(q,V(q['act']['Hero']['L'][2])+o[0]*(1-k)+o[1]*k); d=tip-old
        l=q['rope'].get('rdl')
        if l: l[0]=[R(V(p)+d*(1-i/(len(l[0])-1))) for i,p in enumerate(l[0])]
        if l and f>=3647 and 'hk' in q['mesh']: pass
def swing(f,tip,hook): # the line swings from the sky behind them, over their heads, to the giant's hook (it is still under the town at first)
    k=ss(4709,4730,f); a=un(V([26.2,24.2,55.7])); w=hook-tip; b=un(w); d=un(a*(1-k)+b*k+V([0,1.6,0])*np.sin(np.pi*k)); return tip+d*(61*(1-k)+np.linalg.norm(w)*k)
# (clips 126-128 hold their own rod since 1 Jan 03:20 IST)
open(P,'w').write('\n'.join(json.dumps(q,separators=(',',':')) for q in Q)+'\n')
