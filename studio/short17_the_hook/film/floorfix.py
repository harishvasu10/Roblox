# floorfix.py (after handfix; Harish 1 Jan 08:36-08:42 IST): 30-33/39 sandwich lies on the open hand, 45-47 line round Dad and rod/hook/line stay on the floor, 105 Hero there before 106, 121 jump clouds stay + kids fall on, 33 sock and 102 plates not in the floor, clouds kept over joints, 24 gown before the mast
import json,copy,numpy as np
P='/tmp/f17/all.txt'; Q=[json.loads(l) for l in open(P)]; A={q['f']:q for q in Q}; V=lambda x:np.array(x,float); R3=lambda v:[round(float(x),3) for x in v]
C={c['n']:c for c in json.load(open('/mnt/project-files/short20/studio_brief/hook_full_clips.json'))}; s=lambda n:C[n]['startFrame']; sm=lambda x:(lambda k:k*k*(3-2*k))(min(max(x,0),1))
Z=np.load('/tmp/f17/assets.npz'); MP={}
def pts(n):
    if n not in MP: MP[n]=np.concatenate([Z[k] for k in Z.files if k.split('|')[0]==n and k[-1]=='p']).astype(float)
    return MP[n]
def low(m): # lowest point over the floor
    R=V(m[1][3:]).reshape(3,3); sc=m[2] if isinstance(m[2],list) else [m[2]]*3; return m[1][1]+((pts(m[0])*V(sc))@R.T)[:,1].min()
def lift(m,e=.03):
    l=low(m)
    if l<e: m[1][1]=round(m[1][1]+e-l,4)
def orth(a,b): a=a/np.linalg.norm(a); b=b-a*(a@b); b/=np.linalg.norm(b); return np.stack([a,b,np.cross(a,b)],1)
def mixR(M,W,k): X=M+(W-M)*k; return orth(X[:,1],X[:,0])[:,[1,0,2]]*V([1,1,-1]) if 0 else np.stack((lambda y,x:[x,y,np.cross(x,y)])(*(lambda y,x:(y,(x-y*(x@y))/np.linalg.norm(x-y*(x@y))))(X[:,1]/np.linalg.norm(X[:,1]),X[:,0])),1)
def seen(f,p,m=1.0):
    c=A[f]['cam']; o=V(c['cf']); l=(V(p)-o[:3])@o[3:].reshape(3,3); t=np.tan(np.radians(c['fov']/2)); return -l[2]>.5 and abs(l[0])<-l[2]*t*.5625*m and abs(l[1])<-l[2]*t*m
# sandwiches: hand open, palm up, sandwich on top of it
for a,b in((s(30),s(34)),(s(39),s(40))):
    for f in range(a,b):
        d=A[f]['act']['Dad']
        for k,h in(('s1','R'),('sw2','L'),('hs2','L')):
            m=A[f]['mesh'].get(k)
            if not m or 'sandwich' not in m[0]: continue
            H=d[h]; fd=V(H[3]); fd[1]=0; fd/=np.linalg.norm(fd); H[3]=R3(fd); H[4]=R3(np.cross(fd,[0,1,0])*(1 if h=='R' else -1)); c=V(H[2])+fd*.5; m[1][:3]=R3([c[0],H[2][1]+.47,c[2]])
# 45-47
g0=s(45); D0=V(A[s(46)]['mesh']['rd'][1]); RT0=[V(p) for p in A[s(46)]['rope']['rdt'][0]]
land=next(f for f in range(g0,s(46)) if A[f]['mesh']['rd'][1][1]<.3)
def cat(W,n=33):
    W=V(W); d=np.r_[0,np.cumsum(np.sqrt(np.linalg.norm(np.diff(W,axis=0),axis=1)))]; t=np.linspace(0,d[-1],n); o=[]; X=np.vstack([2*W[0]-W[1],W,2*W[-1]-W[-2]]); T=np.r_[-d[1],d,2*d[-1]-d[-2]]
    for u in t:
        i=min(max(np.searchsorted(d,u,'right'),1),len(d)-1); p0,p1,p2,p3=X[i-1:i+3]; t0,t1,t2,t3=T[i-1:i+3]
        a1=(t1-u)/(t1-t0)*p0+(u-t0)/(t1-t0)*p1; a2=(t2-u)/(t2-t1)*p1+(u-t1)/(t2-t1)*p2; a3=(t3-u)/(t3-t2)*p2+(u-t2)/(t3-t2)*p3; b1=(t2-u)/(t2-t0)*a1+(u-t0)/(t2-t0)*a2; b2=(t3-u)/(t3-t1)*a2+(u-t1)/(t3-t1)*a3; o.append((t2-u)/(t2-t1)*b1+(u-t1)/(t2-t1)*b2)
    return o
