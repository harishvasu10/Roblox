import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter as gf
rng=np.random.default_rng(7); O='/tmp/pv/tex/'
def noise(n,s,m=None): # tiling smooth noise -1..1
    a=rng.standard_normal((n,m or n)); a=gf(a,s,mode='wrap'); return a/(np.abs(a).max()+1e-9)
def fbm(n,ss,m=None): return sum(noise(n,s,m)*w for s,w in ss)
def sm(a,lo,hi): x=np.clip((a-lo)/(hi-lo),0,1); return x*x*(3-2*x)
def save(n,rgb,h=None,rough=None,k=3.0):
    Image.fromarray(np.clip(rgb,0,255).astype('u1')).save(O+n+'_c.png')
    if h is not None:
        gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; N=np.dstack([-gx,gy,np.ones_like(h)]); N/=np.linalg.norm(N,axis=2,keepdims=True); Image.fromarray(((N*.5+.5)*255).astype('u1')).save(O+n+'_n.png')
    if rough is not None: Image.fromarray((np.clip(rough,0,1)*255).astype('u1')).save(O+n+'_r.png')
# --- diamond tiles: 4 x 4 periods, one picture = 18.1 studs
n=2048; q=4; y,x=np.mgrid[0:n,0:n]/n*q; a=x+y; b=x-y; ia,ib=np.floor(a).astype(int),np.floor(b).astype(int); fa,fb=a-ia,b-ib; col=(ia+ib)%2
key=((ia%(2*q))*31+(ib%(2*q))*17+0) ; ka,kb=ia%q,ib%q
ID=np.stack([(ia+ib)%(2*q),(ia-ib)%(2*q)],-1); R=rng.random((2*q,2*q,4)); r=R[ID[...,0],ID[...,1]]
edge=np.minimum(np.minimum(fa,1-fa),np.minimum(fb,1-fb)); wob=.006*noise(n,14); joint=1-sm(edge+wob,.010,.020)
f=fbm(n,[(60,.6),(18,.35),(5,.22),(1.2,.12)]); vein=np.exp(-(np.abs(noise(n,30)+.4*noise(n,9))/.035)**1.2)*sm(noise(n,50),-.2,.5)
cream=np.array([206,194,170]); blue=np.array([92,106,124]); C=np.where(col[...,None]==0,cream,blue).astype(float)
C*= (1+.10*(r[...,0:1]-.5)*1.6+.13*f[...,None]); C+= vein[...,None]*np.where(col[...,None]==0,[-26,-22,-14],[24,26,28]); wear=sm(noise(n,40)+.5*noise(n,6),.25,.7); C=C*(1-.12*wear[...,None])+np.array([176,168,154])*.12*wear[...,None]
C=C*(1-joint[...,None])+np.array([70,66,62])*joint[...,None]; h=-.8*joint*3+.25*f+ (r[...,1]-.5)*.0; save('sh_tile',C,gf(h,.8,mode='wrap'),.30+.16*f+.35*joint+.18*wear,2.0)
# --- damask: 2 x 2 motifs, one picture = 9 studs
n=1024; im=Image.new('L',(n*2,n*2),0); d=ImageDraw.Draw(im)
def leaf(cx,cy,ang,L,W,fill=255):
    t=np.linspace(0,1,24); w=W*np.sin(np.pi*t**.8); X=np.concatenate([t*L,t[::-1]*L]); Y=np.concatenate([w,-w[::-1]]); c,s=np.cos(ang),np.sin(ang); pts=[(cx+X[i]*c-Y[i]*s,cy+X[i]*s+Y[i]*c) for i in range(48)]
    for ox in (-2*n,0,2*n):
        for oy in (-2*n,0,2*n): d.polygon([(px+ox,py+oy) for px,py in pts],fill=fill)
def motif(cx,cy):
    for sgn in (1,-1):
        for ang,L,W,dy in ((-90,250,46,-40),(-55,230,40,-20),(-20,210,34,20),(20,190,30,70),(55,200,30,110),(90,240,38,120)): leaf(cx+sgn*8,cy+dy,np.radians(ang) if sgn>0 else np.pi-np.radians(ang),L,W)
        for ang,L,W,dy in ((-72,330,20,-60),(-38,310,18,-30),(38,280,18,130)): leaf(cx+sgn*20,cy+dy,np.radians(ang) if sgn>0 else np.pi-np.radians(ang),L,W)
    for ang,L,W,dy in ((-90,190,24,-60),(-60,150,16,-40),(-120,150,16,-40),(90,170,18,130)): leaf(cx,cy+dy,np.radians(ang),L,W,60)
    d.ellipse((cx-40,cy+20,cx+40,cy+100),fill=255); d.ellipse((cx-18,cy+42,cx+18,cy+78),fill=50)
    for k in range(9): a=k/9*6.283; d.ellipse((cx+430*np.cos(a)-9,cy+430*np.sin(a)-9,cx+430*np.cos(a)+9,cy+430*np.sin(a)+9),fill=170)
