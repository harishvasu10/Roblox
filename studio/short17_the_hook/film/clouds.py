# realistic cloud pictures with see-through edges (6 forms, 1024x704), sun from top left. Neutral white/grey: tinted by the light of each scene.
import numpy as np,sys
from numba import njit,prange
from PIL import Image
O=sys.argv[1]; Q=float(sys.argv[2]) if len(sys.argv)>2 else 1; W,H=int(1024*Q),int(704*Q); rng=np.random.default_rng(8); R=rng.random((32,32,32)).astype('f4'); J=rng.random((16,16,16,3)).astype('f4')
@njit(fastmath=True)
def vn(x,y,z):
    x+=320.;y+=320.;z+=320.;i,j,k=int(x),int(y),int(z);f,g,h=x-i,y-j,z-k;f=f*f*(3-2*f);g=g*g*(3-2*g);h=h*h*(3-2*h);a,b,c=i%32,j%32,k%32;A,B,C=(a+1)%32,(b+1)%32,(c+1)%32
    return ((R[a,b,c]*(1-f)+R[A,b,c]*f)*(1-g)+(R[a,B,c]*(1-f)+R[A,B,c]*f)*g)*(1-h)+((R[a,b,C]*(1-f)+R[A,b,C]*f)*(1-g)+(R[a,B,C]*(1-f)+R[A,B,C]*f)*g)*h
@njit(fastmath=True)
def wo(x,y,z):   # distance to the nearest point: round heads like a cauliflower
    x+=160.;y+=160.;z+=160.;i,j,k=int(x),int(y),int(z);b=9.
    for a in(-1,0,1):
        for c in(-1,0,1):
            for e in(-1,0,1):
                p=J[(i+a)%16,(j+c)%16,(k+e)%16]; d=(i+a+p[0]-x)**2+(j+c+p[1]-y)**2+(k+e+p[2]-z)**2
                if d<b: b=d
    return min(1.,b**.5)
@njit(fastmath=True)
def den(P,x,y,z,fine):
    s=0.;m=0.
    for i in range(len(P)):
        d2=((x-P[i,0])**2+((y-P[i,1])*1.08)**2+(z-P[i,2])**2)/(P[i,3]*P[i,3])
        if d2<1.:
            v=1-d2; s+=v*v
            if v>m: m=v
    if m<=0.: return 0.
    b=1-np.exp(-1.15*s)
    wx=x+.05*(vn(x*7,y*7,z*7)-.5); wy=y+.05*(vn(x*7+9,y*7,z*7)-.5)
    e=.50*wo(wx*5.4,wy*5.4,z*5.4)+.34*wo(wx*11.5,wy*11.5,z*11.5)
    if fine: e+=.17*wo(wx*24,wy*24,z*24)+.12*(vn(x*46,y*46,z*46)-.5)+.07*(vn(x*95,y*95,z*95)-.5)
    else: e+=.085
    base=min(1.,max(0.,(y+.50)/.10)); wis=.55+.45*base  # flat torn bottom
    v=b*1.50*wis-e*1.08-.02; return 0. if v<=0 else (1. if v>.24 else v/.24)
@njit(parallel=True,fastmath=True)
def ren(P):
    im=np.zeros((H,W,4),np.float32); L=(-.50,.74,.45); N=110
    for q in prange(H):
        for p in range(W):
            x=(p+.5)/W*2.9-1.45; y=(1-(q+.5)/H)*2.0-.78; T=1.; c=0.; j=R[p%32,q%32,(p//32+q//32)%32]
            for s in range(N):
                z=.72-(s+j)*1.44/N; d=den(P,x,y,z,True)
                if d<=.004: continue
                l=0.; far=0.
                for k in range(1,9):
                    e=.020*k*(1+.42*k); l+=den(P,x+L[0]*e,y+L[1]*e,z+L[2]*e,k<4)*.020*(1.42+.84*k)
                a=1-np.exp(-d*.55); sun=.72*np.exp(-l*9.5)+.28*np.exp(-l*1.7); pw=1-.35*np.exp(-d*2.2-l*9.0); up=min(1.,max(0.,(y+.45)/1.1)); amb=.30+.24*up
                c+=T*a*(amb*.86+.70*sun*pw); T*=1-a
                if T<.008: break
            im[q,p,0]=c/max(1e-4,1-T); im[q,p,3]=1-T
    return im
for n in range(6):
    r=np.random.default_rng(40+n); P=[]; low=n in(1,4)
    c0=r.uniform(-.35,.35)
    for x in np.linspace(-1.0,1.0,15): P.append((x+r.uniform(-.04,.04),-.33+r.uniform(0,.08),r.uniform(-.16,.16),(.27+.11*r.random())*(1.10-.38*abs(x))))
    for x in np.linspace(-.7,.7,8):   # full core, no holes
        t0=(.42 if low else .74)*np.exp(-((x-c0)/.62)**2)+.34*np.exp(-((x+c0*1.6+.25)/.40)**2)
        for y in np.arange(-.25,-.32+t0*.80,.16): P.append((x+r.uniform(-.05,.05),y,r.uniform(-.05,.05),.25))
    for i in range(70 if low else 95):   # heads: one swelling dome with smaller domes at its sides, never a loose ball
        x=c0*.4+r.normal()*.50; top=(.42 if low else .74)*np.exp(-((x-c0)/.62)**2)+.34*np.exp(-((x+c0*1.6+.25)/.40)**2)+.06; k=r.random()**.62; y=-.32+top*k*.86; z=r.uniform(-.30,.30)*(1-.4*k); P.append((x,y,z,(.115+.17*r.random())*(1.18-.42*k)*(1-.25*abs(x))))
    P=np.array([p for p in P if abs(p[0])+p[3]*.8<1.40 and p[1]+p[3]*.8<1.12])
    a=ren(P); v=a[...,0]; al=a[...,3]; yy=np.linspace(0,1,H)[:,None]; xx=np.abs(np.linspace(-1,1,W))[None]; al=al*np.clip((1-yy)/.06,0,1)*np.clip(yy/.03,0,1)*np.clip((1-xx)/.04,0,1)
    from scipy.ndimage import label,maximum
    lb,k=label(al>.02); al=al*(lb==1+np.argmax([(lb==i+1).sum() for i in range(k)]))
    t=np.clip((v-.36)/.60,0,1)[...,None]**1.15; K=np.array([0,.35,.7,1.]); C=np.array([(.50,.57,.70),(.70,.755,.845),(.90,.92,.95),(1.,.995,.98)]); c=np.stack([np.interp(t[...,0],K,C[:,i]) for i in range(3)],-1)
    Image.fromarray((np.dstack([c,al])*255).clip(0,255).astype('u1')).save(f'{O}/cloud{n+1}.png')
