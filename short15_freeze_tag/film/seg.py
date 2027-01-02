import json,numpy as np
for x in json.load(open('/tmp/f15/fx.json')):
    if x['f']%5: continue
    h=np.array(x['act']['N1']['F']['Head'][:3]);r=x['rc'];o=[]
    if x['f']==55: print({k:v for k,v in r.items() if k in('R','L','Rsh','Lsh')})
    for s in 'RL':
        a=np.array(r[s+'sh'],float)[:3] if s+'sh' in r else None;p=np.array(r[s]['at'],float)
        if a is None: continue
        t=np.linspace(0,1.15,40)[:,None];o.append((s,round(float(np.linalg.norm(a+(p-a)*t-h,axis=1).min()),2)))
    print(x['f'],o)