for i in range(2):
    for j in range(2): motif(n/2+i*n,n/2+j*n)
for i in range(2):
    for j in range(2): 
        cx,cy=i*n,j*n
        for ox in (0,2*n):
            for oy in (0,2*n):
                for k in range(8): a=k/8*6.283; leaf(cx+ox+30*np.cos(a),cy+oy+30*np.sin(a),a,130,22,200)
m=np.asarray(im.resize((n,n),Image.LANCZOS),float)/255; g=fbm(n,[(80,.5),(20,.3),(2,.2)]); weave=.5+.5*np.sin(np.arange(n)/n*2*np.pi*170)[None,:]
base=np.array([30,44,78]); sil=np.array([92,110,146]); wearm=m*(.62+.30*sm(noise(n,24)+.4*noise(n,5),-.5,.4)); C=base*(1+.12*g[...,None]+.05*(weave[...,None]-.5)); C=C*(1-wearm[...,None]*.80)+sil*wearm[...,None]*.80
save('sh_damask',C,gf(m*.5+.12*weave,.8,mode='wrap'),.78-.24*m+.05*g,1.6)
# --- white painted wood, dark blue painted wood: 8 studs a picture, chipped
def paint(name,c,under,chip,ro):
    n=1024; brush=gf(rng.standard_normal((n,n)),(26,.9),mode='wrap'); brush/=np.abs(brush).max(); f=fbm(n,[(70,.6),(16,.3),(3,.2)]); k=sm(noise(n,20)+.75*noise(n,3.2),chip,chip+.10); hair=np.exp(-(np.abs(noise(n,26)+.3*noise(n,4))/.008)**2)*sm(noise(n,60),.1,.5)
    C=np.array(c)*(1+.05*brush[...,None]+.06*f[...,None]); C=C*(1-.35*hair[...,None]); C=C*(1-k[...,None])+np.array(under)*(1+.2*brush[...,None])*k[...,None]; save(name,C,gf(-k*1.6+.35*brush-.6*hair,.6,mode='wrap'),ro+.10*f+.3*k,1.5)
paint('sh_white',[214,208,196],[128,104,80],.98,.44); paint('sh_navy',[34,50,80],[96,84,70],1.06,.36)
# --- dark wood 6 studs, grain along v
n=1024; rings=gf(rng.standard_normal((n,n)),(120,2.2),mode='wrap'); rings/=np.abs(rings).max(); fine=gf(rng.standard_normal((n,n)),(40,.8),mode='wrap'); fine/=np.abs(fine).max(); w=np.sin((rings*7+fbm(n,[(90,1)])*3)*3)*.5+.5
C=np.array([92,52,30])*(1-.42*w[...,None]*.8+.16*fine[...,None])+np.array([34,18,8])*sm(rings,.0,.6)[...,None]*.5; save('sh_wood',C,gf(fine*.5+w*.2,.6,mode='wrap'),.34+.12*w+.08*fine,1.2)
# --- carpet, whole: 17 x 20 studs
W,Hh=1360,1600; im=Image.new('RGB',(W,Hh),(28,38,72)); d=ImageDraw.Draw(im); G=(176,132,66); G2=(120,88,52); N=(24,32,62); CR=(196,176,136); RD=(98,44,40)
def rect(i,c): d.rectangle((i,i,W-i-1,Hh-i-1),fill=c)
rect(0,(30,36,60)); rect(26,G); rect(34,(34,46,82)); rect(70,G2); rect(78,(150,126,86)); rect(214,G2); rect(222,(34,46,82)); rect(258,G); rect(266,(28,38,74))
def flower(cx,cy,s,c1,c2,c3):
    for k in range(8): a=k*np.pi/4; d.ellipse((cx+s*.62*np.cos(a)-s*.34,cy+s*.62*np.sin(a)-s*.34,cx+s*.62*np.cos(a)+s*.34,cy+s*.62*np.sin(a)+s*.34),fill=c1 if k%2 else c2)
    d.ellipse((cx-s*.36,cy-s*.36,cx+s*.36,cy+s*.36),fill=c3)
