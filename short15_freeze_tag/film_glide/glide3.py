"""glide.py in.json out.json : one place = one gliding camera. Joins neighbouring shots of the same place (camera + poses). in/out: list of pictures"""
import json,math,sys,copy,re,numpy as np
from collections import defaultdict
src,dst=sys.argv[1:3]
al=json.load(open(src)); d=[x for x in al if x['tag'].isdigit()]; rest=[x for x in al if not x['tag'].isdigit()]
hk={int(x['tag'].split('_')[1]):x for x in rest if x['tag'].startswith('hook2_')}
for i in range(103):
    if i in hk: t,sh=d[i]['tag'],d[i]['shot']; d[i]=json.loads(json.dumps(hk[i])); d[i]['tag']=t; d[i]['shot']=sh; d[i]['f']=i
A_=np.array; nrm=lambda v:v/(np.linalg.norm(v)+1e-9)
def ss(k): k=min(1,max(0,k)); return k*k*k*(k*(6*k-15)+10)
def R(cf): return A_(cf[3:12],float).reshape(3,3)
def ortho(M): u,_,v=np.linalg.svd(M); r=u@v; return r if np.linalg.det(r)>0 else u@np.diag([1,1,-1])@v
def slerp(a,b,k):
    D=a.T@b; an=math.acos(max(-1,min(1,(np.trace(D)-1)/2)))
    if an<1e-4: return ortho(a*(1-k)+b*k)
    if an>3.05: return ortho(a*(1-k)+b*k+1e-3)
    ax=A_([D[2,1]-D[1,2],D[0,2]-D[2,0],D[1,0]-D[0,1]])/(2*math.sin(an)); t=an*k; K=A_([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]])
    return a@(np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K)
def cfl(a,b,k): p=A_(a[:3])*(1-k)+A_(b[:3])*k; return [round(float(v),4) for v in list(p)+list(slerp(R(a),R(b),k).ravel())]
def mix(a,b,k,key=''):
    if k<=0: return a
    if k>=1: return b
    if isinstance(a,bool) or isinstance(b,bool) or type(a)==str or type(b)==str or a is None or b is None: return b if k>.5 else a
    if isinstance(a,(int,float)) and isinstance(b,(int,float)): return round(a+(b-a)*k,4) if key not in('t',) else b
    if isinstance(a,list) and isinstance(b,list) and len(a)==len(b):
        if len(a)==12 and all(isinstance(v,(int,float)) for v in a+b): return cfl(a,b,k)
        r=[mix(p,q,k) for p,q in zip(a,b)]
        if key in('f','th3') : r=[round(float(v),4) for v in nrm(A_(r,float))]
        return r
    if isinstance(a,dict) and isinstance(b,dict):
        o={}
        for n in set(a)|set(b):
            if n in a and n in b: o[n]=mix(a[n],b[n],k,n)
            elif (k>.5)==(n in b): o[n]=b.get(n,a.get(n))
        return o
    return b if k>.5 else a
def hand(a,b,k):
    r=mix(a,b,k)
    if 0<k<1:
        for i in(3,4): r[i]=[round(float(v),4) for v in nrm(A_(r[i],float))]
    return r
def person(a,b,k):
    if k<=0: return a
    if k>=1: return b
    o={n:(b if k>.35 else a)[n] for n in(b if k>.35 else a)}
    o['F']={p:cfl(a['F'][p],b['F'][p],k) for p in b['F'] if p in a['F']}
    for s in 'LR': o[s]=hand(a[s],b[s],k)
    o['o']=mix(a.get('o') or {},b.get('o') or {},k) ; return o
# ---- cameras as target, yaw, elevation, distance, fov, roll
def cd(x):
    c=x['cam']; C=A_(c['cf'][:3],float); M=R(c['cf']); fw=-M[:,2]
    P=c.get('P'); L=max(5,float(A_([P[i]-C[i] for i in range(3)])@fw)) if P else 24
    T=C+fw*L; off=C-T; return dict(T=T,yaw=math.atan2(off[0],off[2]),el=math.asin(off[1]/L),L=L,fov=c['fov'],roll=math.atan2(M[1,0],M[1,1]))
