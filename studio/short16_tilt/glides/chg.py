import re,numpy as np
def rows(p): return {int(a):np.array([float(x) for x in b.split(',')]) for a,b in re.findall(r'\[(\d+)\]=\{([-\d.,]+),(?:true|false)',open(p).read())}
def allt(p):
    K={};P={}
    for l in open(p):
        a=l.split()
        if a and a[0]=='K': K[int(a[1])]=l
        if a and a[0]=='X': P.setdefault(int(a[1]),[]).append(l)
    return K,P
A,B=rows('/tmp/pv/new_before_hp2/TiltGlide.luau.txt'),rows('/tmp/pv/new/TiltGlide.luau.txt')
K0,P0=allt('/tmp/gl_bak/all.txt');K1,P1=allt('/tmp/gl/all.txt')
ch=[]
for f in range(4680):
    a,b=A.get(f),B.get(f)
    cam=(a is None)!=(b is None) or (a is not None and np.abs(a-b).max()>1e-3) or (b is None and K0.get(f)!=K1.get(f))
    if cam or P0.get(f)!=P1.get(f): ch.append(f)
r=[]
for f in ch:
    if r and f-r[-1][1]<=20: r[-1][1]=f
    else: r.append([f,f])
print(len(ch),r)
