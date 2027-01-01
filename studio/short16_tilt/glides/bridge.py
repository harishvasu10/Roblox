import sys,numpy as np; sys.argv=sys.argv; exec(open('/tmp/gl/j.py').read().split("if __name__")[0])
# cuts inside a shot count as joints too: (picture, first clip after it)
SPLIT={583:18,669:20,2482:74,2806:82,3357:97}
_s,_b=[],{}
for _i,x in enumerate(sh,1):
    cs=[f for f in sorted(SPLIT) if x[0]<f<x[1]]; e=[x[0]]+cs+[x[1]]
    for a_,b_ in zip(e,e[1:]):
        _s.append((a_,b_,x[2] if a_==x[0] else SPLIT[a_],x[3])); _b[len(_s)]=B.get(_i)
sh,B=_s,_b
# shot place / light / tilt
def key(i): b=B.get(i); return None if not b else (b[1] if b[0]=='shot' else 'street' if b[0]=='street' else b[0])
def ok(i): # joint shot i > i+1 may glide
    a,b=key(i),key(i+1)
    if a!=b or a is None: return False
    return True
def clampd(x): return x
def smooth(x): x=np.clip(x,0,1); return x*x*x*(x*(6*x-15)+10)
S={}; J=[]
for i in range(4,len(sh)):
    f=sh[i][0]
    a,b=K[f-1],K[f]; d=np.linalg.norm(a[0]-b[0]); ang=np.degrees(np.arccos(np.clip(a[1]@b[1]/np.linalg.norm(a[1])/np.linalg.norm(b[1]),-1,1)))
    if ok(i): J.append((i,f,d,ang,B[i],B[i+1]))
if __name__=='__main__':
    for x in J: print(x[0],'>',x[0]+1,'clip',sh[x[0]][2],'pic',x[1],'dist %.0f turn %.0f'%x[2:4],x[4],x[5],'len',sh[x[0]-1][1]-sh[x[0]-1][0],sh[x[0]][1]-sh[x[0]][0])
