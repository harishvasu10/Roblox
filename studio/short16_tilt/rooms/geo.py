import numpy as np, json, os
from math import sin,cos,pi,radians as rad
def T(x=0,y=0,z=0): m=np.eye(4); m[:3,3]=(x,y,z); return m
def Rx(a): m=np.eye(4); c,s=cos(rad(a)),sin(rad(a)); m[1:3,1:3]=[[c,-s],[s,c]]; return m
def Ry(a): m=np.eye(4); c,s=cos(rad(a)),sin(rad(a)); m[0,0]=c;m[0,2]=s;m[2,0]=-s;m[2,2]=c; return m
def Rz(a): m=np.eye(4); c,s=cos(rad(a)),sin(rad(a)); m[0:2,0:2]=[[c,-s],[s,c]]; return m
class Mesh:
    def __init__(s): s.p=[];s.n=[];s.t=[];s.i=[];s.c=0
    def add(s,p,n,t,i,m=None):
        p=np.asarray(p,float).reshape(-1,3); n=np.asarray(n,float).reshape(-1,3); t=np.asarray(t,float).reshape(-1,2); i=np.asarray(i,int).reshape(-1,3)
        if m is not None:
            p=p@m[:3,:3].T+m[:3,3]; N=np.linalg.inv(m[:3,:3]); n=n@N
            if np.linalg.det(m[:3,:3])<0: i=i[:,::-1]
        n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
        s.p.append(p);s.n.append(n);s.t.append(t);s.i.append(i+s.c);s.c+=len(p)
    def arr(s): return [np.concatenate(x) for x in (s.p,s.n,s.t,s.i)]
AX=[(0,1,2),(1,2,0),(2,0,1)]
def box(M,size,m,uv=.125,bev=.05,sw=None,uvoff=(0,0),grain=None):
    """uv = repeats per stud, or sw = (u,v) fixed place in the palette"""
    h=np.array(size,float)/2; b=min(bev,h.min()*.45); P=[];N=[];U=[];I=[]
    def tex(p,ax):
        if sw is not None: return (sw[0]+p[(ax+1)%3]*.002,sw[1]+p[(ax+2)%3]*.002)
        a,c=[(2,1),(0,2),(0,1)][ax]
        if grain is None and size[1]<max(size[0],size[2]) and ax!=1 and False: pass
        u,v=p[a],p[c]
        if grain is not None and c!=grain and a==grain: u,v=v,u
        return (u*uv+uvoff[0],v*uv+uvoff[1])
    fv={}
    for ax in range(3):
        for sg in (1,-1):
            q=[]; o1,o2=(ax+1)%3,(ax+2)%3
            for a,c in ((-1,-1),(1,-1),(1,1),(-1,1)):
                p=np.zeros(3); p[ax]=sg*h[ax]; p[o1]=a*(h[o1]-b); p[o2]=c*(h[o2]-b); n=np.zeros(3); n[ax]=sg; q.append(len(P)); P.append(p);N.append(n);U.append(tex(p,ax)); fv[(ax,sg,a,c)]=q[-1]
            I+= [(q[0],q[1],q[2]),(q[0],q[2],q[3])] if sg>0 else [(q[0],q[2],q[1]),(q[0],q[3],q[2])]
    if b>.004:
        for ax in range(3): # edges along ax: faces o1 and o2
            o1,o2=(ax+1)%3,(ax+2)%3
            for s1 in (1,-1):
                for s2 in (1,-1):
                    a=[]
                    for e in (-1,1):
                        a.append(fv[(o1,s1,s2,e)]) # face o1: its own o1=(o1+1)=o2, o2'=(o1+2)=ax
                        a.append(fv[(o2,s2,e,s1)]) # face o2: +1 = ax, +2 = o1
                    k=len(P); 
                    for idx in a: P.append(P[idx]); 
                    nn=np.zeros(3); nn[o1]=s1; nn[o2]=s2; nn/=np.sqrt(2)
                    for j,idx in enumerate(a): N.append((N[idx]*1.0+nn*.9)); U.append(U[idx])
                    tr=[(k,k+1,k+3),(k,k+3,k+2)]
                    p0,p1,p2=P[k],P[k+1],P[k+3]
                    if np.dot(np.cross(p1-p0,p2-p0),nn)<0: tr=[t[::-1] for t in tr]
                    I+=tr
        for s0 in (1,-1):
            for s1 in (1,-1):
                for s2 in (1,-1):
                    a=[fv[(0,s0,s1,s2)],fv[(1,s1,s2,s0)],fv[(2,s2,s0,s1)]]; k=len(P); nn=np.array([s0,s1,s2])/np.sqrt(3)
                    for idx in a: P.append(P[idx]);N.append(nn);U.append(U[idx])
                    t=(k,k+1,k+2)
                    if np.dot(np.cross(P[k+1]-P[k],P[k+2]-P[k]),nn)<0:t=t[::-1]
                    I.append(t)
    M.add(P,N,U,I,m)
