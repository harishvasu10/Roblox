# after capfix.py: the rod must not stand before our boy's face: turn it round his fist (yaw) as far as needed, softly
import json,numpy as np,sys
P='/tmp/f17/all.txt'; Q=[json.loads(l) for l in open(P)]; V=lambda x:np.array(x,float); GO=[(1088,1132),(1361,1376)] if len(sys.argv)<2 else []
def sc(c,p): m=V(c['cf']);l=(V(p)-m[:3])@m[3:].reshape(3,3);t=np.tan(np.radians(c['fov']/2)); return V([50+50*l[0]/(-l[2]*t*.5625),50-50*l[1]/(-l[2]*t)*1]),-l[2]
def ry(a): c,s=np.cos(a),np.sin(a); return V([[c,0,s],[0,1,0],[-s,0,c]])
def cover(q,a,w=1):
    H=V(q['act']['Hero']['F']['Head']); M=H[3:].reshape(3,3); face=[H[:3]+M@V(o) for o in((-.38,.2,-.6),(.38,.2,-.6),(0,-.25,-.6),(0,.1,-.6),(-.38,-.2,-.6),(.38,-.2,-.6))]
    p0=V(q['mesh']['rd'][1][:3]); R=ry(a); pt=[p0]+[p0+R@(V(p)-p0) for p in q['rope']['rdt'][0]]; S=[sc(q['cam'],p) for p in pt]; n=0
    for o in face:
        s,d=sc(q['cam'],o)
        if not(0<s[0]<100 and 0<s[1]<100) : continue
        for (a1,d1),(a2,d2) in zip(S,S[1:]):
            for t in np.linspace(0,1,8):
                x=a1+(a2-a1)*t; dd=(x-s)*V([.5625,1])
                if d1+(d2-d1)*t<d+.2 and np.hypot(*dd)<.16/d/np.tan(np.radians(q['cam']['fov']/2))*50*1.0+.4: n+=1; break
            else: continue
            break
    return n
need={}; hit=[]
for i,q in enumerate(Q):
    if 'rd' not in q['mesh'] or 'rdt' not in q['rope'] or 'Hero' not in q['act']: continue
    n=cover(q,0)
    if n>=2: hit.append((q['f'],n))
    if any(a<=q['f']<b for a,b in GO):
        for g in range(0,75,3):
            if min(cover(q,np.radians(s*g)) for s in(1,)) ==0 : break
        for h in range(0,75,3):
            if cover(q,-np.radians(h))==0: break
        need[i]=(g,-h)
r=[]
for f,n in hit:
    if r and f-r[-1][1]<=2: r[-1][1]=f
    else: r.append([f,f])
print('rod before the face',r)
for a,b in GO:
    I=[i for i in need if a<=Q[i]['f']<b]
    if not I: continue
    s=0 if sum(need[i][0] for i in I)<=-sum(need[i][1] for i in I) else 1; n=np.zeros(4801)
    for i in I: n[i]=abs(need[i][s])
    k=14; g=np.array([max(n[j]*(1-abs(i-j)/k) for j in range(max(0,i-k),min(4801,i+k+1))) for i in range(4801)]); g=np.convolve(np.pad(g,3,'edge'),np.ones(7)/7,'valid')*(1 if s==0 else -1); print(a,b,'side',s,'most',abs(g).max(),[round(g[i]) for i in I][::4])
    if a==1361: g[:next(i for i,q in enumerate(Q) if q["f"]==1361)]=0
    for i in np.nonzero(abs(g)>.2)[0]:
        q=Q[i]
        if 'rd' not in q['mesh'] or 'rdt' not in q['rope']: continue
        R=ry(np.radians(g[i])); m=V(q['mesh']['rd'][1]); p0=m[:3]; q['mesh']['rd'][1]=[round(float(v),4) for v in list(p0)+list((R@m[3:].reshape(3,3)).reshape(-1))]
        T=V(q['rope']['rdt'][0][-1]); q['rope']['rdt'][0]=[[round(float(v),3) for v in p0+R@(V(p)-p0)] for p in q['rope']['rdt'][0]]; N=V(q['rope']['rdt'][0][-1])
        if 'rdl' in q['rope']:
            l=q['rope']['rdl'][0]
            if np.linalg.norm(V(l[0])-T)<1.5: K=len(l)-1; q['rope']['rdl'][0]=[[round(float(v),3) for v in V(p)+(N-T)*(1-j/K)] for j,p in enumerate(l)]
if GO: open(P,'w').write('\n'.join(json.dumps(q,separators=(',',':')) for q in Q)+'\n')
