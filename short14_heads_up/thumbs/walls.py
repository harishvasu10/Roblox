import cv2,numpy as np
src=open('/tmp/th/vivid.py').read().replace("cv2.imwrite(","out=np.clip(o,0,1).astype(np.float32) #",1)
src=src.replace("out=np.clip(o,0,1).astype(np.float32) #","out=np.clip(o,0,1).astype(np.float32) #")
exec(src)
ss=lambda x,a,b_:np.clip((x-a)/(b_-a),0,1)**2*(3-2*np.clip((x-a)/(b_-a),0,1))
# how much of a pixel is wall (yellow light), soft at the edges
key=ss(h,30,38)*(1-ss(h,58,66))*ss(b,28,52)*ss(v,.45,.65)
hairp=poly([(140,1100),(150,1040),(185,1005),(240,975),(300,945),(390,935),(450,970),(500,1025),(515,1050),(505,1095),(480,1095),(480,1140),(180,1220)])
inner=poly([(165,1100),(170,1050),(205,1015),(255,985),(310,958),(385,950),(440,978),(485,1025),(500,1050),(490,1085),(470,1090),(470,1140),(190,1215)])
key[inner|face|teal]=0; key[int(1290*k):]=0
solid=cv2.morphologyEx((key>.5).astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7)))
n_,lb,st,_=cv2.connectedComponentsWithStats(solid); 
for i in range(1,n_):
    cx=(lb==i)
    if st[i,4]<40 or (hairp&cx).sum()>.6*st[i,4]: solid[cx]=0
key=np.maximum(key*cv2.dilate(solid,np.ones((9,9))),solid*np.maximum(key,.0)); key=cv2.GaussianBlur(key.astype(np.float32),(0,0),1.2)[...,None]
O=cv2.cvtColor(out,cv2.COLOR_BGR2LAB); Y,X=np.mgrid[0:H,0:W].astype(np.float32)
r=np.sqrt(((X/W-.5)/.62)**2+((Y/H-.36)/.42)**2); spot=np.clip(1-r,0,1)     # light behind the monster
vig=np.clip(r-.75,0,1)
# eyes and teeth = strongest light of the picture
hs=cv2.cvtColor(out,cv2.COLOR_BGR2HSV); e2=hs.copy(); e2[...,1]=np.clip(hs[...,1]*1.05,0,1); e2[...,2]=np.clip(hs[...,2]**.72*1.08,0,1); em=g(eye); 
base=out*(1-em)+cv2.cvtColor(e2,cv2.COLOR_HSV2BGR)*em
# desk of our boy and side tables quieter
low=np.zeros((H,W),bool); low[int(1000*k):]=True
wd2=low&(h>12)&(h<42)&(s>.25)&~hairp&~skin&~nail&~teal
B=cv2.cvtColor(base.astype(np.float32),cv2.COLOR_BGR2LAB); q=g(wd2,3)[...,0]; B[...,1]*=1-.25*q; B[...,2]*=1-.3*q
base=np.clip(cv2.cvtColor(B,cv2.COLOR_LAB2BGR),0,1)
def wall(Lc,a_,b_,name,Ls=1.):
    kk=(key[...,0]>.97).astype(np.float32); d=np.clip((L-cv2.GaussianBlur(L*kk,(0,0),25)/np.maximum(cv2.GaussianBlur(kk,(0,0),25),1e-3))*kk,-6,6)     # keep the paint structure
    LL=np.clip(Lc+10*spot-22*vig+d*.8,0,100); f1=1-.25*spot
    w=mk(LL,a_*f1,b_*f1)
    r_=base*(1-key)+w*key
    cv2.imwrite(f'/tmp/th/w_{name}.png',(np.clip(r_,0,1)*255+.5).astype(np.uint8))
o1=np.ones((H,W),np.float32)
wall(80,4*o1,62*o1,'yellow'); wall(76,-14*o1,-28*o1,'blue'); wall(84,-32*o1,52*o1,'lime'); wall(90,1*o1,14*o1,'cream')
