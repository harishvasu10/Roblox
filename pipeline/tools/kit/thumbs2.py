import json,urllib.request,time,os
R=json.load(open('items2.json'))
def get(kind,ids):
    out={}
    for k in range(0,len(ids),30):
        chunk=ids[k:k+30]
        url=f'https://thumbnails.roblox.com/v1/{kind}?{"assetIds" if kind=="assets" else "bundleIds"}={",".join(map(str,chunk))}&size=420x420&format=Png&isCircular=false'
        for t in range(5):
            d=json.load(urllib.request.urlopen(url,timeout=20))
            if all(x['state']=='Completed' for x in d['data']): break
            time.sleep(3)
        for x in d['data']: out[x['targetId']]=x.get('imageUrl')
    return out
for cat,v in R.items():
    if not v: continue
    kind='bundles/thumbnails' if cat in ('face','shoes') else 'assets'
    m=get(kind,[x['id'] for x in v])
    for x in v:
        u=m.get(x['id']); p=f'th/{x["id"]}.png'
        if u and not os.path.exists(p):
            try: urllib.request.urlretrieve(u,p)
            except Exception as e: print('fail',x['name'],e)
print(len(os.listdir('th')))
