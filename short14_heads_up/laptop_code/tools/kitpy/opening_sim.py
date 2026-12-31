# Camera path of the opening (clips 1-3, frames 0-90) in hero heights H. x right in the picture, y up, z away from the board.
# Checks: hero 25-45 % high and inside the safe box, monster top under the 25 % line, picture speed 110-140 %/s until 1.1 s, soft slowdown.
import numpy as np, json, os
W,Hh=1080,1920
HERO=np.array([[sx*.35,y,4.0+dz] for sx in(-1,1) for y in(0,.95) for dz in(-.3,.3)])
# Grimthumb leans over from behind: tower + arms, 3 H high, front face at z 6.2
GR=np.array([[sx*1.15,y,z] for sx in(-1,1) for y in(.9,3.0) for z in(6.2,7.6)]); EYES=np.array([[0,1.95,6.05]])
rng=np.random.default_rng(1)
ROOM=np.array([[x,y,10] for x in np.linspace(-4,4,9) for y in np.linspace(0,4.2,6)]+[[s*4,y,z] for s in(-1,1) for y in np.linspace(0,4.2,5) for z in np.linspace(1,10,9)]+[[x,.75,z] for x in(-2.5,-1.25,0,1.25,2.5) for z in(2.8,4,5.2,6.4,7.6)]+[[x,0,z] for x in np.linspace(-4,4,9) for z in np.linspace(1,10,9)])
KEYS=json.load(open(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/opening_path.json'))
def prof(t):   # share of the fast travel done at time t: moving at full speed on picture 0, soft slowdown from 0.75 s
    a,b=KEYS['fast_until'],KEYS['slow_from']; v=1.; n=2000; T=np.linspace(0,t,n) if t>0 else np.zeros(n)
    sp=np.where(T<a,1,np.where(T<b,.5+.5*np.cos(np.pi*(T-a)/(b-a)),0)); return np.trapezoid(sp,T)
TOT=prof(10)
def cam(f):
    t=f/30; u=prof(t)/TOT; d=max(0,t-.3)/ (91/30-.3); d=d*d*(3-2*d); A,B,C=(np.array(KEYS[k],float) for k in('start','land','end'))
    p=A+(B-A)*u+(C-B)*d; return p   # az, el, dist, look_x, look_y, look_z, fov
def proj(P,c):
    az,el,D,lx,ly,lz,fov=c; az,el=np.radians(az),np.radians(el); L=np.array([lx,ly,lz])
    pos=L+D*np.array([np.sin(az)*np.cos(el),np.sin(el),-np.cos(az)*np.cos(el)]); f=(L-pos)/D; r=np.cross([0,1,0],f); r/=np.linalg.norm(r); u=np.cross(f,r)
    q=P-pos; z=q@f; s=Hh/2/np.tan(np.radians(fov/2)); return np.c_[W/2+s*(q@r)/z,Hh/2-s*(q@u)/z],z,pos
if __name__=='__main__':
    prev=None;S=[]
    for f in range(0,91):
        c=cam(f);R,z,pos=proj(ROOM,c);h,_,_=proj(HERO,c);g,_,_=proj(GR,c);e,_,_=proj(EYES,c)
        ok=(z>.3)&(R[:,0]>0)&(R[:,0]<W)&(R[:,1]>0)&(R[:,1]<Hh)
        if prev is not None:
            m=ok&prev[1]; v=np.linalg.norm(R[m]-prev[0][m],axis=1)/W*3000; S.append(np.mean(v))
        prev=(R,ok)
        if f in(0,6,12,18,24,30,36,45,60,75,90): print(f"f{f:3d} speed {S[-1] if S else 0:5.0f} %/s | hero high {(h[:,1].max()-h[:,1].min())/Hh*100:3.0f} % x {h[:,0].mean()/W*100:3.0f} % y {h[:,1].min()/Hh*100:3.0f}-{h[:,1].max()/Hh*100:3.0f} | monster top {g[:,1].min()/Hh*100:3.0f} % x {g[:,0].min()/W*100:3.0f}-{g[:,0].max()/W*100:3.0f} eyes y {e[0,1]/Hh*100:3.0f} % | cam {pos.round(2)}")
    S=np.array(S); print('mean speed 0-1.1 s',S[:33].mean().round(),' after 1.6 s',S[48:].mean().round(),' biggest change picture to picture',(np.abs(np.diff(S))/np.maximum(S[:-1],15)).max().round(2))
