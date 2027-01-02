"""Real wind: hanging cloth, hair, flags, birds. Data for every picture (30 per second). STUDS here, not hero heights.
Y up, same axes as the film data. numpy only. Same input gives the same film every time."""
import numpy as np
FPS=30; G=36.  # studs/s^2, same real gravity as everything else

def wind(t,p,speed=10.5,direction=(.55,0,-1.),seed=3):
    """One wind for the WHOLE place: cloth, hair, flags, grass and trees all ask this, so gusts arrive one after the other.
    t seconds, p [...,3] studs. Returns [...,3] studs/s. Calm moments and gusts, never one even sine."""
    r=np.random.default_rng(seed); d=np.array(direction,float); d/=np.linalg.norm(d); s=np.cross((0,1,0),d); p=np.asarray(p,float); a=p@d; b=p@s; h=p[...,1]
    def n(k0,k1,f0,f1,k=5):  # sum of waves that travel with the wind
        o=0.
        for _ in range(k): f=r.uniform(f0,f1); o=o+np.sin(2*np.pi*(f*t-a*f/max(speed,1e-3))+b*r.uniform(k0,k1)+r.uniform(0,6.28))
        return o/k**.5
    gust=np.clip(.68+.42*n(.02,.08,.15,.55),.22,1.8); fast=n(.2,.7,.9,2.3)
    return speed*((gust+.30*fast*gust)[...,None]*d+(.34*gust*n(.1,.5,.3,1.2))[...,None]*s+(.16*gust*n(.1,.5,.5,1.6))[...,None]*np.array((0,1.,0)))

def rope(t,p,A,B,sag=.3,sway=.14,speed=10.5,direction=(.55,0,-1.),seed=3):
    """Washing line or flag cord from A to B: how far the point p on the straight line is moved (hangs down in the middle, swings in the same wind)."""
    A=np.array(A,float); B=np.array(B,float); p=np.asarray(p,float); u=np.clip(((p-A)@(B-A))/((B-A)@(B-A)),0,1); f=4*u*(1-u); w=wind(t,A+(B-A)*.5,speed,direction,seed)
    late=wind(t-.25,A+(B-A)*.5,speed,direction,seed); s=np.cross(B-A,(0,1.,0)); s/=np.linalg.norm(s); q=sway*((.5*w+.5*late)@s)/7.
    return f[...,None]*(np.array((0,-sag,0))+s*q+np.array((0,1.,0))*.35*abs(q))

