# (*17*) Wrathmoor: storm cloud giant as meshes. Unit: head half width = 1. x right, y up, z to the viewer.
# Two layers: OUT = violet cloud lumps, IN = glowing body that shows only in the cracks. Vertex value h (0 crevice .. 1 top) and c (0 .. 1 near a crack) become texture places.
import numpy as np, sys
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
rng=np.random.default_rng(7)
def cells(s,box=6.5):
    n=int(2*box/s)+2; g=np.stack(np.meshgrid(*[np.arange(n)]*3,indexing='ij'),-1).reshape(-1,3)
    return cKDTree((g+rng.random(g.shape)*.95)*s-box)
K={s:cells(s) for s in (.62,.34,.17,.085)}; KC=cells(1.05); KF=cells(.5); LOW=rng.random((14,14,14))
from scipy.ndimage import map_coordinates
def low(p): return map_coordinates(LOW,((p+6.5)/13*12).T,order=3,mode='nearest')
def puff(p,s): d=K[s].query(p,workers=-1)[0]/s; return np.sqrt(np.clip(1-(d/.98)**2,0,1))
def cap(p,a,b,r1,r2):
    a,b=np.array(a,float),np.array(b,float); ab=b-a; t=np.clip(((p-a)@ab)/(ab@ab),0,1); return np.linalg.norm(p-a-t[:,None]*ab,axis=1)-(r1+(r2-r1)*t)
def ell(p,c,r): q=(p-np.array(c))/np.array(r); k=np.linalg.norm(q,axis=1); return (k-1)*min(r)*(.5+.5*np.clip(k,0,2)) if False else (k-1)*(np.prod(r)**(1/3))
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def warp(p,amt=.10): return p+amt*np.stack([low(p*1.9+o)-.5 for o in (0.,1.7,-2.3)],1)*2
def crack(p):
    q=warp(warp(p,.30),.0)+.055*np.stack([low(p*5.3+o)-.5 for o in (.4,2.1,-1.3)],1)*2
    d=KC.query(q,k=2,workers=-1)[0]; e=(d[:,1]-d[:,0])/1.05; w=.35+.8*np.clip(low(p*2.6+.9),0,1); return np.exp(-(e/(.055*w))**2),np.exp(-(e/(.22*w))**2)
def crackmask(p,cr):
    face=np.clip(1.45-np.abs(p[:,0])/.8,0,1)*np.clip((p[:,2]-.10)*3,0,1) if cr==.9 else 0.   # .9 = head
    return np.clip((low(p*.9+1.1)*.6+low(p*2.1-.7)*.4-.40-.55*face)*6.,0,1)*cr   # where the glow may be seen
class Puffs:
    """cloud lumps = balls that sit on the surface, smaller balls on the bigger ones"""
    def __init__(s,base,lo,hi,sizes,step):
        s.base=base; s.lv=[]; r=np.random.default_rng(5)
        for R in sizes:
            st=max(step,R*.32); lo_,hi_=np.array(lo,float),np.array(hi,float); n=np.ceil((hi_-lo_)/st).astype(int)+1
            P=np.stack(np.meshgrid(*[lo_[i]+np.arange(n[i])*st for i in range(3)],indexing='ij'),-1).reshape(-1,3); v,_,_,_=marching_cubes(s.d(P).reshape(n),0,spacing=(st,)*3); v=v+lo_
            v=v[r.permutation(len(v))]; tr=cKDTree(v); alive=np.ones(len(v),bool); C=[]; q=tr.query_ball_point(v,R*.86,workers=-1)
            for i in range(len(v)):
                if alive[i]: C.append(i); alive[q[i]]=False
            c=v[C]; s.lv.append((cKDTree(c),R*r.uniform(.68,1.12,len(c)),R))
    def d(s,p,parts=False,m=None,depth=0.):
        d=s.base(p); H=np.zeros(len(p)); V=np.zeros(len(p))
        m=None
        for q,(tr,rad,R) in enumerate(s.lv):
            k=d<R*1.7
            if not k.any(): continue
            dd,i=tr.query(p[k],k=min(8,tr.n),workers=-1); rr=rad[i]*(1 if m is None else (1-.20*m[k][:,None] if q==0 else 1-.95*V[k][:,None])); e=(dd-rr).min(1); u=np.sort(dd/rr,1);
            if q==0 and m is not None: V=np.zeros(len(p)); V[k]=np.clip(1.25-(u[:,1]-u[:,0])/.20,0,1)*np.clip(m[k]*1.5,0,1)
            H[k]+=np.clip((u[:,1]-u[:,0])*1.3,0,1)*(R/s.lv[0][2])
            o=d.copy(); o[k]=smin(d[k],e,R*.07); d=o
        return (d,H) if parts else d
