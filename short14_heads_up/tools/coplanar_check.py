"""Finds surfaces that lie in the same plane (they flicker in Roblox Studio).
import: check({name:(p[n,3], tri[m,3], texture)}, gap=.02) in WORLD coordinates (studs). Prints pairs that face the same way,
closer than gap, overlapping more than min_area. Fix: move one surface at least .03 studs behind, or cut it away."""
import numpy as np
from collections import defaultdict
def clip(poly,a,b,c):
    for p,q in ((a,b),(b,c),(c,a)):
        out=[]; e=q-p
        s=lambda v:e[0]*(v[1]-p[1])-e[1]*(v[0]-p[0])
        for i in range(len(poly)):
            u,v=poly[i],poly[(i+1)%len(poly)]; su,sv=s(u),s(v)
            if su>=0: out.append(u)
            if (su>=0)!=(sv>=0): out.append(u+(v-u)*su/(su-sv))
        poly=out
        if len(poly)<3: return 0,None
    P=np.array(poly); x,y=P[:,0],P[:,1]; return abs(np.dot(x,np.roll(y,-1))-np.dot(y,np.roll(x,-1)))/2,P.mean(0)
def check(meshes,gap=.02,min_area=.003,same_tex=True):
    T=[];N=[];nm=[];K=[]
    for n,(p,t,tex) in meshes.items():
        a=np.asarray(p,float)[np.asarray(t,int)]; c=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]); l=np.linalg.norm(c,axis=1); ok=l>2e-3
        T.append(a[ok]);N.append(c[ok]/l[ok][:,None]);nm+=[(n,tex)]*ok.sum()
    T=np.concatenate(T);N=np.concatenate(N); D=(T.mean(1)*N).sum(1)
    B=defaultdict(list)
    for i in range(len(T)): B[tuple(np.round(N[i]*25).astype(int))].append(i)
    R=defaultdict(lambda:[0,None,9])
    for k,ix in B.items():
        ix=np.array(ix); ix=ix[np.argsort(D[ix])]; n=np.array(k,float); n/=np.linalg.norm(n); u=np.cross(n,[0,1,0] if abs(n[1])<.9 else [1,0,0]); u/=np.linalg.norm(u); v=np.cross(n,u)
        Q=np.stack([T[ix]@u,T[ix]@v],2); lo,hi=Q.min(1),Q.max(1); d=D[ix]
        for i in range(len(ix)):
            j=np.arange(i+1,np.searchsorted(d,d[i]+gap,'right'))
            j=j[(lo[j]<hi[i]-1e-3).all(1)&(hi[j]>lo[i]+1e-3).all(1)]
            for m in j:
                if not same_tex and nm[ix[i]][1]==nm[ix[m]][1]: continue
                A,B2=Q[i],Q[m]
                cr=(B2[1]-B2[0])[0]*(B2[2]-B2[0])[1]-(B2[1]-B2[0])[1]*(B2[2]-B2[0])[0]
                if cr<0:B2=B2[::-1]
                ar,c=clip(list(A),*B2)
                if ar>min_area:
                    w=T[ix[i]].mean(0); w=w+(c[0]-w@u)*u+(c[1]-w@v)*v
                    key=(nm[ix[i]][0],nm[ix[m]][0],k,tuple(np.round(w/4).astype(int))); r=R[key]; r[0]+=ar; r[1]=w; r[2]=min(r[2],abs(d[m]-d[i]))
    return sorted(((round(a,3),k[0],k[1],tuple(np.round(np.array(k[2])/25,1)),tuple(np.round(w,2)),round(g,3)) for k,(a,w,g) in R.items()),key=lambda r:-r[0])
