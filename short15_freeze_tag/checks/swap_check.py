#!/usr/bin/env python3
"""Finds pictures that changed places in a film (camera steps back for one picture).
Use: python3 swap_check.py film.mp4      Prints pairs to look at; best = 0 pairs.
The caption band is left out. Shaking on purpose (teeth, quake) can also show up: look at each pair."""
import sys,cv2,numpy as np
c=cv2.VideoCapture(sys.argv[1]);F=[]
while True:
    ok,f=c.read()
    if not ok: break
    g=cv2.cvtColor(cv2.resize(f,(180,320),interpolation=3),6).astype(np.float32); g[200:235,20:160]=0; F.append(g)
F=np.array(F);n=len(F);M={}
def d(a,b):
    k=(a,b) if a<b else (b,a)
    if k not in M: M[k]=float(np.abs(F[a]-F[b]).mean())
    return M[k]
def cost(o,ks): return sum(d(o.get(k,k),o.get(k+1,k+1)) for k in ks)
r=[]
for i in range(1,n-10):
    for j in range(i+1,i+9):
        ks={i-1,i,j-1,j}; a=cost({},ks); b=cost({i:j,j:i},ks)
        if b<a*.9 and a>1: r.append((b/a,i,j,round(a,1),round(b,1)))
used=set()
for q,i,j,a,b in sorted(r):
    if i in used or j in used: continue
    used|={i,j}; print(f"{i}<->{j}  now {a}  swapped {b}")
print("pictures",n)
