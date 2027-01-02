import json,numpy as np
from collections import defaultdict
o=json.load(open('/tmp/f15/three.json')); S=defaultdict(list); RS=defaultdict(list)
def loc(F,p): F=np.array(F); return (F[3:].reshape(3,3).T@(np.array(p)-F[:3]))
for x in o:
    k0=x['shot'] if x['tag'][0]!='h' else x['tag'][:5]
    for n,a in x['act'].items():
        for s in 'RL':
            L=float(np.linalg.norm(np.array(a[s][0])-a[s][2]))/a['z']
            if L>2.05: S[(k0,n,s)].append((round(L,1),x['tag'],[round(float(v),1) for v in loc(a['F']['Torso'],a[s][2])]))
    if x.get('rc'):
        for s in 'RL':
            if s in x['rc']:
                L=float(np.linalg.norm(np.array(x['rc'][s+'sh'])-x['rc'][s]['at']))
                if L>5.45 or L<1.6: RS[(k0,s)].append((round(L,1),x['tag'],[round(float(v),1) for v in loc(x['rc']['B'],x['rc'][s]['at'])]))
print('ARM');[print(*k,max(v),len(v)) for k,v in S.items()]
print('RC');[print(*k,max(v),len(v)) for k,v in RS.items()]
