# speed of the calm part, own depth per picture
exec(open('/tmp/gl/joints.py').read().split("if __name__=='__main__':")[0]); import re
R={int(a):np.array([float(x) for x in b.split(',')]) for a,b in re.findall(r'\[(\d+)\]=\{([-\d.,]+),true\}',open('/tmp/pv/new/TiltGlide.luau.txt').read())}
SH=lambda f: next(k for k,x in enumerate(sh,1) if x[0]<=f<x[1])
V={f:(R[f] if f in R else nat(SH(f),f)) for f in range(1743,3567) if road(SH(f))}
CU=[1743]+[sh[i][0] for i,f,*_ in J if 1743<f<3567 and CFG.get(sh[i][2],{}).get('skip')]
for i in range(1,len(sh)):
    f=sh[i][0]
    if 1743<f<=3567 and not ok(i): CU.append(f)
CU=sorted(set(CU+[2181,2234,2983,3082,3567])); print(len(CU)-2,'cuts',CU)
for a,b in zip(CU,CU[1:]):
    if a not in V: continue
    fl=[flow(V[f-1],V[f],max(6,min(60,depth(f,V[f],True)))) for f in range(a+1,b)]
    n=len(fl); print(a,b,'%.1fs'%((b-a)/30),'median %.0f p90 %.0f max %.0f at %d'%(np.median(fl),np.percentile(fl,90),max(fl),a+1+int(np.argmax(fl))))
print('---')
for f in [1776,1782,1789,1795,2038,2045,2055,2069,2085,2100,2112,2150,2255,2262,2266,2380,2392,2990,3010,3040,3064,3078,3305,3385]:
    v,w=V.get(f-1),V.get(f)
    if w is None or v is None: print(f,'no road');continue
    d=depth(f,w,True); print(f,'clip',SH(f),'baked' if f in R else 'own','depth %.0f'%d,'flow %.0f'%flow(v,w,max(6,min(60,d))),'move %.2f'%np.linalg.norm(w[:3]-v[:3]),'yaw %.2f pitch %.2f'%(w[3]-v[3],w[4]-v[4]), np.round(w[:6],1))
