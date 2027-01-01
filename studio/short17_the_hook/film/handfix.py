# handfix.py (after midfix): loose things and rod against bodies: 23 Dad beside the gown, 33 red sock falls in front of both, 76 socks fly in from outside, 81/82 the rod is in his fist, not behind his head
import json,copy,numpy as np
P='/tmp/f17/all.txt'; Q=[json.loads(l) for l in open(P)]; A={q['f']:q for q in Q}; V=lambda x:np.array(x,float); R3=lambda v:[round(float(x),3) for x in v]
C={c['n']:c for c in json.load(open('/mnt/project-files/short20/studio_brief/hook_full_clips.json'))}; s=lambda n:C[n]['startFrame']
def sc(f,p):
    c=A[f]['cam']; m=V(c['cf']); l=(V(p)-m[:3])@m[3:].reshape(3,3); t=np.tan(np.radians(c['fov']/2)); return V([l[0]/(-l[2]*t*.5625),l[1]/(-l[2]*t),-l[2]])
def rot(a,b):
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); v=np.cross(a,b); c=a@b; K=V([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
# 23
h0=A[s(23)-2]['act']['Dad']['F']['Head'][0]; h1=A[s(23)+3]['act']['Dad']['F']['Head'][0]
for i in range(-1,3):
    d=A[s(23)+i]['act']['Dad']; dx=h0+(h1-h0)*(i+2)/5-d['F']['Head'][0]
    for k in d['F']: d['F'][k][0]=round(d['F'][k][0]+dx,3)
    for k in 'LR':
        for j in(0,1,2): d[k][j][0]=round(d[k][j][0]+dx,3)
# 33
a=A[s(33)+18]['mesh']['sk'][1][:3]
for f in range(s(33)+19,s(34)):
    if 'sk' not in A[f]['mesh']: continue
    k=min((f-s(33)-18)/26,1); g=min(k*1.9,1); g=g*g*(3-2*g); A[f]['mesh']['sk'][1][:3]=R3([a[0]+(104.15-a[0])*g,a[1]-(a[1]-.35)*k**1.7,a[2]+(29.7-a[2])*g])
# 76
T=[('fz1','sock1'),('fz2','leafbit'),('fz3','sock3'),('fz4','paper')]; ref=copy.deepcopy(A[s(76)+12]['mesh'])
for p in range(0,s(77)-s(76)):
    f=s(76)+p; A[f]['rope']=A[f]['rope']
    for i,(k,n) in enumerate(T):
        m=copy.deepcopy(ref[k]); o=A[f]['mesh'].get(k); m[1][3:]=(o or m)[1][3:]; m[1][:3]=R3([-6.5-1.1*i,7.2+.55*(i%3)+1.1*np.sin(p*.16+i*1.3),-2.5-1.0*i+.95*p]); A[f]['mesh'][k]=m
    if p in(0,s(77)-s(76)-1): print('76',p,[list(np.round(sc(f,A[f]['mesh'][k][1][:3])[:2],2)) for k,_ in T])
for f in range(s(77),s(78)):
    for k,_ in T: A[f]['mesh'].pop(k,None)
# 81, 82
def seg(p,q,c): d=q-p; t=np.clip((c-p)@d/(d@d),0,1); return np.linalg.norm(p+d*t-c)
def pose(f,w,D):
    q=A[f]; m=V(q['mesh']['rd'][1]); M=m[3:].reshape(3,3); ax=-M[:,2]; L=V(q['act']['Hero']['L'][2]); d=ax*(1-w)+D/np.linalg.norm(D)*w; d/=np.linalg.norm(d); R=rot(ax,d); b=(L-.3*d)*w+m[:3]*(1-w); pts=[b+R@(V(p)-m[:3]) for p in q['rope']['rdt'][0]]; return b,R@M,pts
def cost(f,w,D):
    b,_,pts=pose(f,w,D); q=A[f]; c=0; ch=[b]+pts; H=q['act']['Hero']['F']; Da=q['act']['Dad']['F']; L=[(H['Head'],.95),(Da['Head'],1.0),(H['Torso'],1.0),(Da['Torso'],1.2)]
    for X,r in L:
        for p,z in zip(ch,ch[1:]): c+=max(0,r-seg(p,z,V(X[:3])))*6
    for X in(H['Head'],Da['Head']): # not in front of a face
        h=sc(f,X[:3]); r=.85/(h[2]*np.tan(np.radians(q['cam']['fov']/2)))
        for p in ch[1:]:
            y=sc(f,p)
            if y[2]<h[2] and np.hypot((y[0]-h[0])*.5625,y[1]-h[1])<r: c+=.5
    return c
W={f:(1 if f<s(82)+2 else (lambda k:1-k*k*(3-2*k))(min((f-s(82)-2)/9,1))) for f in range(s(81),s(82)+12)}
D=V([.13,1,-.1]); print('81 rod',[round(cost(f,W[f],D),2) for f in W])
for f,w in W.items():
    if w<=0: continue
    b,M,pts=pose(f,w,D); q=A[f]; t0=V(q['rope']['rdt'][0][-1]); q['mesh']['rd'][1]=[round(float(v),4) for v in [*b,*M.reshape(-1)]]; q['rope']['rdt'][0]=[R3(p) for p in pts]
    if 'rdl' in q['rope']: l=q['rope']['rdl'][0]; K=len(l)-1; q['rope']['rdl'][0]=[R3(V(p)+(pts[-1]-t0)*(1-j/K)) for j,p in enumerate(l)]
# 24 (Harish 1 Jan: camera fast up the mast, bride longer): rise 841-858 along the old way, then she stays in the picture with a soft drift
def look(C0,P0):
    b=(C0-P0)/np.linalg.norm(C0-P0); r=np.cross([0,1,0],b); r/=np.linalg.norm(r); u=np.cross(b,r); return [round(float(v),4) for v in [*C0,*np.stack([r,u,b],1).reshape(-1)]]
F0,F1,F2=s(23)+15,s(24)+6,s(25); old={f:copy.deepcopy(A[f]) for f in range(F0,F2)}; oc=V([old[f]['cam']['C'] for f in range(F0,F2)]); op=V([old[f]['cam']['P'] for f in range(F0,F2)]); of=V([old[f]['cam']['fov'] for f in range(F0,F2)])
L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(oc,axis=0),axis=1))]; Ce,Pe=oc[-1],op[-1]; log=[]; sw=None
for f in range(F0,F2):
    k=min((f-F0)/(F1-F0),1); e=k**2.2*(3.2-2.2*k) if k<1 else 1; x=L[-1]*min(max(e,0),1); g=lambda a:np.array([np.interp(x,L,a[:,i]) for i in range(3)]) if a.ndim>1 else float(np.interp(x,L,a))
    C0,P0,fv=g(oc),g(op),g(of); h=max((f-F1+5)/(F2-F1+5),0); h=h*h*(3-2*h); B=V([0,97.6,320.8]); d=C0-B; a=np.radians(-13*h); d=V([d[0]*np.cos(a)+d[2]*np.sin(a),d[1],-d[0]*np.sin(a)+d[2]*np.cos(a)])*(1-.1*h)
    if h>0: C0=B+d; P0=P0+(V([0,97.0,320.8])-P0)*h
    if sw is None and C0[1]>48: sw=f
    src=old[min(f,s(24)+8)] if sw is None else old[f if f>=s(24)+14 else min(2*(s(24)+14)-f,F2-1)]; q=copy.deepcopy(src); q['f']=f; q['shot']=old[f]['shot']; c=copy.deepcopy(old[f]['cam']); c['C']=R3(C0); c['P']=R3(P0); c['cf']=look(C0,P0); c['fov']=round(fv,3); q['cam']=c; A[f].clear(); A[f].update(q); log.append((f,round(C0[1],1)))
print('24 swap',sw,log)
open(P,'w').write('\n'.join(json.dumps(q,separators=(',',':')) for q in Q)+'\n'); print('handfix ok')