def cb(q):
    off=A_([math.sin(q['yaw'])*math.cos(q['el']),math.sin(q['el']),math.cos(q['yaw'])*math.cos(q['el'])]); C=q['T']+off*q['L']
    C[1]=max(C[1],.5); z=nrm(C-q['T']); x=nrm(np.cross([0,1,0],z)); y=np.cross(z,x); cr,sr=math.cos(q['roll']),math.sin(q['roll']); X=x*cr+y*sr; Y=-x*sr+y*cr
    M=np.stack([X,Y,z],1); return [round(float(v),4) for v in list(C)+list(M.ravel())]
wr=lambda a:(a+math.pi)%(2*math.pi)-math.pi
def cl(a,b,k):
    H=lambda q:q['L']*math.tan(math.radians(q['fov']/2)); fov=a['fov']+(b['fov']-a['fov'])*k; h=math.exp(math.log(H(a))*(1-k)+math.log(H(b))*k)
    return dict(T=a['T']*(1-k)+b['T']*k,yaw=a['yaw']+wr(b['yaw']-a['yaw'])*k,el=a['el']+(b['el']-a['el'])*k,L=h/math.tan(math.radians(fov/2)),fov=fov,roll=a['roll']+wr(b['roll']-a['roll'])*k)
def ext(q1,q0,n): # hold with fading speed: q1 = edge, q0 = its neighbour inside
    s=(1-.86**n)/(1-.86)*.86; o=dict(q1)
    for k in('T','el','L','fov','roll'): o[k]=q1[k]+(q1[k]-q0[k])*s
    o['yaw']=q1['yaw']+wr(q1['yaw']-q0['yaw'])*s; o['fov']=min(70,max(10,o['fov'])); o['L']=max(5,o['L']); return o
from fixes2 import pre,shper,shrc,CONE; IN,OUT=pre(d); TIMECUT={(66,67),(67,68),(74,75)}
SPLIT={2718,2781,2889,3152,3528}
for x in d: x['sub']=x['shot']
for f in SPLIT:
    s_=d[f]['shot']; g=f
    while d[g]['shot']==s_: d[g]['sub']=s_+.5; g+=1
seg=[];s=0
for i in range(1,len(d)+1):
    if i==len(d) or d[i]['sub']!=d[i-1]['sub']: seg.append((s,i)); s=i
Q=[cd(x) for x in d]; N=[dict(q) for q in Q]
def same(a,b): return a['place'][:2]==b['place'][:2]
def inview(q,p,r):
    cf=cb(q); M=R(cf); v=(A_(p,float)-A_(cf[:3]))@M
    if v[2]>-.5: return False
    h=-v[2]*math.tan(math.radians(q['fov']/2)); return abs(v[0])<h*9/16+r and abs(v[1])<h+r
rep=[]
def pos(kind,x,n):
    if kind=='a': v=x['act'].get(n); return v and v['F']['Torso'][:3]
    if kind=='r': v=x.get('rc'); return v and [v['root'][0],5 if v.get('fold',0)<.5 else 3.4,v['root'][2]]
    v=x['prop'].get(n)
    if v is None: return None
    q=v[0] if isinstance(v,list) and v and isinstance(v[0],list) else v
    try: return [float(q[0]),float(q[1]),float(q[2])]
    except Exception: return [0,-99,0]
RAD={'a':1.9,'r':4.6,'p':1.3}
def bump(k): return math.sin(math.pi*min(1,max(0,k)))**.6
def rot(p,yaw):
    """whole person turned by yaw around his own middle"""
    T=A_(p['F']['Torso'][:3]); c,s_=math.cos(yaw),math.sin(yaw); M=A_([[c,0,s_],[0,1,0],[-s_,0,c]])
    for k,v in p['F'].items(): q=M@(A_(v[:3])-T)+T; p['F'][k]=[round(float(z),4) for z in list(q)+list((M@R(v)).ravel())]
    for h in 'LR':
        for j in(0,1,2): p[h][j]=[round(float(z),4) for z in M@(A_(p[h][j],float)-T)+T]
        for j in(3,4): p[h][j]=[round(float(z),4) for z in M@A_(p[h][j],float)]