def lf(cx,cy,a,L,Wd,c):
    t=np.linspace(0,1,12); w=Wd*np.sin(np.pi*t); X=np.r_[t*L,t[::-1]*L];Y=np.r_[w,-w[::-1]]; d.polygon([(cx+X[i]*np.cos(a)-Y[i]*np.sin(a),cy+X[i]*np.sin(a)+Y[i]*np.cos(a)) for i in range(24)],fill=c)
def border(cx,cy,ver):
    for s in (0,np.pi): lf(cx,cy,(np.pi/2 if ver else 0)+s,52,11,(44,60,100)); lf(cx,cy,(np.pi/2 if ver else 0)+s+.6,34,8,RD); lf(cx,cy,(np.pi/2 if ver else 0)+s-.6,34,8,RD)
    flower(cx,cy,26,(44,60,100),(58,76,118),G)
for k in range(10): 
    t=146+(W-292)*k/9
    border(t,146,False);border(t,Hh-147,False)
for k in range(1,12): t=146+(Hh-292)*k/12; border(146,t,True);border(W-147,t,True)
rng2=np.random.default_rng(3); xs=np.arange(330,W-300,87.5); ys=np.arange(330,Hh-300,94)
for j,yy in enumerate(ys):
    for i,xx in enumerate(xs):
        if (i+j)%2==0:
            for k in range(4): lf(xx,yy,k*np.pi/2+np.pi/4,58,9,(74,84,104) if k%2 else G2)
            flower(xx,yy,22,G,(150,112,60),CR)
        else:
            for k in range(6): lf(xx,yy,k*np.pi/3+.2,30,7,(58,76,120)); 
            d.ellipse((xx-7,yy-7,xx+7,yy+7),fill=RD)
cx,cy=W/2,Hh/2
for rr,c in ((250,G),(238,(34,46,84)),(222,G2)): d.ellipse((cx-rr,cy-rr*1.18,cx+rr,cy+rr*1.18),fill=c)
d.ellipse((cx-214,cy-252,cx+214,cy+252),fill=(30,42,80))
for k in range(16): a=k*np.pi/8; lf(cx+60*np.cos(a),cy+70*np.sin(a),a,140 if k%2 else 165,20,G if k%2 else (70,88,130))
for k in range(8): a=k*np.pi/4; flower(cx+165*np.cos(a),cy+195*np.sin(a),24,CR,G,RD)
flower(cx,cy,74,(150,112,60),G,CR); flower(cx,cy,34,RD,(120,60,50),G)
A=np.asarray(im,float); nz=np.asarray(gf(rng.standard_normal((Hh,W)),.7)); nz/=np.abs(nz).max(); big=gf(rng.standard_normal((Hh,W)),60); big/=np.abs(big).max(); rows=.5+.5*np.sin(np.arange(Hh)*2*np.pi/6)[:,None]
A=A*(1+.34*nz[...,None]+.14*big[...,None]-.07*rows[...,None]); A=A*.93+A.mean(2,keepdims=True)*.07; save('sh_carpet',A,gf(nz*.8+rows*.3+A.mean(2)/255*.6,.7),np.full((Hh,W),.95),1.4)
# --- stair runner: 4 studs a picture
n=512; y,x=np.mgrid[0:n,0:n]/n; C=np.zeros((n,n,3))+[32,42,72]; k=np.abs(((x*4)%1)-.5)+np.abs(((y*4)%1)-.5); C[k<.40]=[112,86,56]; C[k<.33]=[40,52,86]; C[k<.16]=[164,126,70]; e=np.minimum(x,1-x); C[e<.10]=[150,116,66]; C[e<.075]=[30,38,64]; nz=rng.standard_normal((n,n)); C*=1+.13*gf(nz,.7,mode='wrap')[...,None]*2; save('sh_runner',C,gf(nz,.8,mode='wrap'),np.full((n,n),.95),1.2)
# --- plaster, curtain, red vinyl
n=1024; f=fbm(n,[(90,.6),(20,.3),(4,.2),(1,.1)]); crack=np.exp(-(np.abs(noise(n,34)+.35*noise(n,8))/.006)**2)*sm(noise(n,70),.25,.6); save('sh_plaster',np.array([198,196,194])*(1+.05*f[...,None]-.25*crack[...,None]),gf(f*.6-crack,.8,mode='wrap'),.85+.08*f,1.2)
n=512; nz=rng.standard_normal((n,n)); wv=.5*np.sin(np.arange(n)/n*2*np.pi*128)[None,:]+.5*np.sin(np.arange(n)/n*2*np.pi*128)[:,None]; save('sh_cloth',np.array([206,196,176])*(1+.05*wv[...,None]+.05*gf(nz,20,mode='wrap')[...,None]*20),wv*.4,.9+0*wv,1.0)
n=1024; f=fbm(n,[(80,.6),(24,.5)]); cre=noise(n,12)+.5*noise(n,30); H0=gf(np.abs(cre),2,mode='wrap'); drops=np.zeros((n,n)); yy,xx=np.mgrid[0:n,0:n]
for _ in range(420):
    cx,cy=rng.integers(0,n,2); r=rng.uniform(3,9)*(1 if rng.random()<.9 else 1.7); ex=rng.uniform(1,1.6); x0,x1,y0,y1=int(cx-20),int(cx+20),int(cy-28),int(cy+28); X=np.arange(x0,x1);Y=np.arange(y0,y1); D=((X[None,:]-cx)/r)**2+((Y[:,None]-cy)/(r*ex))**2; v=np.sqrt(np.clip(1-D,0,1)); drops[np.ix_(Y%n,X%n)]=np.maximum(drops[np.ix_(Y%n,X%n)],v)