def cloth(top_left,top_right,height,sec,t0=0.,nx=11,ny=13,pins=None,weight=1.,wall=None,speed=10.5,direction=(.55,0,-1.),seed=3,warm=2.5,taper=1.,line=None):
    """Towel, sheet, flag cord cloth: hangs from its top edge. pins = columns held by pegs (default: both ends and middle).
    weight 1 = towel, .5 = thin sheet, 2 = heavy wet. wall=(point,normal): it may not go behind this plane (fence).
    taper = width at the bottom against the top: 1 towel, .08 three-cornered flag. line=(A,B) or (A,B,sag,sway): the pegs sit on this rope and swing with it.
    Returns P[pictures,ny,nx,3] world points, N same shape = normals. Row 0 = top."""
    L=np.array(top_left,float); R=np.array(top_right,float); u=np.linspace(0,1,nx); v=np.linspace(0,1,ny); W=np.linalg.norm(R-L)
    pins=[0,nx//2,nx-1] if pins is None else pins; X=L+(R-L)*u[None,:,None]-np.array((0,height,0))*v[:,None,None]
    mid=(L+R)/2; X=mid*np.array((1,0,1))+(X-mid*np.array((1,0,1)))*np.array((0,1,0))+((X-mid)*np.array((1,0,1)))*(1-(1-taper)*v)[:,None,None]
    rest=X.copy()
    for c in range(nx):  # between the pegs the top edge sags a little
        q=sorted(pins); i=max([k for k in q if k<=c],default=q[0]); j=min([k for k in q if k>=c],default=q[-1])
        if j>i: X[:,c,1]-=.05*W/len(q)*4*(c-i)*(j-c)/(j-i)**2
    top=X[0].copy(); sub=16; dt=1/FPS/sub; O=X.copy(); ax,ay=W/(nx-1)*1.004,height/(ny-1)
    links=[((slice(None),slice(0,-1)),(slice(None),slice(1,None)),ax),((slice(0,-1),slice(None)),(slice(1,None),slice(None)),ay)]
    links+=[((slice(0,-1),slice(0,-1)),(slice(1,None),slice(1,None)),0),((slice(0,-1),slice(1,None)),(slice(1,None),slice(0,-1)),0)]
    bend=[((slice(None),slice(0,-2)),(slice(None),slice(2,None)),.05),((slice(0,-2),slice(None)),(slice(2,None),slice(None)),.05)]
    ln=lambda A,B:np.linalg.norm(rest[B]-rest[A],axis=-1,keepdims=True); links=[(A,B,ln(A,B)*1.003) for A,B,_ in links]; bend=[(A,B,ln(A,B),k) for A,B,k in bend]
    hold=(lambda t:top) if line is None else (lambda t:top+rope(t,top,*line,speed=speed,direction=direction,seed=seed))
    if line is not None: X+=rope(t0-warm,top,*line,speed=speed,direction=direction,seed=seed)[None]; O=X.copy()
    def normal(X): a=np.gradient(X,axis=1); b=np.gradient(X,axis=0); n=np.cross(a,b); return n/np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-9)
    def fix(X,A,B,l,k):  # odd and even links one after the other, so that it stays stable. Links of 2 steps use 4 groups
        xa,xb=X[A],X[B]; step=max(X.shape[0]-xa.shape[0],X.shape[1]-xa.shape[1]); axis=0 if xa.shape[0]!=X.shape[0] else 1
        for o in range(2*step):
            if (o//step)>1: break
            sl=[slice(None)]*2; idx=np.arange(xa.shape[axis]); idx=idx[(idx//step)%2==o//step]
            if step==2: idx=idx[idx%2==o%2]
            if len(idx)==0: continue
            sl[axis]=idx; sl=tuple(sl); a=xa[sl]; b=xb[sl]; d=b-a; n=np.linalg.norm(d,axis=-1,keepdims=True); c=d*(n-l[sl])/np.maximum(n,1e-9)*.5*k; xa[sl]=a+c; xb[sl]=b-c
    F=int(round(sec*FPS)); out=[]; nor=[]
    for f in range(-int(warm*FPS),F+1):
        if f>=0: out.append(X.copy()); nor.append(normal(X))
        t=t0+f/FPS; w=wind(t,X,speed,direction,seed)
        for q_ in range(sub):
            top_=hold(t+q_*dt); vel=(X-O)/dt; n=normal(X); rel=w-vel; push=(rel*n).sum(-1,keepdims=True); acc=np.array((0,-G,0))+.62/weight*push*np.abs(push)*n+.25*(rel-push*n)/weight
            N_=X+(X-O)*.9985+acc*dt*dt; O=X; X=N_; X[0,pins]=top_[pins]; X[0,:,1]=np.minimum(X[0,:,1],top_[:,1]+.02)
            for _k in range(5):
                for A,B,l in links: fix(X,A,B,l,1.)
                for A,B,l,k in bend: fix(X,A,B,l,k)
                X[0,pins]=top_[pins]
            if wall is not None: q,m=np.array(wall[0],float),np.array(wall[1],float); m/=np.linalg.norm(m); dpt=((X-q)@m); X+=np.maximum(-dpt,0)[...,None]*m
    return np.array(out),np.array(nor)

def hair(pos,rot,roots,hang,length=.9,hz=2.3,damp=.22,most=26,inward=4,gain=2.,blow=1.1,t0=0.,speed=10.5,direction=(.55,0,-1.),seed=3):
    """Hair (also braids, ears, hood strings) follows EVERY movement of head and body, late, then swings out, plus the wind.
    pos[pictures,3], rot[pictures,3,3] = head in the world (columns = right, up, back). roots[k,3], hang[k,3] = lock root and the way it hangs, both in head space.
    length = stud length of each lock. Returns turn[pictures,k,3] = axis*angle in radians in head space: turn each lock round its root by it.
    most = largest swing in degrees, inward = largest swing toward the head (so that no hair goes into the face or skull)."""
    pos=np.asarray(pos,float)
    if rot is None: rot=pos[:,:3,:3]; pos=pos[:,:3,3]   # pos may be head frames [pictures,4,4]
    rot=np.asarray(rot,float); roots=np.atleast_2d(np.asarray(roots,float)); hang=np.atleast_2d(np.asarray(hang,float)); hang=hang/np.linalg.norm(hang,axis=1,keepdims=True); k=len(roots); length=np.broadcast_to(length,(k,)).astype(float)
    r=np.random.default_rng(seed); w=2*np.pi*hz*r.uniform(.86,1.16,k)[:,None]; tip=roots+hang*length[:,None]
    S=10; n=len(pos); x=(pos[:,None]+np.einsum('fij,kj->fki',rot,tip)); ps=np.concatenate([x[:1]]*3+[x]+[x[-1:]]*3); g=np.array((1,4,6,4,1))/16.  # soft smoothing, else a one-picture jump gives a kick
    xs=sum(g[i]*ps[1+i:n+1+i] for i in range(5)); acc=np.gradient(np.gradient(xs,axis=0),axis=0)*FPS*FPS; acc=np.clip(acc,-160,160); acc=np.concatenate([np.repeat(acc[:1]*0,3,0),acc[:-3]])  # never before the head itself moves
    out=-roots.copy(); out[:,1]=0; nn=np.linalg.norm(out,axis=1,keepdims=True); inn=np.where(nn>.15,out/np.maximum(nn,1e-9),0); inn-=(inn*hang).sum(1,keepdims=True)*hang
    d=np.zeros((k,3)); v=np.zeros((k,3)); T=[]; dt=1/FPS/S; M=np.tan(np.radians(most)); I=np.tan(np.radians(inward))
    for f in range(-45,n):
        i=max(f,0); wd=wind(t0+f/FPS,x[i],speed,direction,seed)*blow; a=(-gain*(acc[i] if f>=0 else 0)+wd*1.7)@rot[i]; a-=(a*hang).sum(1,keepdims=True)*hang
        for _ in range(S): v+=(a-w*w*d-2*damp*w*v)*dt; d+=v*dt
        q=d/length[:,None]; m=np.linalg.norm(q,axis=1,keepdims=True); q=q*np.tanh(m/M)*M/np.maximum(m,1e-9); s=(q*inn).sum(1,keepdims=True); q=q-np.where(s>0,s-I*np.tanh(s/I),0)*inn
        if f>=0: m=np.linalg.norm(q,axis=1,keepdims=True); T.append(np.cross(hang,q/np.maximum(m,1e-9))*np.arctan(m))
    return np.array(T)

def bird(points,sec,flap=3.1,size=1.,seed=1,glide=True,wander=.5):
    """Bird along a CURVED way through points[n,3] (at least 3, never on one line). flap = wing beats a second: gull 3, pigeon 5.5, crow 3.5.
    Returns pos[f,3], rot[f,3,3] (columns = right, up, back; the beak looks along -back), inner[f], outer[f] = wing angles in degrees, up is plus.
    inner = wing at the shoulder, outer = half of the wing at its middle, added to inner: it comes later and folds on the way up."""
    r=np.random.default_rng(seed); P=np.asarray(points,float); n=int(round(sec*FPS))+1; E=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]; m=len(P)-1
    def way(u):
        u=np.clip(u,0,1)*m; i=np.minimum(u.astype(int),m-1); s=(u-i)[:,None]; a,b,c,d=E[i],E[i+1],E[i+2],E[i+3]; return .5*(2*b+(c-a)*s+(2*a-5*b+4*c-d)*s**2+(3*b-a-3*c+d)*s**3)
    U=np.linspace(0,1,600); Q=way(U); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; t=np.arange(n)/FPS
    on=np.ones(n)  # bursts of wing beats, then a short glide
    if glide:
        c=r.integers(4,7)/flap
        while c<sec: g=r.uniform(.45,.9); on[(t>c)&(t<c+g)]=0; c+=g+r.integers(4,8)/flap
    k=np.hanning(9); k/=k.sum(); on=np.convolve(np.pad(on,4,mode='edge'),k,'valid')
    sp=1+.10*(on-.5)+.05*np.sin(2*np.pi*.37*t+r.uniform(0,6)); s=np.r_[0,np.cumsum((sp[1:]+sp[:-1])/2)]; s*=L[-1]/s[-1]; pos=way(np.interp(s,L,U))
    ph=np.cumsum(flap*(1+.06*np.sin(2*np.pi*.5*t+1)))/FPS+r.uniform(); c=ph%1; c=np.where(c<.55,c/.55*.5,.5+(c-.55)/.45*.5)*2*np.pi  # down beat a little longer
    inner=on*(8+36*np.cos(c))+(1-on)*(9+2*np.sin(2*np.pi*.8*t)); outer=on*(-14+30*np.cos(c-1.15))+(1-on)*(-5)
    fw=np.gradient(pos,axis=0)*FPS; side=np.cross(fw,(0,1.,0)); side/=np.maximum(np.linalg.norm(side,axis=1,keepdims=True),1e-9)
    pos=pos+side*(wander*size*.6*np.sin(2*np.pi*.31*t+r.uniform(0,6)))[:,None]; pos[:,1]+=wander*size*.45*np.sin(2*np.pi*.23*t+r.uniform(0,6))-on*.09*size*np.cos(c)-.12*size*np.cumsum(1-on-np.mean(1-on))/FPS
    fw=np.gradient(pos,axis=0)*FPS; k=np.hanning(13); k/=k.sum(); sm=np.stack([np.convolve(np.pad(fw[:,i],6,mode='edge'),k,'valid') for i in range(3)],1); d=sm/np.maximum(np.linalg.norm(sm,axis=1,keepdims=True),1e-9)
    hd=np.unwrap(np.arctan2(sm[:,0],sm[:,2])); bank=np.clip(np.arctan(np.gradient(hd)*FPS*np.linalg.norm(sm,axis=1)/G)*1.3,-.75,.75)  # leans into the curve
    back=-d; right=np.cross((0,1.,0),back); right/=np.maximum(np.linalg.norm(right,axis=1,keepdims=True),1e-9); up=np.cross(back,right); cb,sb=np.cos(bank)[:,None],np.sin(bank)[:,None]
    return pos,np.stack([right*cb+up*sb,up*cb-right*sb,back],2),inner,outer
