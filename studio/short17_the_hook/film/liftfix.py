# after rodfix2.py: the giant's hand comes up under Dad's feet (he stood 3 above the palm in shots 38, 42, 45, 46, 65)
import json,numpy as np
P='/tmp/f17/all.txt'; Q=[json.loads(l) for l in open(P)]; A={q['f']:q for q in Q}; ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(float(np.clip((x-a)/(b-a),0,1)))
H=2.6; TH=np.arctan2(2.9,14.); y=lambda f:A[f]['mesh']['g_pR'][1][1]; n=0
F={s:[f for f in sorted(A) if A[f]['shot']==s] for s in(38,42,45,46,47,65)}
e=F[47][0]-1; y0,y1=y(e),y(F[47][-1]); print('47 hand',round(y0,2),round(y1,2),{s:(F[s][0],F[s][-1]) for s in F})
def lift(f,s):
    if s==38: return H*ss(2092,2100,f)
    if s in(42,45,46): return H
    if s==65: return H*ss(3506,3530,f)
    return H*(1-float(np.clip((y(f)-y0)/(y1-y0),0,1)))
L={f:lift(f,s) for s in F for f in F[s]}
for f,v in L.items():
    if v<=0: continue
    n+=1
    sh=A[f]['shot']; th=v/H*TH; R_=np.array([[1,0,0],[0,np.cos(th),-np.sin(th)],[0,np.sin(th),np.cos(th)]]); c=np.array([0,9.5,-50.])
    for k,m in A[f]['mesh'].items():
        if sh in(42,45,46,47): # the ladder lies over the finger's front: only tilt that finger, its back end comes up under Dad
            if m[0] in('g_f30R','g_f31R','g_f32R'):
                x=np.array(m[1],float); m[1]=[round(float(t),3) for t in R_@(x[:3]-c)+c]+[round(float(t),4) for t in (R_@x[3:].reshape(3,3)).reshape(-1)]
        elif k.startswith('g_'): m[1][1]=round(m[1][1]+v,3)
print(n,'pictures'); open(P,'w').write('\n'.join(json.dumps(q,separators=(',',':')) for q in Q)+'\n')
