# last: no fishing line, rod or rope through a head or body (clips 9, 42-45, 82, 122)
import json,numpy as np
P='/tmp/f17/all.txt'; Q=[json.loads(l) for l in open(P)]; V=lambda x:np.array(x,float); A={q['f']:q for q in Q}; R3=lambda v:[round(float(x),3) for x in v]
C={c['n']:c for c in json.load(open('/mnt/project-files/short20/studio_brief/hook_full_clips.json'))}
# the giant stays WHOLE until he has left the picture (a turn of the camera kept only a finger or a leg of him)
for a,b in((1517,1536),(657,668)):
    S={k:v for k,v in A[a-1]['mesh'].items() if k[:2]=='g_'}; S2={k:v for k,v in A[a-2]['mesh'].items() if k[:2]=='g_'}
    print('giant',a,len(S))
    for f in range(a,b): A[f]['mesh'].update(json.loads(json.dumps(S)))
# clip 45: the line starts at the rod's tip
for f in range(1605,1627):
    r=A[f]['rope']
    if 'rdt' in r and 'rdl' in r:
        l=r['rdl'][0]; d=V(r['rdt'][0][-1])-V(l[0]); K=len(l)-1; l[:]=[R3(V(p)+d*(1-j/K)) for j,p in enumerate(l)]
def hits(pts,q,who=('Dad','Hero'),m=.1):
    T=np.linspace(0,1,7)[:,None]; pts=V(pts); S=np.concatenate([pts[i]*(1-T)+pts[i+1]*T for i in range(len(pts)-1)]); n=0
    for a in who:
        b=q['act'].get(a)
        if not b: continue
        z=b.get('z') or 1
        for p,h in(('Head',(.62,.68,.62)),('Torso',(1.02,1.02,.52))):
            H=V(b['F'][p]); n+=int((np.abs((S-H[:3])@H[3:].reshape(3,3)/z)<np.array(h)+m).all(1).sum())
    return n
