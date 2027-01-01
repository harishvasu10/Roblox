import json,cv2,numpy as np,glob,os,collections
W,H=240,427; K=json.load(open('/tmp/cam/K.json')); fs={int(p[:-4].split('_')[-1]):p for p in glob.glob('/tmp/pvp?/out/c*_*.jpg')}
cap=cv2.VideoCapture('/tmp/cam/s.mp4'); need={f+d for *_,f in K for d in(0,2)}; film={}; i=0
while 1:
    ok=cap.grab()
    if not ok: break
    if i in need: film[i]=cv2.resize(cap.retrieve()[1],(W,H),interpolation=cv2.INTER_AREA)
    i+=1
def flow(a,b,mask):
    a,b=[cv2.createCLAHE(3).apply(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)) for x in(a,b)]
    p=cv2.goodFeaturesToTrack(a,500,.005,5,mask=mask)
    if p is None or len(p)<15: return np.nan
    q,s,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(25,25),maxLevel=4); r,_,_=cv2.calcOpticalFlowPyrLK(b,a,q,None,winSize=(25,25),maxLevel=4)
    k=(s.ravel()==1)&(np.abs(r-p).reshape(-1,2).max(1)<1.5)
    return np.nan if k.sum()<12 else np.median(np.linalg.norm((q-p).reshape(-1,2)[k],axis=1))/W*100*15
m=np.full((H,W),255,np.uint8); m[int(H*.62):int(H*.74),40:200]=0; m[:20,:55]=0
o=collections.defaultdict(list);n=collections.defaultdict(list)
for a,b,u,f in K:
    o[a,b].append(flow(film[f],film[f+2],m)); n[a,b].append(flow(cv2.resize(cv2.imread(fs[f]),(W,H)),cv2.resize(cv2.imread(fs[f+2]),(W,H)),m))
O=[];N=[]
for k in o:
    x,y=np.nanmean(o[k]),np.nanmean(n[k]);O.append(x);N.append(y); print(k,'old %3.0f  new %3.0f '%(x,y),np.round(n[k]))
print('median old',np.median(O),'new',np.median(N))
