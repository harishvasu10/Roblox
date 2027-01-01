import numpy as np
V=lambda *a:np.array(a,float)
def tong(tipL,out,arch=0,rb=1,t=0):
    cur=[V(0,-.2,-7),V(-1.2,-1.5,7),V(-12,17,17),V(6.2,-3.4,19)]
    p=[cur[0],cur[1],tipL*.62+V(0,3.5*(1-out)+1.2,0),tipL]
    if arch: p[2]=tipL*V(.8,0,.9)+V(0,arch,0)
    p=[a+(b-a)*rb for a,b in zip(cur,p)]
    s=np.linspace(0,1,200)[:,None]; k=1-s
    c=p[0]*k**3+p[1]*3*k*k*s+p[2]*3*k*s*s+p[3]*s**3
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]
    lr=.30+.70*out/.55; frac=np.clip(lr+(out-lr)*rb,.05,1)
    return c[L<=frac*L[-1]]
def bad(c): # how deep in the petal bowl (petals r 6..26, teeth up to z 11)
    r=np.hypot(c[:,0],c[:,1]); lim=np.clip((r-6)*2,0,11.5)+1.0; m=(r>6)&(r<26); d=(lim-c[:,2])*m
    i=d.argmax(); return round(float(d.max()),1),c[i].round(1)
road=lambda x,y,z: V(x,y-25.85,z+9)
if __name__=='__main__':
    print('old6 end',bad(tong(road(0,0,2),1)),'mid',bad(tong(road(-5.4,0,63),1)))
    print('66',bad(tong(road(23.2,4,24),1)),'arch3',bad(tong(road(23.2,4,24),1,-3)))
    for z in (9,13,17,20): print('sofa',z,bad(tong(road(1.1,2.2,z-3.6),1)),*[ (a,bad(tong(road(1.1,2.2,z-3.6),1,a))) for a in (3,8)])
