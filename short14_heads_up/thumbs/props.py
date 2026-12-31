import sys; s=open('/tmp/th/walls.py').read().split("def wall(")[0]; exec(s)
def comp(bgf,outf,dy=0.,zoom=1.,tone=(0,1.,1.)):
    W2,H2=2160,3840; sc=H2/H; sh=int(H2*.035)
    def place(a,fill=None):
        a=cv2.resize(a,(round(W*sc),H2),interpolation=cv2.INTER_CUBIC); x=(a.shape[1]-W2)//2; a=a[:,x:x+W2]
        return a
    F=place(base.astype(np.float32)); K=place(key.astype(np.float32)); K=K if K.ndim==2 else K[...,0]
    F=np.vstack([np.repeat(F[:1],sh,0),F[:H2-sh]]); K=np.clip(np.vstack([np.ones((sh,W2),np.float32),K[:H2-sh]]),0,1)[...,None]
    b=cv2.imread(bgf).astype(np.float32)/255; z=max(W2/b.shape[1],H2/b.shape[0])*zoom; b=cv2.resize(b,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC)
    x=(b.shape[1]-W2)//2; y=int(np.clip(dy*H2,0,b.shape[0]-H2)); b=np.clip(b[y:y+H2,x:x+W2],0,1)
    b=cv2.GaussianBlur(b,(0,0),2.2)                       # a little behind the focus
    l=cv2.cvtColor(b.astype(np.float32),cv2.COLOR_BGR2LAB); l[...,0]=np.clip(l[...,0]*tone[1]+tone[0],0,100); l[...,1:]*=tone[2]
    # soft contact shade so the monster belongs in the room
    solidF=(1-K[...,0]); shd=cv2.GaussianBlur(cv2.resize(solidF,(540,960)),(0,0),22); shd=cv2.resize(shd,(W2,H2)); l[...,0]*=1-.16*np.clip(shd,0,1)
    b=np.clip(cv2.cvtColor(l,cv2.COLOR_LAB2BGR),0,1)
    cv2.imwrite(outf,(np.clip(F*(1-K)+b*K,0,1)*255+.5).astype(np.uint8))
if __name__=='__main__':
    {'1':lambda:comp('/tmp/th/bg1.png','/tmp/th/p1.png',.125,1.13,(7,1.,1.05)),'2':lambda:comp('/tmp/th/bg2.png','/tmp/th/p2.png',.13,1.14,(9,1.,.9))}[sys.argv[1]]()
