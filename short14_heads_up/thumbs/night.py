import sys; s=open('/tmp/th/walls.py').read().split("def wall(")[0]; exec(s)
W2,H2=2160,3840; sc=H2/H; sh=int(H2*.035)
kk=(key if key.ndim==2 else key[...,0]).copy()
P=lambda p:poly([(x*.833,754+y*.83) for x,y in p])
side=P([(0,300),(180,310),(165,350),(135,390),(100,420),(95,470),(80,540),(95,552),(60,565),(42,600),(38,690),(46,738),(0,768)])|P([(840,300),(1080,290),(1080,765),(1040,742),(985,720),(988,590),(965,550),(925,530),(885,450),(860,370)])|P([(0,868),(40,868),(35,1100),(0,1100)])|P([(1040,868),(1080,868),(1080,1100),(1045,1100)])
fig=cv2.dilate((skin|teal).astype(np.uint8),np.ones((3,3)))>0
side&=~fig; side=cv2.morphologyEx(side.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5)))
kk=np.maximum(kk,side.astype(np.float32))
keep=poly([(165,1100),(170,1050),(205,1015),(255,985),(310,958),(385,950),(440,978),(485,1025),(500,1050),(490,1085),(470,1090),(470,1140),(190,1215)])|face
gr=cv2.dilate(kk,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); gr[keep]=kk[keep]; gr=cv2.GaussianBlur(gr,(0,0),1.1)
def place(a):
    a=cv2.resize(a.astype(np.float32),(round(W*sc),H2),interpolation=cv2.INTER_CUBIC); x=(a.shape[1]-W2)//2; return a[:,x:x+W2]
F=place(base); K=place(gr); F=np.vstack([np.repeat(F[:1],sh,0),F[:H2-sh]]); K=np.clip(np.vstack([np.ones((sh,W2),np.float32),K[:H2-sh]]),0,1)[...,None]
b=cv2.imread('/tmp/th/bgn.png').astype(np.float32)/255; z=max(W2/b.shape[1],H2/b.shape[0])*1.13; b=cv2.resize(b,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC)
x=0; y=int(.125*H2); b=np.clip(b[y:y+H2,x:x+W2],0,1); b=cv2.GaussianBlur(b,(0,0),2.2)
lift=float(sys.argv[1]) if len(sys.argv)>1 else 1.
b=np.clip(b,0,1)**(1/lift)
cv2.imwrite('/tmp/th/pn.png',(np.clip(F*(1-K)+b*K,0,1)*255+.5).astype(np.uint8))
