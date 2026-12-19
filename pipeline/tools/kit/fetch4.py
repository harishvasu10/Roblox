import json,time,urllib.request
exec(open('/tmp/fetch3.py').read().split('R={}')[0])
R=json.load(open('items2.json'))
sb=kw(['shoes','sneakers','boots','sandals','slippers','high tops'],None,pages=2,bundles=True)
ids=[b['id'] for b in sb]; t={}
for k in range(0,len(ids),50):
    d=json.load(urllib.request.urlopen('https://catalog.roblox.com/v1/bundles/details?bundleIds='+','.join(map(str,ids[k:k+50])),timeout=20))
    for b in d: t[b['id']]=b.get('bundleType')
print(set(t.values()))
R['shoes']=[b for b in sb if t.get(b['id'])=='Shoes']
import collections
acc=R['accessory']; by=collections.defaultdict(list)
for a in acc: by[a['at']].append(a)
names={8:'hat',42:'face',43:'neck',44:'shoulder',45:'front',46:'back',47:'waist'}
out=[]
for at,cap in [(8,30),(42,24),(43,12),(46,18),(45,6),(44,4),(47,4)]:
    out+=by[at][:cap]
R['accessory']=out
json.dump(R,open('items2.json','w'),indent=1)
for k,v in R.items(): print(k,len(v))
