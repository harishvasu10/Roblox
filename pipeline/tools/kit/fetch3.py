import json,time,urllib.request,urllib.parse
def call(p):
    u='https://catalog.roblox.com/v1/search/items/details?'+urllib.parse.urlencode(p)
    for t in range(5):
        try:return json.load(urllib.request.urlopen(u,timeout=20))
        except Exception as e: time.sleep(4)
    return {}
def kw(words,types,pages=2,bundles=False,extra={}):
    out={}
    for w in words:
        cur=''
        for pg in range(pages):
            p=dict({'Category':1,'Keyword':w,'CreatorName':'Roblox','Limit':30,'SortType':1},**extra)
            if cur:p['Cursor']=cur
            d=call(p)
            for i in d.get('data',[]):
                if bundles:
                    if i.get('itemType')=='Bundle': out.setdefault(i['id'],{'id':i['id'],'name':i['name'],'price':i.get('price'),'bundle':1})
                elif i.get('itemType')=='Asset' and i.get('assetType') in types:
                    out.setdefault(i['id'],{'id':i['id'],'name':i['name'],'price':i.get('price'),'at':i['assetType']})
            cur=d.get('nextPageCursor'); time.sleep(0.6)
            if not cur:break
    return list(out.values())
R={}
R['hair']=kw(['hair','hairstyle','ponytail','bun','spiky','braids'],{41},pages=4)
fb=kw(['smile','face','grin','eyes','frown','angry','sad','scared','shock','cry','happy','wink','teeth','mad','worried','surprised','evil','cute','smirk','sleepy','tongue','blush','stare','frown','laugh','nervous','confused','shy','tears','mouth'],None,pages=2,bundles=True)
# keep DynamicHead
ids=[b['id'] for b in fb]; keep={}
for k in range(0,len(ids),50):
    u='https://catalog.roblox.com/v1/bundles/details?bundleIds='+','.join(map(str,ids[k:k+50]))
    try:d=json.load(urllib.request.urlopen(u,timeout=20))
    except: time.sleep(3); d=json.load(urllib.request.urlopen(u,timeout=20))
    for b in d:
        if b.get('bundleType')=='DynamicHead': keep[b['id']]=1
    time.sleep(0.6)
R['face']=sorted([b for b in fb if b['id'] in keep],key=lambda b:b['id'])
R['shirt']=kw(['shirt','jacket','hoodie','sweater','t-shirt','top','tee','vest','coat'],{11,2,64,65,67,68},pages=2)
R['pants']=kw(['pants','jeans','shorts','skirt','trousers','leggings','cargo'],{12,66,69,72},pages=2)
R['shoes']=kw(['shoes','sneakers','boots','sandals','shoe','slippers'],{70,71},pages=2)
R['accessory']=kw(['glasses','backpack','headphones','scarf','cap','beanie','hat','mask','necklace','watch','bag','wings'],{8,42,43,44,45,46,47},pages=1)
json.dump(R,open('items2.json','w'),indent=1)
for k,v in R.items(): print(k,len(v))