def skin(p,base,pf,cr,depth):
    m=crackmask(p,cr); a,b=crack(p); d,H=pf.d(p,True,None,depth); H=np.clip(H/1.6,0,1); return d+a*m*pf.lv[0][2]*1.15+b*m*pf.lv[0][2]*.22,H,np.clip(m*(b*(1.05-.55*H)+a*.6),0,1)
def mesh(f,lo,hi,step,name):
    lo,hi=np.array(lo,float),np.array(hi,float); n=np.ceil((hi-lo)/step).astype(int)+1
    ax=[lo[i]+np.arange(n[i])*step for i in range(3)]; P=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3)
    V=f(P,None).reshape(n)
    near=None
    v,t,_,_=marching_cubes(V,0,spacing=(step,)*3); v=v+lo
    return v,t
def vn(v,t):
    f=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); n=np.zeros_like(v)
    for i in range(3): np.add.at(n,t[:,i],f)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
def adj(n,t):
    from scipy.sparse import csr_matrix,diags
    i=np.concatenate([t[:,0],t[:,1],t[:,2],t[:,1],t[:,2],t[:,0]]); j=np.concatenate([t[:,1],t[:,2],t[:,0],t[:,0],t[:,1],t[:,2]]); A=csr_matrix((np.ones(len(i)),(i,j)),(n,n)); A.data[:]=1; return diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
def smooth(v,t,k):  # Taubin: softer creases, same size
    A=adj(len(v),t)
    for _ in range(k): v=v+.5*(A@v-v); v=v-.52*(A@v-v)
    return v
def build(name,base,lo,hi,step,target,sizes,cr,depth,post=None):
    depth=sizes[0]*GLOW
    from fast_simplification import simplify
    pf=Puffs(base,lo,hi,sizes,step)
    def F(P,_=None):
        b=base(P); o=b.copy(); k=(b<max(sizes)*1.9)&(b>-.35); o[k]=skin(P[k],base,pf,cr,depth)[0]
        return post(P,o,0) if post else o
    v,t=mesh(F,lo,hi,step,name)
    big=name in('torso','uarm','farm')
    if big: v=smooth(v,t,3)
    if len(t)>target: v,t=simplify(v.astype('f4'),t.astype('i4'),target_count=target)
    v=v.astype(float); _,h,c=skin(v,base,pf,cr,depth); e=step*.6
    def nor(G,v): n=np.stack([G(v+np.eye(3)[i]*e,None)-G(v-np.eye(3)[i]*e,None) for i in range(3)],1); return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
    n=vn(v,t)
    if big:
        A=adj(len(v),t)
        for _ in range(1): n=n*.6+.4*(A@n); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
    def I(P,_=None):
        o=base(P)-sizes[0]*(.55+.3*crackmask(P,cr))+sizes[0]*1.2*(1-np.clip(crackmask(P,cr)*3,0,1))
        return post(P,o,1) if post else o
    vi,ti=mesh(I,lo,hi,step*1.8,name); T=9000 if name[:4]=='head' else 3500
    if len(ti)>T: vi,ti=simplify(vi.astype('f4'),ti.astype('i4'),target_count=T)
    vi=vi.astype(float); d=KF.query(warp(vi,.15),k=2,workers=-1)[0]; vein=np.exp(-(((d[:,1]-d[:,0])/.5)/.16)**2)
    np.savez_compressed(OUT+name+'.npz',p=v.astype('f4'),n=n.astype('f4'),t=t.astype('i4'),h=h.astype('f4'),c=c.astype('f4'),ip=vi.astype('f4'),i_n=vn(vi,ti).astype('f4'),it=ti.astype('i4'),ih=low(vi*2.3).astype('f4'),iv=vein.astype('f4'))
    print(name,len(t),len(ti),flush=True)