C=np.array([202,20,26])*(1+.12*f[...,None]-.18*H0[...,None]); C=C*(1+.10*(drops>0)[...,None]); save('sh_vinyl',C,drops*2.2+H0*2.5+gf(cre,3,mode='wrap')*.8,.22+.10*f-.10*(drops>0),1.6)
# --- frosted glass, rain on glass (alpha), falling rain (alpha), night sky glow
n=512; f=fbm(n,[(9,.6),(4,.5)]); s=sm(f,.15,.6); C=np.array([116,138,170])*(.75+.5*s[...,None])+30*s[...,None]*np.linspace(.4,1,n)[:,None,None]; Image.fromarray(np.clip(C,0,255).astype('u1')).save(O+'sh_frost.png')
def rgba(n,al,c): h,w=al.shape; A=np.zeros((h,w,4),'u1'); A[...,:3]=c; A[...,3]=np.clip(al*255,0,255); Image.fromarray(A).save(O+n+'.png')
n=1024; al=np.zeros((n,n)); 
for _ in range(120):
    x0=rng.integers(0,n); y0=rng.integers(0,n); L=rng.integers(80,460); wd=rng.uniform(1.6,3.6); ph=rng.uniform(0,6); X=x0+np.cumsum(rng.standard_normal(L)*.35)+3*np.sin(np.arange(L)/22+ph); fade=np.linspace(.05,.75,L)
    for k in range(L):
        xs=np.arange(int(X[k])-6,int(X[k])+7); v=np.exp(-((xs-X[k])/wd)**2)*fade[k]; al[(y0+k)%n,xs%n]=np.maximum(al[(y0+k)%n,xs%n],v)
    for yy2 in range(-7,8):
        xs=np.arange(int(X[-1])-7,int(X[-1])+8); D=((xs-X[-1])/5.0)**2+(yy2/7)**2; al[(y0+L+yy2)%n,xs%n]=np.maximum(al[(y0+L+yy2)%n,xs%n],np.where(D<1,.95,0))
rgba('sh_run',al*.62,(196,214,236)); al=np.zeros((n,n))
for _ in range(900):
    cx,cy=rng.integers(0,n,2); r=rng.uniform(1.5,5.5); X=np.arange(cx-8,cx+9);Y=np.arange(cy-8,cy+9); D=((X[None,:]-cx)/r)**2+((Y[:,None]-cy)/r)**2; al[np.ix_(Y%n,X%n)]=np.maximum(al[np.ix_(Y%n,X%n)],np.clip(1-D,0,1)**.5*.7)
rgba('sh_drop',al*.7,(190,208,230)); al=np.zeros((n,n))
for _ in range(330):
    x0=rng.integers(0,n); y0=rng.integers(0,n); L=rng.integers(60,190); k=np.arange(L); xs=(x0+k*.05).astype(int)%n; e=np.sin(np.pi*k/L)*rng.uniform(.25,.75); al[(y0+k)%n,xs]=np.maximum(al[(y0+k)%n,xs],e); al[(y0+k)%n,(xs+1)%n]=np.maximum(al[(y0+k)%n,(xs+1)%n],e*.6)
rgba('sh_rain',al*.60,(184,204,232))
