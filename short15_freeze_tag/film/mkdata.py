"""full.json -> compact data files for the Dell; prints which parts changed"""
import json,os
K='/home/user/kit15/data/'; o=json.load(open('/tmp/f15/full.json'))
for x in o:
    x.pop('w',0); x['cam'].pop('P',0); x['cam'].pop('C',0)
    for k in('sy','sx','yaw','x','t','z'): x.get('rc') and x['rc'].pop(k,0)
    for a in x['act'].values(): a.pop('s',0)
f=[x for x in o if x['tag'].isdigit()]; P={f'part_{p+1}.txt':f[p*800:(p+1)*800] for p in range(6)}; P['hooks.txt']=[x for x in o if not x['tag'].isdigit()]
for n,L in P.items():
    b=[json.dumps(x,separators=(',',':')) for x in L]; old=open(K+n).read().strip().split('\n'); c=[L[i]['tag'] for i in range(len(b)) if b[i]!=old[i]]
    if c: open(K+n,'w').write('\n'.join(b)); print(n,'changed',len(c),c[0],c[-1])
