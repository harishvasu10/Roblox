import json,urllib.request,urllib.parse,time,sys
def search(params,want,n):
    out=[];cur=''
    while len(out)<n:
        p=dict(params,Limit=30)
        if cur:p['Cursor']=cur
        u='https://catalog.roblox.com/v1/search/items/details?'+urllib.parse.urlencode(p)
        for t in range(4):
            try:d=json.load(urllib.request.urlopen(u,timeout=20));break
            except Exception as e: time.sleep(3)
        else: break
        for i in d.get('data',[]):
            if i.get('itemType')=='Asset' and (want is None or i.get('assetType') in want) and i['id'] not in [o['id'] for o in out]:
                out.append({'id':i['id'],'name':i['name'],'price':i.get('price'),'at':i.get('assetType'),'fav':i.get('favoriteCount')})
        cur=d.get('nextPageCursor')
        if not cur:break
        time.sleep(1)
    return out[:n]
R={}
R['hair']=search({'Category':1,'Keyword':'hair','CreatorName':'Roblox','SortType':1},{41},60)
R['face']=search({'Category':1,'Keyword':'face','CreatorName':'Roblox','SortType':1},{18},48)
R['shirt']=search({'Category':3,'Subcategory':56,'CreatorName':'Roblox','SortType':1},{11},36)
R['pants']=search({'Category':3,'Subcategory':58,'CreatorName':'Roblox','SortType':1},{12},24)
R['tshirt']=search({'Category':3,'Subcategory':58,'SortType':1},None,0)
R['hat']=search({'Category':1,'Keyword':'beanie','CreatorName':'Roblox','SortType':1},{8},24)
json.dump(R,open('items.json','w'),indent=1)
for k,v in R.items(): print(k,len(v),[x['name'][:18] for x in v[:6]])