def legs(p,ph,am):
    for l,sg in(('LL',1),('RL',-1)):
        cf=p['F'][l]; M=R(cf); hip=A_(cf[:3])+M@A_([0,1,0]); a=sg*am*math.sin(ph); X=A_([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); M2=M@X; q=hip+M2@A_([0,-1,0]); p['F'][l]=[round(float(z),4) for z in list(q)+list(M2.ravel())]
def fwd(p): M=R(p['F']['Torso']); return math.atan2(-M[0,2],-M[2,2])
def clC(a,b,k):
    """camera place and view turned on their own (long zooms)"""
    ca,cb_=cb(a),cb(b); C=A_(ca[:3])*(1-k)+A_(cb_[:3])*k; M=slerp(R(ca),R(cb_),k); f=math.degrees(2*math.atan(math.exp(math.log(math.tan(math.radians(a['fov']/2)))*(1-k)+math.log(math.tan(math.radians(b['fov']/2)))*k))); L=24.; T=C-M[:,2]*L; o=C-T
    return dict(T=T,yaw=math.atan2(o[0],o[2]),el=math.asin(o[1]/L),L=L,fov=f,roll=0)
def street(q,x):
    if x['place'][0]!='street': return q
    c=cb(q); lim=max(11.6,abs(q['T'][0])+1.5)
    if abs(c[0])>lim:
        t=(math.copysign(lim,c[0])-q['T'][0])/(c[0]-q['T'][0]); q=dict(q); h=q['L']*math.tan(math.radians(q['fov']/2)); q['L']=max(6,q['L']*t); q['fov']=min(66,2*math.degrees(math.atan(h/q['L'])))
    return q
for (a0,b),(b_,e) in zip(seg,seg[1:]):
    sa_,sb_=d[b-1]['sub'],d[b]['sub']
    if not same(d[b-1],d[b]) or (sa_,sb_) in TIMECUT: continue
    pa,pb=copy.deepcopy(d[b-1]),copy.deepcopy(d[b]); la,lb=b-a0,e-b; ent,ext_=IN.get(sb_,{}),OUT.get(sa_,{})
    dy=abs(wr(Q[b]['yaw']-Q[b-1]['yaw'])); dc=np.linalg.norm(A_(cb(Q[b])[:3])-A_(cb(Q[b-1])[:3])); far=max(Q[b]['L'],Q[b-1]['L'])>3.4*min(Q[b]['L'],Q[b-1]['L']) or np.linalg.norm(Q[b]['T']-Q[b-1]['T'])>25
    G=1+min(.9,dy/1.6*.6+max(0,dc-14)/25*.5); h1=min(int(19*G),int(la*.5)); h2=min(int(22*G),int(lb*.62))
    if b==2718: h1,h2=19,28
    W={}
    for f in range(b-h1,b+h2):
        k=ss((f-(b-h1)+.5)/(h1+h2)); a=dict(N[f]) if f<b else ext(Q[b-1],Q[b-2],f-b+1); c=dict(Q[f]) if f>=b else ext(Q[b],Q[b+1],b-f)
        W[f]=street((clC if far else cl)(a,c,k),d[f])
    N.__class__
    for f in W: N[f]=W[f]
    # people and things
    log=[]; big=0
    def path(n,u,v,kind,PA,w,t0):
        """PA(f)= record of the old side held; blends place and pose over w pictures"""
    for kind,sa,sb in(('a',pa['act'],pb['act']),('p',pa['prop'],pb['prop']),('r',{'RC':1} if pa.get('rc') else {},{'RC':1} if pb.get('rc') else {})):
        for n in sorted(set(sa)|set(sb)):
            u,v=pos(kind,pa,n),pos(kind,pb,n)
            if v is not None and n in ent and (u is None or n=='ConeM'): # comes in
                dx,dz=ent[n]; w=min(int(max(14,math.hypot(dx,dz)*1.5)),int(lb*.8)); 
                for f in range(b,b+w):
                    k=ss((f-b+1)/(w+1)); q=1-k
                    if kind=='a':
                        p=copy.deepcopy(d[f]['act'][n]); ang=wr(math.atan2(-dx,-dz)-fwd(p)); rot(p,ang*bump(.5+.5*k) if k>.5 else ang); shper(p,dx*q,dz*q); legs(p,f*.62,.75*min(1,4*k*q+.15)); d[f]['act'][n]=p
                    else: shrc(d[f]['rc'],dx*q,dz*q); w0=d[f]['rc'].get('walk') or [0,0]; dd=math.hypot(dx,dz); d[f]['rc']['walk']=[round(w0[0]+dd*k*.92,3),round(max(w0[1],min(.9,dd*(k-ss((f-b)/(w+1)))*3)),3)]
                g=ent[n]; first=[v[0]+dx,v[1],v[2]+dz]
                if inview(N[b],first,RAD[kind]): log.append(n+' ENTERS IN VIEW')
                continue
            if v is None and u is not None and n in ext_: # leaves
                dx,dz=ext_[n]; w=min(int(math.hypot(dx,dz)*1.15),lb)
                for f in range(b,b+w):
                    k=(f-b+1)/w; p=copy.deepcopy(pa['act'][n]); shper(p,dx*k,dz*k); legs(p,f*.62,.75); d[f]['act'][n]=p
                    if f==b+w-1 and inview(N[f],[u[0]+dx,3,u[2]+dz],1): log.append(n+' LEAVES IN VIEW')
                continue
            if u and v:
                m=math.dist(u,v)
                if m<.02 and kind=='p': continue
                sp=.42 if m>5 else .3
                w=min(max(13,int(m/sp)),int(lb*.85)); big=max(big,m/w if m>3 else 0)
                side=0
                if kind!='p' and m>4: # bend the way round somebody who stands on it
                    for n2 in set(pa['act'])|{'RC'}:
                        if n2==n: continue
                        z=pos('r' if n2=='RC' else 'a',pb,n2) or pos('r' if n2=='RC' else 'a',pa,n2)
                        if not z: continue
                        s1=A_([v[0]-u[0],v[2]-u[2]]); t_=np.dot(A_([z[0]-u[0],z[2]-u[2]]),s1)/(m*m); 
                        if .08<t_<.92:
                            c_=(s1[0]*(z[2]-u[2])-s1[1]*(z[0]-u[0]))/m; need=(4.6 if 'r' in(kind,) or n2=='RC' else 2.6)
                            if abs(c_)<need: side=-math.copysign(need-abs(c_),c_) if abs(need-abs(c_))>abs(side) else side; log.append(f'{n} round {n2} {side:.1f}')
                for f in range(b,b+w):
                    k=ss((f-b+1)/(w+1)); x=d[f]; nx,nz=((v[2]-u[2])/m*-1,(v[0]-u[0])/m) if m>.1 else(0,0); bx,bz=nx*side*math.sin(math.pi*k),nz*side*math.sin(math.pi*k)
                    if kind=='a':
                        if n not in x['act']: continue
                        p=copy.deepcopy(person(pa['act'][n],x['act'][n],k))
                        if m>3.2 and 'ice' not in (p.get('o') or {}):
                            g=bump(k); ang=wr(math.atan2(v[0]-u[0],v[2]-u[2])-fwd(p)); rot(p,ang*min(1,g)*(1 if abs(ang)<2.4 else .0)); legs(p,f*.6,min(.75,m/w*1.6)*g)
                        shper(p,bx,bz); x['act'][n]=p
                    elif kind=='r':
                        if x.get('rc'):
                            x['rc']=copy.deepcopy(mix(pa['rc'],x['rc'],k)); shrc(x['rc'],bx,bz)
                            if m>1.5: k0=ss((f-b)/(w+1)); w0=x['rc'].get('walk') or [0,0]; x['rc']['walk']=[round(w0[0]+m*k*.92,3),round(max(w0[1],min(.9,m*(k-k0)*3)),3)]
                    elif n in x['prop']: x['prop'][n]=mix(pa['prop'][n],x['prop'][n],k)
                continue
            # one side only: change it where nobody looks
            bs=None
            for t in range(b-h1+1,b+h2):
                see=bool(u and inview(N[t-1],u,RAD[kind]))+bool(v and inview(N[t],v,RAD[kind])); q_=see*10+abs(t-b)*.02
                if bs is None or q_<bs[0]: bs=(q_,t,see)
            _,t,see=bs; g='act' if kind=='a' else 'prop'
            for f in range(b,t):
                if kind=='r': 
                    if u: d[f]['rc']=copy.deepcopy(pa['rc'])
                    else: d[f].pop('rc',None)
                elif u: d[f][g][n]=copy.deepcopy(pa[g][n])
                else: d[f][g].pop(n,None)
            for f in range(t,b):
                if kind=='r':
                    if v: d[f]['rc']=copy.deepcopy(pb['rc'])
                    else: d[f].pop('rc',None)
                elif v: d[f][g][n]=copy.deepcopy(pb[g][n])
                else: d[f][g].pop(n,None)
            if see: log.append(f"{n}{'' if u else '+'}{'' if v else '-'}")
    if pa['place'][2]!=pb['place'][2]:
        w=min(16,lb//2)
        for f in range(b,b+w): d[f]['place']=d[f]['place'][:2]+[mix(pa['place'][2],d[f]['place'][2],ss((f-b+1)/(w+1)))]+d[f]['place'][3:]
    sa,sb=pa.get('stream') or {},pb.get('stream') or {}
    if set(sa)^set(sb): log.append('stream '+str(sorted(set(sa)^set(sb))))
    cs=[A_(cb(N[f])) for f in range(b-h1,b+h2)]; mv=max(np.linalg.norm(p[:3]-q[:3]) for p,q in zip(cs,cs[1:])); an=max(math.degrees(math.acos(max(-1,min(1,float(p.reshape(4,3)[1:,2]@q.reshape(4,3)[1:,2]))))) for p,q in zip(cs,cs[1:]))
    rep.append((b,sa_,sb_,h1,h2,'cam',round(float(mv),1),'deg',round(an,1),'walk',round(big,2),log))
# one soft camera: light smoothing over each take
runs=[];s=0
for i in range(1,len(d)+1):
    if i==len(d) or d[i]['place'][:2]!=d[i-1]['place'][:2] or (d[i-1]['sub'],d[i]['sub']) in TIMECUT: runs.append((s,i)); s=i
CF=[A_(cb(q)) for q in N]; FV=[math.log(math.tan(math.radians(q['fov']/2))) for q in N]
PP=[q['T'] for q in N]
for a,b in runs:
    C=np.array([c[:3] for c in CF[a:b]]); Z=np.array([c.reshape(4,3)[1:].reshape(3,3)[:,2] for c in CF[a:b]]); F_=np.array(FV[a:b]); n=b-a
    X=np.concatenate([C,Z,F_[:,None]],1); an=np.r_[0,np.degrees(np.arccos(np.clip((Z[1:]*Z[:-1]).sum(1),-1,1)))]
    pad=24; XP=np.r_[2*X[:1]-X[1:pad+1][::-1],X,2*X[-1:]-X[-pad-1:-1][::-1]] if n>pad+1 else None
    if XP is None: continue
    def G(sg): w=np.exp(-.5*(np.arange(-pad,pad+1)/sg)**2); w/=w.sum(); return np.stack([np.convolve(XP[:,j],w,'valid') for j in range(7)],1)
    S1,S2=G(2.5),G(8); hot=np.convolve((an>6.5).astype(float),np.ones(25),'same')>0; w=np.convolve(np.r_[np.zeros(12),hot.astype(float),np.zeros(12)],np.ones(25)/25,'valid')[:n] if hot.any() else np.zeros(n)
    Y=S1*(1-w[:,None])+S2*w[:,None]
    for i in range(n):
        c=Y[i]; z=nrm(c[3:6]); r0=CF[a+i].reshape(4,3)[1:].reshape(3,3); roll=math.atan2(r0[1,0],r0[1,1]); x_=nrm(np.cross([0,1,0],z)); y_=np.cross(z,x_); q=N[a+i]; L=max(5,float(np.linalg.norm(q['T']-c[:3])))
        N[a+i]=dict(T=c[:3]-z*L,yaw=math.atan2(z[0],z[2]),el=math.asin(z[1]),L=L,fov=math.degrees(2*math.atan(math.exp(c[6]))),roll=roll)
N=[street(q,x) for q,x in zip(N,d)]
for x in d:
    if x['shot'] in(20,21):
        for c,(n,h) in CONE.items():
            if c in x['prop'] and n in x['act']: p=x['act'][n][h][2]; x['prop'][c][0][:3]=[round(p[0],3),round(p[1]+.55,3),round(p[2]-.12,3)]
            else: x['prop'].pop(c,None)
for x,q in zip(d,N): x['cam']['cf']=cb(q); x['cam']['fov']=round(q['fov'],3); x['cam']['P']=[round(float(v),3) for v in q['T']]; x['cam']['C']=x['cam']['cf'][:3]
json.dump(d+rest,open(dst,'w'))
for r in rep: print(*r)