DZ=-.7; fall0=next(f for f in range(s(46),s(47)) if A[f]['mesh']['hk'][1][1]<3.0)-3; HK0=copy.deepcopy(A[s(46)]['mesh']['hk']); yw=V([-.97,0,.24]); 
Mflat=np.stack([V([.2,0,-.98]),V([.98,0,.2]),np.cross(V([.2,0,-.98]),V([.98,0,.2]))],1)   # hook lies on its side: ring left, bend to the right of the picture's left
for f in range(g0,s(48)):
    q=A[f]; rd=q['mesh']['rd']; rt=q['rope']['rdt'][0]
    if f>=s(46): rd[1]=[float(x) for x in D0]; q['rope']['rdt'][0]=[list(map(float,p)) for p in RT0]; rt=q['rope']['rdt'][0]
    # rod on the planks, a bit nearer to the edge so that it lies free of the feet
    k=sm((f-land+10)/6); up=max(0,.04-low(rd)) ; rd[1][2]+=DZ*k; rd[1][1]+=up; rd[1]=[round(float(x),4) for x in rd[1]]
    for p in rt: p[2]=round(p[2]+DZ*k,3); p[1]=round(max(p[1]+up,.2),3)
    h=q['mesh']['hk']
    if f>=fall0:
        k=(f-fall0)/11; k1=min(k,1); pos0=V(HK0[1][:3]); M0=V(HK0[1][3:]).reshape(3,3); p1=V([103.05,0,31.9]); xz=sm(k*1.05); y=pos0[1]*(1-k1**2)+(.35*np.sin(np.pi*min((k-1)/.45,1)) if 1<k<1.45 else 0); M=mixR(M0,Mflat,sm(k1*1.15)); out=V([-.45,0,.1])*np.sin(np.pi*min(k1,1))
        h[0]='hook'; h[2]=HK0[2] if len(HK0)>2 else 1; h[1]=[round(float(v),4) for v in [*(pos0*(1-xz)+p1*xz+out)[[0]],y,*(pos0*(1-xz)+p1*xz+out)[[2]],*M.reshape(-1)]]; lift(h,.02)
    HM=V(h[1]); ring=HM[:3]+HM[3:].reshape(3,3)@V([0,.42*1.15,0]); tip=V(rt[-1]); da=V(q['act']['Dad']['F']['Torso']); he=V(q['act']['Hero']['F']['Torso'][:3]); back=da[3:].reshape(3,3)@V([0,0,1]); back[1]=0; back=back/np.linalg.norm(back) if np.linalg.norm(back)>.3 else V([-.98,0,.2])
    if f>=s(46)-1 or 1:
        g=sm((f-land+9)/12); hi=ring+back*.55+V([0,.35,0]); mid=V([(da[0]+he[0])/2-.1,5.9,33.6]); mid2=V([min(mid[0],tip[0]-.2),max(6.3,min(tip[1]-.9,7)),32.2])
        air=[ring,hi,mid,mid2,tip]
        e=sm((f-fall0)/11) if f>=fall0 else 0; a=ring+back*.5*(1-e)+V([-.15*e,-.5*(1-e),.0]); lo=[ring,a,V([103.15-.3*e,.05+.9*(1-e),33.1*(1-e)+31.2*e]),V([103.35+.1*e,.05,31.6*(1-e)+30.2*e]),V([105.2,.05,30.2*(1-e)+29.9*e]),tip]
        air6=[ring,hi,(hi+mid)/2+V([0,.25,0]),mid,mid2,tip]; W=[u*(1-g)+v*g for u,v in zip(air6,lo)]; L=cat(W); L=[R3([p[0],max(p[1],.07),p[2]]) for p in L]; L[0]=R3(ring); L[-1]=R3(tip); q['rope']['rdl'][0]=L
