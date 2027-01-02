"""Motion in imzuppo's style, as data for every picture (30 per second).
Lengths are in HERO HEIGHTS (H). Multiply by the hero's height in studs (ours 5.6) for Studio.
y is the height of the object's LOWEST point above the floor. Needs numpy only."""
import numpy as np
FPS=30
G=6.5          # measured: 6.3 to 6.8 H per second^2 (cliff jump, WINGS or GILLS 4.04-4.67 s). Ours: 36 studs/s^2, NOT Roblox's 196.2
BOUNCE=.37     # speed kept after the first landing of a body (train throw, read by eye)
def T(sec): return np.arange(int(round(sec*FPS))+1)/FPS
def fall_time(h): return (2*h/G)**.5

def throw(p0,v0,sec,floor=0.,e=BOUNCE,slide=.55,spin=3.,tuck=True):
    """Body or prop thrown from p0=(x,y,z) at v0. Returns pos[n,3], turn[n] in full turns, hits[list of pictures].
    Falls by real gravity, bounces lower each time, skids, then rests. spin = turns/s in the air."""
    sub=20; dt=1/FPS/sub; p=np.array(p0,float); v=np.array(v0,float); w=spin; a=0.; rest=False
    P=[p.copy()]; A=[a]; hits=[]
    for f in range(int(round(sec*FPS))):
        for _ in range(sub):
            if not rest:
                v[1]-=G*dt; p+=v*dt+np.array([0,.5*G*dt*dt,0])
                if p[1]<=floor and v[1]<0:
                    p[1]=floor; hits.append((f+1,round(-v[1],2))); v[1]*=-e; v[0]*=slide; v[2]*=slide; w*=slide
                    if v[1]<.35: v[1]=0; rest=True
            else:
                k=np.hypot(v[0],v[2]); dv=.35*G*dt
                if k>dv: v[0]-=v[0]/k*dv; v[2]-=v[2]/k*dv
                else: v[:]=0
                p+=v*dt; w=np.hypot(v[0],v[2])/(np.pi*.45) if tuck else 0
            a+=w*dt
        P.append(p.copy()); A.append(a)
    return np.array(P),np.array(A),hits

def sink(h,sec,density=1.6,size=.3,wave=.03):
    """Thing dropped from h above still water, y=0 is the surface, y = middle of the thing. density against water: 1.6 stone, .5 wood.
    GUESS from physics (his sinking was not measurable): air fall, hard slowing in the water, then slow sinking or bobbing."""
    sub=40; dt=1/FPS/sub; y=h; v=0.; out=[y]; splash=None
    for f in range(int(round(sec*FPS))):
        for k in range(sub):
            t=f/FPS+k*dt; s=wave*np.sin(2*np.pi*.45*t) if splash is not None else 0.
            under=np.clip((s-(y-size/2))/size,0,1)
            if under>0 and splash is None: splash=f+1
            a=-G+G*under/density-under*(1.2/size/density)*v*abs(v)-under*2.2*v/density
            v+=a*dt; y+=v*dt
        out.append(y)
    return np.array(out),splash

def follow(drive,hz=1.9,damp=.28,gain=1.):
    """Hair, braid, string, lamp, ear: comes LATE and swings out. drive = angle or place of the thing it hangs on, per picture."""
    d=np.asarray(drive,float); w=2*np.pi*hz; x=d[0].copy(); v=np.zeros_like(x); o=[x.copy()]; sub=12; dt=1/FPS/sub
    for i in range(1,len(d)):
        for k in range(sub):
            tgt=d[i-1]+(d[i]-d[i-1])*(k+1)/sub; v=v+(w*w*(tgt-x)-2*damp*w*v)*dt; x=x+v*dt
        o.append(np.array(x).copy())
    return d+gain*(np.array(o)-d)

def key(t,a,b,t0,dur,over=.06):
    """Move from a to b: small wind-up, fast middle, a little too far, settle. dur .2 to .4 s."""
    u=np.clip((np.asarray(t)-t0)/dur,0,1); s=u*u*(3-2*u); wind=-.05*np.sin(np.pi*np.clip(u/.25,0,1))
    late=np.clip(np.asarray(t)-t0-dur,0,None); ring=over*np.sin(2*np.pi*3.2*late)*np.exp(-9*late)
    return a+(b-a)*(s+wind+ring)

def stomp(t,t0,high=.28):
    """Foot height. Measured: 0.40 s up, 0.13 s down (mom stomps, Whatever You Bury 40.2-40.73 s)."""
    t=np.asarray(t)-t0; up=np.clip(t/.40,0,1); y=high*np.sin(up*np.pi/2)**1.5; dn=np.clip((t-.40)/.13,0,1); return np.where(t<0,0,y*(1-dn**2))
def shake(t,t0,size=.012,hz=9): # picture shake after a heavy hit, gone in about 0.25 s
    d=np.clip(np.asarray(t)-t0,0,None); return np.where(np.asarray(t)<t0,0,size*np.sin(2*np.pi*hz*d)*np.exp(-12*d))
def scream(t,side=.04,up=.015):
    """Whole head while screaming. Measured: 5 swings a second, side +-4 % of picture width, up +-1.5 % of its height."""
    t=np.asarray(t); return side*np.sin(2*np.pi*5*t),up*np.sin(2*np.pi*5*t+1.1)
def blink(t,t0): # 1 open, 0 shut. Measured: half, shut, half in about 0.2 to 0.27 s
    return np.interp(np.asarray(t)-t0,[0,.07,.13,.20,.27],[1,.45,0,.45,1])
def flutter(n,sec,h,seed=1,slow=.45):
    """Petals, leaves, paper: slow fall with a side swing, every one different. Returns [n,pictures,3]."""
    r=np.random.default_rng(seed); t=T(sec); o=[]
    for _ in range(n):
        vt=slow*r.uniform(.7,1.3); f=r.uniform(.6,1.3); p=r.uniform(0,6.28); tau=vt/G; y=h*r.uniform(.8,1.2)-vt*(t-tau*(1-np.exp(-t/tau)))
        y=np.maximum(y,0); air=(y>0)*1.; side=np.cumsum(air*np.cos(2*np.pi*f*t+p))*.35/FPS; o.append(np.stack([side+r.uniform(-.5,.5),y,np.cumsum(air*np.sin(2*np.pi*f*t+p))*.25/FPS+r.uniform(-.5,.5)],1))
    return np.array(o)
def walk(t,step=.43,speed=None,leg=.36):
    """Calm walk. Measured: whole left+right cycle about 0.87 s. Returns hip swing L,R in degrees, knee L,R, body drop in H."""
    ph=np.pi*np.asarray(t)/step; L=28*np.sin(ph); R=-L; kL=8+42*np.clip(np.cos(ph),0,1)**1.3; kR=8+42*np.clip(-np.cos(ph),0,1)**1.3
    return L,R,kL,kR,-.012*np.abs(np.sin(ph))
