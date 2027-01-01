import math,collections,numpy as np
from itertools import combinations
fr=collections.OrderedDict();warn=collections.Counter();err=[]
for l in open('scene.txt'):
    p=l.split()
    if l.startswith('WARN'): warn[(p[1],p[3],p[4])]+=1
    elif l.startswith('ERR'): err.append(l.strip()[:200])
    elif l.startswith('CAMX'): fr[(p[1],int(p[2]))]={'cam':[np.array(list(map(float,x.split(',')))) for x in p[3:5]]+[float(p[5]),float(p[6])],'who':{}}
    elif l.startswith('W '):
        g=lambda s:np.array(list(map(float,s.split(','))))
        d=fr[(p[1],int(p[2]))]['who']; d[p[3]]={'z':float(p[4]),'px':(float(p[5]),float(p[6])),'b':[g(x) for x in p[7:11]],'w':[None if x=='-' else g(x) for x in p[11:13]]}
print(len(fr),'pictures; errors',err[:5]);print('arms:',dict(warn))
HS=[np.array([1,1,.5]),np.array([.62,.62,.62]),np.array([.5,1,.5]),np.array([.5,1,.5])]
def sat(a,ha,b,hb):
    A=a[3:].reshape(3,3).T;B=b[3:].reshape(3,3).T;d=b[:3]-a[:3];ax=list(A)+list(B)+[np.cross(x,y) for x in A for y in B];m=9
    for x in ax:
        n=np.linalg.norm(x)
        if n<1e-4: continue
        x=x/n;o=(abs(A@x)*ha).sum()+(abs(B@x)*hb).sum()-abs(d@x)
        if o<=0: return 0
        m=min(m,o)
    return m
J=collections.defaultdict(list);O=collections.defaultdict(list);HT=collections.defaultdict(list)
K=list(fr)
for i,k in enumerate(K):
    F=fr[k];c=k[0];prev=fr[K[i-1]] if i and K[i-1][0]==c else None
    if prev:
        d=np.linalg.norm(F['cam'][0]-prev['cam'][0]);t=math.degrees(math.acos(min(1,float(F['cam'][1]@prev['cam'][1])/np.linalg.norm(F['cam'][1])/np.linalg.norm(prev['cam'][1]))))
        J[(c,'CAM')].append((d,k[1]));J[(c,'CAMturn')].append((t,k[1]))
        for n,w in F['who'].items():
            q=prev['who'].get(n)
            if q is None: J[(c,n,'APPEARS')].append((99,k[1]));continue
            J[(c,n,'body')].append((np.linalg.norm(w['b'][0][:3]-q['b'][0][:3])/w['z'],k[1]))
            for s in (0,1):
                if w['w'][s] is not None and q['w'][s] is not None:J[(c,n,'RL'[s]+'hand')].append((np.linalg.norm(w['w'][s]-q['w'][s])/w['z'],k[1]))
    if k[1]%2==0:
        V=[(n,w) for n,w in F['who'].items() if -100<w['px'][0]<1180 and -100<w['px'][1]<2020]
        if len(V)<=14:
          for (n,a),(m,b) in combinations(V,2):
            if np.linalg.norm(a['b'][0][:3]-b['b'][0][:3])>7: continue
            x=max(sat(p,h*a['z'],q,g*b['z']) for p,h in zip(a['b'],HS) for q,g in zip(b['b'],HS))
            if x>.12:O[(c,n,m)].append((round(x,2),k[1]))
    for n in('Hero','Lily'):
        if n in F['who']:HT[(c,n)].append((F['who'][n]['px'][1],F['who'][n]['px'][0]))
print('\nJUMPS (peak well above the median of the clip)')
for k,v in J.items():
    a=np.array([x[0] for x in v]);m=np.median(a);p=a.max();lim=1.2 if k[1]=='CAM' else 4 if k[1]=='CAMturn' else .9 if k[-1]=='body' else 1.5
    if p>lim and p>2.5*m+.2: print(k,'peak %.2f at %d median %.2f, n>half %d'%(p,v[int(a.argmax())][1],m,(a>p/2).sum()))
print('\nPEOPLE INSIDE EACH OTHER')
for k,v in O.items(): print(k,'max',max(v)[0],'at',max(v)[1],'pictures',len(v)*2)
print('\nHEAD CENTRE above 27% or off x 20-80%')
for k,v in HT.items():
    y=[a[0]/1920 for a in v];x=[a[1]/1080 for a in v]
    if min(y)<.27 or min(x)<.18 or max(x)>.82: print(k,'y %.2f-%.2f x %.2f-%.2f'%(min(y),max(y),min(x),max(x)))
