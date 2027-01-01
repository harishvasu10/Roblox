# lowest corner of everybody above the road plane; low.py (after dump/hit16) 
import numpy as np,collections
g=lambda s:np.array(list(map(float,s.split(','))))
HS=[('torso',(1,1,.5)),('head',(.62,.62,.62)),('RL',(.5,1,.5)),('LL',(.5,1,.5))]
R=collections.defaultdict(list);P=[];pl=None
def end():
    if pl is None: return
    c,h=pl; up=c[3:].reshape(3,3)[:,1]
    for w,z,B in P:
        m=min((min((b[:3]+b[3:].reshape(3,3)@(np.array(hh)*z*s)-c[:3])@up-h for s in np.array(np.meshgrid([-1,1],[-1,1],[-1,1])).T.reshape(-1,3)),n) for (n,hh),b in zip(HS,B))
        R[cur[0],w].append((round(float(m[0]),2),m[1]))
for l in open('scene.txt'):
    p=l.split()
    if l[:2]=='F ': end(); cur=(int(p[1]),int(p[2]));P=[];pl=None
    elif l[:2]=='W ': P.append((p[1],float(p[2]),[g(x) for x in p[3:7]]))
    elif l[:2]=='K ' and p[1]=='roadtop__asphalt': pl=(g(p[2]),g(p[3])[1]/2)
end()
for k,v in sorted(R.items()):
    a=min(v)
    if a[0]<float(__import__("os").environ.get("L","-.02")): print(k,'lowest',a,'highest',max(v))