GLOW=.56
OUT=sys.argv[1]+'/' if len(sys.argv)>1 else 'mesh/'
S=-1  # everything is made for the left side of the picture; the right side is mirrored
# joints
SH=(-1.95,.80,-.75); EL=(-3.05,-.55,-.15); WR=(-3.0,-1.55,.75)
def torso(p):
    d=ell(p,(0,.05,-2.2),(2.0,1.15,1.05)); d=smin(d,np.minimum(np.linalg.norm(p-(-1.3,1.02,-1.2),axis=1),np.linalg.norm(p-(1.3,1.02,-1.2),axis=1))-.62,.5); return smin(d,ell(p,(0,-.80,-1.55),(1.0,.55,.65)),.4)
def uarm(p): return smin(np.linalg.norm(p-SH,axis=1)-.72,cap(p,SH,EL,.62,.50),.3)
def farm(p): return cap(p,EL,WR,.52,.42)
def palm(p): return smin(ell(p,(-3.0,-1.78,1.08),(.66,.33,.52)),cap(p,WR,(-3.0,-1.75,.95),.42,.36),.2)
FIN=[((-3.52,-1.72,.98),(-3.98,-1.72,1.28),(-4.18,-2.02,1.52),(-4.22,-2.24,1.62)),((-3.38,-1.72,1.35),(-3.62,-1.62,1.86),(-3.70,-1.98,2.18),(-3.72,-2.24,2.28)),((-3.0,-1.70,1.45),(-3.02,-1.55,2.02),(-3.02,-1.95,2.38),(-3.02,-2.24,2.48)),((-2.62,-1.72,1.35),(-2.38,-1.62,1.86),(-2.28,-1.98,2.18),(-2.26,-2.24,2.28)),((-2.48,-1.76,1.0),(-2.02,-1.74,1.28),(-1.82,-2.02,1.52),(-1.78,-2.24,1.62))]
def head(o,kind=0):
    """o = mouth 0 closed .. 1 scream; heavy brow, deep eye sockets, muzzle, rolled lips of cloud, real mouth cave"""
    my=-.30-.20*o; mh=.03+.42*o; mw=.60+.02*o; dj=.42*o
    def Q(p):   # mouth shape: wider at the bottom, corners pulled down (angry) or up (kind)
        y=p[:,1]-my-kind*(.42*p[:,0]**2-.06)+(1-kind)*(.16*p[:,0]**2); w=mw*(1-.13*np.clip(y/max(mh,.1),-1,1)*(1-kind)); return np.abs(p[:,0]/w),np.abs(y/mh)
    def base(p):
        ax=np.abs(p[:,0]); q=np.stack([ax,p[:,1],p[:,2]],1)
        d=ell(p,(0,.22,-.10),(.92,.74,.76)); d=smin(d,ell(p,(0,-.42-dj,.08),(.90,.42,.72)),.30)                   # skull, jaw
        d=smin(d,cap(q,(.76,.02,.02),(.74,-.42-dj,.12),.27,.30),.22)                                            # jaw muscle
        d=smin(d,cap(q,(.80,.60+.04*(1-kind),.40),(.12,.37+.14*kind,.86),.17,.15),.09)                         # brow
        d=smin(d,ell(p,(0,.42+.1*kind,.80),(.20,.12,.14)),.10)                                                  # frown between the brows
        d=smin(d,cap(p,(0,.30,.80),(0,.10,.99),.10,.13),.08); d=smin(d,cap(q,(.05,.08,.98),(.15,.06,.90),.09,.07),.06) # nose
        d=smin(d,ell(q,(.55,.05,.62),(.25,.15,.20)),.10)                                                        # cheeks
        d=smin(d,cap(q,(.16,.10,.88),(.70,-.22-.25*o,.66),.085,.10),.07)                                        # fold from nose to mouth corner
        a,b=Q(p); k=(a**3.2+b**3.2)**(1/3.2); lip=np.abs(k-1.16)*min(mw,mh+.18); zz=p[:,2]-.80+.42*p[:,0]**2+.05*np.clip(p[:,1]-my,-1,1)
        low_=1+.35*np.clip((my-p[:,1])/max(mh,.1),0,1); d=smin(d,np.sqrt(lip**2+zz**2)-.105*low_,.09)           # lips
        d=smin(d,ell(p,(0,-.62-2*mh*.52-.0*o,.60),(.42,.17,.24)),.12) if o>.05 else d                          # chin
        for s in(-1,1): d=np.maximum(d,-(np.sqrt(((p[:,0]-s*.42)/.30)**2+((p[:,1]-.235-s*(p[:,0]-s*.42)*.34*(1-kind))/(.12+.07*kind))**2+((p[:,2]-1.0)/.22)**2)-1)*.12)  # socket
        return d
    def post(p,d,layer):
        a,b=Q(p); k=(a**3.2+b**3.2)**(1/3.2); off=0. if layer==0 else np.where(p[:,2]>.50-.42*p[:,0]**2,-.10,.05); deep=(-.75,-.12)[layer]
        m=np.maximum((k-1)*min(mw,mh)*.9+off,deep-p[:,2]+.25*np.minimum(k,1)**2*layer); d=np.maximum(d,-m)
        if layer==0:
            for s in(-1,1): d=np.maximum(d,-(np.sqrt(((p[:,0]-s*.42)/(.285))**2+((p[:,1]-.235-s*(p[:,0]-s*.42)*.42*(1-kind))/(.088+.09*kind))**2+((p[:,2]-1.10)/.30)**2)-1)*.10)
        if layer==1:
            for s in(-1,1): d=np.maximum(d,-(np.sqrt(((p[:,0]-s*.42)/.36)**2+((p[:,1]-.235-s*(p[:,0]-s*.42)*.34*(1-kind))/(.18+.07*kind))**2+((p[:,2]-1.0)/.36)**2)-1)*.12)
        return d
    return base,post
