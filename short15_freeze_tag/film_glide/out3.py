import json,os
K='/home/user/kit15/data/'; o=json.load(open('g3.json')); f=[x for x in o if x['tag'].isdigit()]
n=json.load(open('now.json')); q={x['tag']:x for x in n}
def ok(v):
    if isinstance(v,float): assert v==v and abs(v)<1e5
    elif isinstance(v,dict): [ok(z) for z in v.values()]
    elif isinstance(v,list): [ok(z) for z in v]
KEEP={4,5,8,9,10,11,14,15,16,17,27,28,29,38,39,40,78}
f=[json.loads(json.dumps(q[x['tag']])) if x['shot'] in KEEP else x for x in f]
ch=[]
for x in f:
    x.pop('sub',0)
    for k in('P','C'): x['cam'].pop(k,0)
    x['cam']['cf']=[round(v,4) for v in x['cam']['cf']]; x['mended']=1; ok(x)
    a=q[x['tag']]; z=lambda w:{k:v for k,v in w.items() if k not in('cam','mended','f')}
    if json.dumps(z(a),sort_keys=True)!=json.dumps(z(x),sort_keys=True) or max(abs(u-w) for u,w in zip(a['cam']['cf'],x['cam']['cf']))>.02 or abs(a['cam']['fov']-x['cam']['fov'])>.05: ch.append(int(x['tag']))
ch=[int(x['tag']) for x in f if x['shot'] not in KEEP]
r=[]
for t in ch:
    if r and t-r[-1][1]<=1: r[-1][1]=t
    else: r.append([t,t])
print(len(f),len(ch),r)
for p in range(6): open(K+f'part_{p+1}.txt','w').write('\n'.join(json.dumps(x,separators=(',',':')) for x in f[p*800:(p+1)*800])); print(os.path.getsize(K+f'part_{p+1}.txt'))
