import cv2,numpy as np,sys
cap=cv2.VideoCapture(sys.argv[1]);W,H=360,640
prev=None;out=[]
m=np.full((H,W),255,np.uint8);m[int(H*.62):int(H*.74),60:300]=0;m[:30,:80]=0
i=0
while 1:
    ok,f=cap.read()
    if not ok:break
    g=cv2.cvtColor(cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
    r=[i,np.nan,np.nan,np.nan,np.nan,0]
    if prev is not None:
        p=cv2.goodFeaturesToTrack(prev,500,.005,7,mask=m)
        if p is not None and len(p)>20:
            q,s,_=cv2.calcOpticalFlowPyrLK(prev,g,p,None,winSize=(31,31),maxLevel=4)
            b,s2,_=cv2.calcOpticalFlowPyrLK(g,prev,q,None,winSize=(31,31),maxLevel=4)
            k=(s.ravel()==1)&(np.abs(b-p).reshape(-1,2).max(1)<1.5)
            if k.sum()>15:
                M,inl=cv2.estimateAffinePartial2D(p[k]-[W/2,H/2],q[k]-[W/2,H/2],ransacReprojThreshold=2.0)
                if M is not None:
                    r=[i,M[0,2]/W*100,M[1,2]/W*100,(np.hypot(M[0,0],M[1,0])-1)*100,np.degrees(np.arctan2(M[1,0],M[0,0])),inl.mean()*k.mean()]
    out.append(r);prev=g;i+=1
np.save(sys.argv[2],np.array(out))
print(i)