# check: line, hook shank and ring against all bodies
T=[]
for f in range(g0,s(48)):
    q=A[f]; L=V(q['rope']['rdl'][0]); S=np.concatenate([L[:-1]+(L[1:]-L[:-1])*t for t in(0,.33,.66)]); hm=V(q['mesh']['hk'][1]); sh=[hm[:3]+hm[3:].reshape(3,3)@V([0,y,0]) for y in np.linspace(-1.2,.6,8)]; rd=V(q['mesh']['rd'][1]); rr=[rd[:3]+rd[3:].reshape(3,3)@V([0,0,z]) for z in np.linspace(-.9,.9,5)]; rt=V(q['rope']['rdt'][0]); rr+=[*(rt[:-1]+(rt[1:]-rt[:-1])*.5),*rt]
    for n in('Dad','Hero'):
        z=q['act'][n].get('z') or 1
        for p,h in(('Head',(.62,.65,.62)),('Torso',(1,1,.5)),('LA',(.5,1,.5)),('RA',(.5,1,.5)),('LL',(.5,1,.5)),('RL',(.5,1,.5))):
            F=V(q['act'][n]['F'][p])
            for nm,X in(('line',S),('shank',V(sh)),('rod',V(rr))):
                if nm=='rod' and (n=='Hero' and f<land): continue
                K=np.abs((X-F[:3])@F[3:].reshape(3,3)/z)
                if (K<V(h)+.03).all(1).any(): T.append((nm,n,p,f-s(45)))
o={}
for a,b,c,f in T: o.setdefault((a,b,c),[]).append(f)
print('45-47 touch',{k:(len(v),v[0],v[-1]) for k,v in o.items()},'land',land-g0,'hook falls',fall0-g0,'low',[round(low(A[f]['mesh'][k]),2) for f in(s(46),s(47),s(48)-1) for k in('rd','hk')])
# 33 sock lies on the planks, 102 plates never in the floor
for f in range(s(33),s(34)):
    m=A[f]['mesh'].get('sk')
    if m: lift(m,.03)
for f in range(s(102),s(103)+8):
    for k,m in A[f]['mesh'].items():
        if k[:2]=='pl' and m[1][1]<3: lift(m,.02)
# Hero stands in the crowd already in 105, turns round for 106
h=A[s(106)]['act']['Hero']; c=V(h['F']['Torso'][:3]); print('Hero 106',c,'seen from',[f for f in range(s(105)-30,s(106)) if seen(f,c,1.1)][:3])
def turn(a,w):
    a=copy.deepcopy(a); t=np.radians(w); R=V([[np.cos(t),0,np.sin(t)],[0,1,0],[-np.sin(t),0,np.cos(t)]])
    for k,v in a['F'].items(): X=V(v); a['F'][k]=[round(float(x),4) for x in [*(c+R@(X[:3]-c)),*(R@X[3:].reshape(3,3)).reshape(-1)]]
    for z in 'LR':
        for j in range(3): a[z][j]=R3(c+R@(V(a[z][j])-c))
        for j in(3,4): a[z][j]=R3(R@V(a[z][j]))
    return a
for f in range(s(105)-25,s(106)):
    if 'Hero' not in A[f]['act']: A[f]['act']['Hero']=turn(h,180*(1-sm((f-s(106)+11)/11)))
# clouds stay over the joints
for a,bs in((120,(121,122,123,124,125)),(86,(87,)),(104,(105,106,107))):
    ad=A[s(a+1)-1]['cloud'][1].get('add')
    for b in bs:
        for f in range(s(b),s(b+1)):
            cl=A[f]['cloud']
            if ad and 'add' not in cl[1]: cl[1]=dict(cl[1],add=copy.deepcopy(ad))
for f in(2950,3000): print('drift',[A[g]['cloud'][0] for g in range(f-2,f+3)]); A[f]['cloud'][0]=A[f+1]['cloud'][0]
# 121 the children fall on into the clouds
e=s(121)-1; n=0
for i in range(1,9):
    k='K%d'%i
    if k not in A[e]['act']: continue
    a1=A[e]['act'][k]; p=V(a1['F']['Torso'][:3]); v=p-V(A[e-1]['act'][k]['F']['Torso'][:3]); gr=-30*2*(.5/30)**2
    for f in range(e+1,s(122)):
        t=f-e; d=v*t+V([0,gr*t*t/2,0])
        if (p+d)[1]<-60 or (p[0]<92.5): A[f]['act'].pop(k,None) if p[0]>=92.5 else None; continue
        a=copy.deepcopy(a1)
        for z in a['F']: a['F'][z][:3]=R3(V(a['F'][z][:3])+d)
        for z in 'LR':
            for j in range(3): a[z][j]=R3(V(a[z][j])+d)
        if seen(f,p+d,1.25): A[f]['act'][k]=a; n+=1
        else: A[f]['act'].pop(k,None)
print('121 kids',n)
for f in range(s(24)-12,s(26)):
    m=A[f]['mesh'].get('gs')
    if m and isinstance(m[2],list) and m[2][2]>1.15: m[2][2]=round(1.15+(m[2][2]-1.15)*.5,3)
open(P,'w').write('\n'.join(json.dumps(q,separators=(',',':')) for q in Q)+'\n'); print('floorfix ok')