def surf(M,f,nu,nv,m=None,uv=None,sw=None,closeu=False,flip=False):
    """f(u,v)->p, u,v 0..1"""
    G=np.array([[f(i/nu,j/nv) for j in range(nv+1)] for i in range(nu+1)],float)
    du=np.zeros_like(G);dv=np.zeros_like(G); du[1:-1]=G[2:]-G[:-2]; du[0]=G[1]-G[0];du[-1]=G[-1]-G[-2]
    if closeu: du[0]=du[-1]=G[1]-G[-2]
    dv[:,1:-1]=G[:,2:]-G[:,:-2]; dv[:,0]=G[:,1]-G[:,0]; dv[:,-1]=G[:,-1]-G[:,-2]
    n=np.cross(du,dv); l=np.linalg.norm(n,axis=2,keepdims=True); 
    bad=l[...,0]<1e-9
    if bad.any():
        c=n.sum((0,1))
        for i,j in zip(*np.where(bad)): 
            jj=1 if j==0 else nv-1; n[i,j]=n[:,jj].sum(0)
    if flip:n=-n
    U=np.zeros((nu+1,nv+1,2))
    for i in range(nu+1):
        for j in range(nv+1):
            U[i,j]=(sw[0]+.004*(i/nu-.5),sw[1]+.004*(j/nv-.5)) if sw is not None else (uv(i/nu,j/nv) if callable(uv) else (i/nu*uv[0],j/nv*uv[1]))
    I=[]; w=nv+1
    for i in range(nu):
        for j in range(nv):
            a,b,c,d=i*w+j,(i+1)*w+j,(i+1)*w+j+1,i*w+j+1; I+=[(a,b,c),(a,c,d)] if not flip else [(a,c,b),(a,d,c)]
    M.add(G.reshape(-1,3),n.reshape(-1,3),U.reshape(-1,2),I,m)
def lathe(M,prof,seg,m,uv=(1,1),sw=None):
    pr=np.array(prof,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]); L/=L[-1]; k=len(pr)-1
    def f(u,v): j=int(round(v*k)); r,y=pr[j]; a=-2*pi*u; return (r*cos(a),y,r*sin(a))
    surf(M,f,seg,k,m,uv,sw,closeu=True,flip=pr[-1][1]<pr[0][1] if False else False)
def tube(M,pts,r,seg=8,m=None,uv=(1,1),sw=None,rad_f=None):
    P=np.array(pts,float); k=len(P)-1; t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); up=np.array([0,1,0.]) if abs(t[0][1])<.9 else np.array([1,0,0.]); X=[]
    x=np.cross(up,t[0]);x/=np.linalg.norm(x)
    for i in range(k+1): x=x-t[i]*np.dot(x,t[i]); x/=np.linalg.norm(x); X.append((x.copy(),np.cross(t[i],x)))
    def f(u,v): j=int(round(v*k)); a=2*pi*u; rr=r*(rad_f(v) if rad_f else 1); return P[j]+(X[j][0]*cos(a)+X[j][1]*sin(a))*rr
    surf(M,f,seg,k,m,uv,sw,closeu=True)
def extr(M,prof,L,m,uv=.125,sw=None):
    """profile (x,y) polygon open line, run along z 0..L; right side is outside"""
    pr=np.array(prof,float); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))])
    for j in range(len(pr)-1):
        a,b=pr[j],pr[j+1]; d=b-a; 
        if np.linalg.norm(d)<1e-6: continue
        n=np.array([d[1],-d[0],0]); P=[(a[0],a[1],0),(b[0],b[1],0),(b[0],b[1],L),(a[0],a[1],L)]; U=[(0,s[j]*uv),(0,s[j+1]*uv),(L*uv,s[j+1]*uv),(L*uv,s[j]*uv)] if sw is None else [sw]*4
        I=[(0,1,2),(0,2,3)]; pn=np.cross(np.subtract(P[1],P[0]),np.subtract(P[2],P[0]))
        if np.dot(pn,n)<0: I=[t[::-1] for t in I]
        M.add(P,[n]*4,U,I,m)
OUT={}
def save(name,M,tex,out='/tmp/pv/tex/'):
    p,n,t,i=M.arr(); lo,hi=p.min(0),p.max(0); c=(lo+hi)/2; sz=hi-lo; p=p-c
    json.dump({'p':p.round(4).ravel().tolist(),'n':n.round(3).ravel().tolist(),'t':t.round(5).ravel().tolist(),'i':i.ravel().tolist(),'size':sz.tolist()},open(out+name+'.json','w'))
    np.savez_compressed('/home/user/rooms/out_'+name+'.npz',p=p.astype('f4'),n=n.astype('f4'),t=t.astype('f4'),i=i.astype('i4'))
    OUT[name]=(sz,c,tex,len(i)); return len(i)
