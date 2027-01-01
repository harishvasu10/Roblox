# after glide.py: clips 43-45: the boy really holds the rod in his left hand until he lets go (was floating behind his shoulder)
import json,numpy as np
V=lambda x:np.array(x,float); P='/tmp/f17/all.txt'; R=lambda v:[round(float(x),3) for x in v]
L=[json.loads(l) for l in open(P)]; A={q['f']:q for q in L}; ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)); un=lambda v:v/np.linalg.norm(v)
def basis(d,up=V([0,1,0])): z=-d; x=un(np.cross(up,z)); return np.stack([x,np.cross(z,x),z],1)
D0=-V([.4268,-.8536,.2988]); D1=un(V([-.16,.95,.25])); LOC=V([-.12,-.3,-1.15]); bad=[]; lastm=None
for f in range(1517,1616):
    q=A[f]; h=q['act']['Hero']; S=V(h['L'][0]); M0=V(q['mesh']['rd'][1][3:]).reshape(3,3); p0=V(q['mesh']['rd'][1][:3]); T=V(h['F']['Torso'][3:]).reshape(3,3)
    a=ss(1516,1527,f)*(1-ss(1604,1611,f)); hold=1-ss(1611.5,1616,f)   # a: resting pose; hold: rod sits in the fist
    l0=[np.linalg.norm(V(h['L'][i+1])-V(h['L'][i])) for i in(0,1)]
    grip0=p0-V([.05,-.3,-.35]) ; w=S+T@V([.1,-.1,-1.15])   # in between: rod held before the chest
    w=w*(1-a)+(S+LOC)*a
    if f<1521: k=ss(1516,1521,f); w=V(h['L'][2])*(1-k)+w*k
    if f>1604 and f<=1616: k=ss(1608,1615,f); w=w*(1-k)+V(h['L'][2])*k
    d=w-S; n=np.linalg.norm(d); m=(l0[0]+l0[1])*.985
    if n>m: d=d*m/n; n=m; w=S+d
    u=d/n; x=(l0[0]**2-l0[1]**2+n*n)/(2*n); y=np.sqrt(max(l0[0]**2-x*x,0)); pole=V([-.5,-1,.1])@np.eye(3) if a>.5 else T@V([-.5,-1,.1]); pole=un(pole-u*(pole@u)); e=S+u*x+pole*y
    fd=un((T@V([-.15,.05,-1]))*(1-a)+V([-.3,.05,-1])*a); h['L'][1]=R(e); h['L'][2]=R(w)
    if f<1613: h['L'][3]=R(fd); h['L'][4]=[0,1,0]; h['L'][5]='fist'
    dr=un(D0*(1-a)+D1*a); g=w+fd*.42
    k=ss(1516,1520,f); g=p0*(1-k)+g*k; g=g*hold+p0*(1-hold); Mn=basis(dr); Mo=basis(D0)
    if f>=1612: Mn=M0; Q=np.eye(3)
    else: Q=Mn@Mo.T; Mn=Q@M0
    q['mesh']['rd'][1]=R(g)+[round(float(v),4) for v in Mn.reshape(-1)]
    pts=[Q@(V(p)-p0)+g for p in q['rope']['rdt'][0]]; q['rope']['rdt'][0]=[R(p) for p in pts]
    if f<1612:
        q['rope'].pop('ln',None); tip=pts[-1]; e=V(q['mesh']['hk'][1][:3])+V([.1,.25,0]); m=(tip+e)/2+V([0,.3,2.8])*a+V([0,2.8,1.5])*(1-a)*np.clip(4*a if f<1560 else 1,0,1)
        def crv(m): return [tip*(1-t)**2+2*t*(1-t)*m+e*t*t for t in np.linspace(0,1,8)]
        def hits(c):
            n=0
            for who in('Dad','Hero'):
                b=q['act'][who]; z=b.get('z') or 1
                for part,hs in(('Head',(.75,.85,.75)),('Torso',(1.05,1.05,.55))):
                    H=V(b['F'][part]); MM=H[3:].reshape(3,3); n+=sum(all(abs((MM.T@(c[i]*(1-t)+c[i+1]*t-H[:3])/z)[j])<hs[j] for j in range(3)) for i in range(len(c)-1) for t in np.linspace(0,1,6))
            return n
        if hits(crv(m)): # the line goes over or round the people
            K=[(tip+e)/2+V([dx,dy,dz]) for dx in(-4,-2,0,2,4) for dy in(0,1.5,3,4.5,6) for dz in(-1,1,3,5)]
            K.sort(key=lambda o:hits(crv(o))*100+np.linalg.norm(o-(tip+e)/2)+2*np.linalg.norm(o-(tip+e)/2-(lastm if lastm is not None else 0))); m=K[0]; lastm=m-(tip+e)/2
        else: lastm=m-(tip+e)/2
        c=crv(m); q['rope']['rdl']=[[R(p) for p in c],.055,'line']
        for who in('Dad','Hero'):
            b=q['act'][who]; z=b.get('z') or 1
            for part,hs in(('Head',(.62,.65,.62)),('Torso',(1,1,.5))):
                H=V(b['F'][part]); MM=H[3:].reshape(3,3)
                for nm,cc in(('line',c),('rod',[g]+pts)):
                    for i in range(len(cc)-1):
                        for t in np.linspace(0,1,5):
                            o=MM.T@(cc[i]*(1-t)+cc[i+1]*t-H[:3])/z
                            if all(abs(o[j])<hs[j] for j in range(3)): bad.append((f,nm,who,part))
print('through',len(set(bad)),sorted(set(bad))[:20])
open(P,'w').write('\n'.join(json.dumps(q,separators=(',',':')) for q in L)+'\n')