def smooth(n,k): g=np.array([max(n[j]*(1-abs(i-j)/k) for j in range(max(0,i-k),min(len(n),i+k+1))) for i in range(len(n))]); return np.convolve(np.pad(g,2,'edge'),np.ones(5)/5,'valid')
def q3(a,m,b): return [a*(1-t)**2+2*t*(1-t)*m+b*t*t for t in np.linspace(0,1,9)]
G2=0
for a,b,who in((C[42]['startFrame'],C[42]['endFrame'],'Dad'),(C[45]['startFrame'],C[45]['endFrame'],'Dad'),(C[82]['startFrame'],C[82]['endFrame'],'Dad'),(C[122]['startFrame'],C[122]['endFrame'],'Hero')):
    F=[f for f in range(a,b) if 'rdl' in A[f]['rope'] and who in A[f]['act']]; n=np.zeros(len(F))
    def parts(f):
        l=[V(p) for p in A[f]['rope']['rdl'][0]]; a0,b0=l[0],l[-1]; m=l[len(l)//2]*2-(a0+b0)/2; M=V(A[f]['act'][who]['F']['Torso'][3:]).reshape(3,3); d=M[:,2]*[1,0,1]; s=1 if (b0-V(A[f]['act'][who]['F']['Torso'][:3]))@d>=0 else -1; return a0,m,b0,d/np.linalg.norm(d)*s
    for i,f in enumerate(F):
        if not hits(A[f]['rope']['rdl'][0],A[f],m=0): continue
        a0,m,b0,d=parts(f)
        for u in np.arange(.2,8,.2):
            if not hits(q3(a0,m+d*u,b0),A[f],m=.04): break
        n[i]=u
    if not n.any(): continue
    g=smooth(n,8); print(a,who,'push',round(g.max(),1),'pictures',int((n>0).sum()))
    for i,f in enumerate(F):
        if g[i]>.02: a0,m,b0,d=parts(f); A[f]['rope']['rdl'][0]=[R3(p) for p in q3(a0,m+d*g[i],b0)]
# clip 82, first pictures: rod tip through the boy's head: turn the rod round the fist
s=C[82]['startFrame']; n=np.zeros(14); sg=1
def ry(a): c,k=np.cos(a),np.sin(a); return V([[c,0,k],[0,1,0],[-k,0,c]])
for i in range(14):
    q=A[s+i]; p0=V(q['mesh']['rd'][1][:3]); t=[V(p) for p in q['rope']['rdt'][0]]
    if not hits(t,q,('Hero',),0): continue
    best=min(((x,z) for z in(1,-1) for x in range(3,60,3) if not hits([p0+ry(np.radians(z*x))@(p-p0) for p in t],q,('Hero',),.05)),default=(0,1)); n[i],sg=best
g=smooth(n,6)*sg; print('rod turn 82',[round(x) for x in g])
for i in range(C[81]['startFrame']-s,14): # clip 81 holds the rod the same way
    q=A[s+i]; m=V(q['mesh']['rd'][1]); p0=m[:3]; R=ry(np.radians(g[max(i,0)])); q['mesh']['rd'][1]=[round(float(v),4) for v in list(p0)+list((R@m[3:].reshape(3,3)).reshape(-1))]; t=q['rope']['rdt'][0]; o=V(t[-1]); t[:]=[R3(p0+R@(V(p)-p0)) for p in t]; d=V(t[-1])-o; l=q['rope'].get('rdl')
    if l: K=len(l[0])-1; l[0]=[R3(V(p)+d*(1-j/K)) for j,p in enumerate(l[0])]
for f in range(C[81]['startFrame'],C[81]['endFrame']): # still through his head? turn it a little more, softly
    pass
F=list(range(C[81]['startFrame'],C[81]['endFrame'])); n=np.zeros(len(F)); D=-1 if g[0]<0 else 1
def tn(f,a):
    q=A[f]; p0=V(q['mesh']['rd'][1][:3]); R=ry(np.radians(a)); return [p0+R@(V(p)-p0) for p in q['rope']['rdt'][0]],R,p0
for i,f in enumerate(F):
    for a in range(0,70,2):
        if not hits(tn(f,D*a)[0],A[f],('Hero','Dad'),.03): break
    n[i]=a
h=smooth(n,12); print('more 81',[round(x) for x in h])
for i,f in enumerate(F):
    if h[i]<.05: continue
    q=A[f]; t,R,p0=tn(f,D*h[i]); m=V(q['mesh']['rd'][1]); q['mesh']['rd'][1]=[round(float(v),4) for v in list(p0)+list((R@m[3:].reshape(3,3)).reshape(-1))]; q['rope']['rdt'][0]=[R3(p) for p in t]; l=q['rope']['rdl'][0]; d=t[-1]-V(l[0]); K=len(l)-1; l[:]=[R3(V(p)+d*(1-j/K)) for j,p in enumerate(l)]
# clip 9: the captain steps round the rope
s=C[9]['startFrame']
for i in range(-3,12):
    q=A[s+i]; b=q['act'].get('Captain')
    if not b or 'tail' not in q['rope']: continue
    x=b['F']['Torso'][0]; k=max(0,1-abs(i-4)/8)*.9*(1 if x>=0 else -1); print(i,round(x,2),end=' ')
    if i<0: continue
    for p in b['F'].values(): p[0]=round(p[0]+k,3)
    for h in 'RL':
        for j in(0,1,2): b[h][j][0]=round(b[h][j][0]+k,3)
print()
# clip 122, picture 13: the line swings past beside the boy
a0,b0=[V(A[4600]['rope']['rdl'][0][i]) for i in(0,-1)]; A[4600]['rope']['rdl'][0]=[R3(p) for p in q3(a0,V([96.4,4,33]),b0)]
# clip 80 starts after the iron ring has left the boy (camera way 2904..2929 over the whole clip)
B={f:json.loads(json.dumps(A[f]['cam'])) for f in range(2895,2930)}
for f in range(2895,2930):
    x=2917+(f-2895)*12/34; i=min(int(x),2928); t=x-i; a,b=B[i],B[i+1]; m=V(a['cf'])*(1-t)+V(b['cf'])*t; M=m[3:].reshape(3,3); z=M[:,2]/np.linalg.norm(M[:,2]); y=M[:,1]-z*(M[:,1]@z); y/=np.linalg.norm(y); M=np.stack([np.cross(y,z),y,z],1)
    A[f]['cam']=dict(a,cf=[round(float(v),4) for v in list(m[:3])+list(M.reshape(-1))],fov=round(a['fov']*(1-t)+b['fov']*t,3),C=[round(float(v),3) for v in m[:3]],P=[round(float(v),3) for v in V(a['P'])*(1-t)+V(b['P'])*t])
# clips 85-88: mouth shut (from above the open mouth showed a flat pale floor)
for f in range(C[85]['startFrame'],C[87]["endFrame"]):
    m=A[f]['mesh']; m['g_h'][0]='g_head0'; m.pop('g_th',None)
open(P,'w').write('\n'.join(json.dumps(q,separators=(',',':')) for q in Q)+'\n')
