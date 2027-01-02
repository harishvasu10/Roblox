"""Checks a finished path before filming. Use: from check_motion import check; check(y, floor=0, H=5.6)
y = lowest point of one object per picture, in studs. Tells every fault with its picture number."""
import numpy as np
def check(y,floor=0.,H=5.6,fps=30,g=6.5,tol=.30,heavy=True):
    y=np.asarray(y,float)/H; f=floor/H; v=np.diff(y)*fps; a=np.diff(v)*fps; bad=[]
    for i in np.where(y<f-.004)[0]: bad.append((int(i),'inside the floor by %.3f H'%(f-y[i])))
    air=(y[:-2]>f+.03)&(y[1:-1]>f+.03)&(y[2:]>f+.03)
    if heavy:
        for i in np.where(air&(abs(a+g)>tol*g))[0]: bad.append((int(i)+1,'in the air but pulled at %.1f, should be -%.1f'%(a[i],g)))
    fast=np.where((v[:-1]<-.6)&(abs(v[1:])<.05)&(y[1:-1]>f+.03))[0]
    for i in fast: bad.append((int(i)+1,'stops dead in the air'))
    return bad
