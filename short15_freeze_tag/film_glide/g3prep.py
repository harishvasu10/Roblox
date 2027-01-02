import json
F=json.load(open('full.json')); PP={x['tag']:x['cam'].get('P') for x in F}
o=[]
for i in range(1,7):
    for l in open(f'now/{i}.txt').read().split('\n'):
        if l.strip(): o.append(json.loads(l))
h=[json.loads(l) for l in open('now/hook2.txt').read().split('\n') if l.strip()]
print(len(o),len(h),h[0]['tag'],o[0]['tag'],list(o[1700]['rc']),{k:o[1700]['rc'][k] for k in o[1700]['rc'] if k not in('L','R')})
f=[x for x in F if x['tag'].startswith('hook2_')]; print(len(f),f[0]['tag'],[x['shot'] for x in h[:2]],h[0]['f'])
for x in o: x['cam']['P']=PP.get(x['tag'])
for x in o: # touch test of 21:55
    t=int(x['tag']); v=(.15,0,0) if 2604<=t<=2641 else (-.5,-.4,-.4) if 4021<=t<=4083 else None
    if v: x['rc']['L']['at']=[round(p+q,3) for p,q in zip(x['rc']['L']['at'],v)]
for i,x in enumerate(h): x['tag']='hook2_%d'%i; x['cam']['P']=f[i]['cam'].get('P')
json.dump(o+h,open('now.json','w'))