if __name__=='__main__':
    from multiprocessing import Pool
    J=[('torso',torso,(-3.1,-2.1,-4.2),(3.1,2.6,.9),.032,95000,(.34,.18,.10),1.,.06,None),('uarm',uarm,(-4.2,-1.8,-2.2),(-.7,2.3,1.1),.030,36000,(.30,.165,.09),1.,.06,None),
       ('farm',farm,(-4.2,-2.6,-1.3),(-1.9,.6,1.8),.028,34000,(.25,.145,.075),1.,.05,None),('palm',palm,(-4.1,-2.6,.1),(-1.9,-1.,2.),.022,18000,(.16,.085),.8,.03,None)]
    for i,q in enumerate(FIN):
        for k in range(3):
            r=(.165,.17,.155,.145) if i not in(0,4) else (.15,.15,.135,.125)
            f=(lambda p,a=q[k],b=q[k+1],r1=r[k],r2=r[k+1]: cap(p,a,b,r1,r2)); lo=np.minimum(q[k],q[k+1])-.4; hi=np.maximum(q[k],q[k+1])+.4
            J.append((f'f{i}{k}',f,lo,hi,.017,4500,(.10,.05),.8,.018,None))
    for i in range(6): b,po=head(i/5); J.append((f'head{i}',b,(-1.6,-1.9,-1.3),(1.6,1.5,1.4),.020,56000,(.13,.065),.9,.03,po))
    for i in (0,1,2): b,po=head(i/5,1); J.append((f'kind{i}',b,(-1.6,-1.9,-1.3),(1.6,1.5,1.4),.020,56000,(.13,.065),.9,.03,po))
    want=sys.argv[2].split(',') if len(sys.argv)>2 else None
    import os
    pid=[]
    J=[j for j in J if not want or j[0] in want]
    for w in range(4):
        r=os.fork()
        if r==0:
            for j in J[w::4]: build(*j)
            os._exit(0)
        pid.append(r)
    for r in pid: assert os.waitpid(r,0)[1]==0
