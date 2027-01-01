import re,numpy as np,sys
a=np.load(sys.argv[1] if len(sys.argv)>1 else 'v.npy')
F=eval(re.search(r'E\.F = \{([\d,]+)\}',open('/tmp/pv/new/TiltStage.luau.txt').read()).group(1).join('[]'))
sh=re.findall(r'\{(\d+),(\d+),move="(\w+)"(.*?)c=\{(\d+),(\d+)\}',open('/tmp/pv/new/TiltData.luau.txt').read())
v=a[:,1:5].copy(); v[a[:,5]<.25]=np.nan
# jumps = hidden cuts
S=[];kind=[]
for s,e,mv,_,c1,c2 in sh:
    s,e=int(s),int(e); w=v[s+1:e]*30
    ok=~np.isnan(w[:,0]); w=w[ok]
    if len(w)<5: print(f'{c1}-{c2} {mv} unreadable');continue
    m=w.mean(0); mag=np.hypot(np.hypot(w[:,0],w[:,1]),w[:,2]); med=np.median(w,0)
    net=np.sqrt(m[0]**2+(m[1]*9/16)**2+m[2]**2); n=len(w); q=max(3,n//4)
    parts=dict(push=m[2],pull=-m[2],slide=abs(m[0]),tilt=abs(m[1])*9/16); k=max(parts,key=parts.get)
    if net<6:k='still'
    kind.append(k); S.append(net)
    print(f'{c1:>3}-{c2:<3} {mv:14s} {(e-s)/30:4.1f}s net {net:4.0f} path {np.median(mag):4.0f} start {np.median(mag[:q]):4.0f} end {np.median(mag[-q:]):4.0f} zoom {m[2]:+5.0f} x {m[0]:+5.0f} y {m[1]:+5.0f} roll {m[3]:+5.1f} {k} lost {1-ok.mean():.2f}{"  WEAK" if net<12 else ""}')
import collections
print('median net',np.median(S),np.percentile(S,[25,75]),{k:round(100*x/len(kind)) for k,x in collections.Counter(kind).items()})
