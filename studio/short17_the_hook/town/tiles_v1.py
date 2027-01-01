# seamless picture tiles for the ship town (colour only), 512 px. White based: the colour of each thing is multiplied in.
import numpy as np,sys
from PIL import Image
from scipy.ndimage import gaussian_filter as G
r=np.random.default_rng(4); N=512; O=sys.argv[1]+'/'
def no(sx,sy,a): x=G(r.normal(size=(N,N)),(sy,sx),mode='wrap'); return x/np.abs(x).max()*a
def sv(n,v,tint=(1,1,1)): Image.fromarray((np.clip(v[...,None]*np.array(tint),0,1)*255).astype('u1')).save(O+n+'.png')
def rows(k,off,joint,wear,grain,tone):   # boards along x
    v=np.ones((N,N)); h=N//k
    for i in range(k):
        s=slice(i*h,(i+1)*h); v[s]*=1-r.random()*tone; v[i*h:i*h+joint]*=.45; v[i*h+joint:i*h+joint*2]*=1.06
        for x in off(i): v[s,x:x+3]*=.5
    return v+no(26,.8,grain)+no(40,14,wear)
sv('plank',rows(8,lambda i:[(i*197)%N,(i*197+270)%N],3,.10,.09,.22)-.06)
sv('hullwood',rows(6,lambda i:[(i*233)%N],4,.12,.10,.12)-.05)
v=np.ones((N,N)); h=N//8
for i in range(8): v[i*h:(i+1)*h]*=np.linspace(.90,1.0,h)[:,None]; v[(i+1)*h-5:(i+1)*h]*=.62
sv('clap',v+no(30,1,.03)+no(30,20,.05)-.02)
v=np.ones((N,N)); h=N//8; w=N//8
for i in range(8):
    for j in range(8): x=(j*w+(i%2)*w//2)%N; xs=(np.arange(w)+x)%N; t=.72+.28*r.random(); v[i*h:(i+1)*h,xs]=t*np.linspace(.86,1.05,h)[:,None]; v[i*h:(i+1)*h,xs[:3]]*=.55
    v[(i+1)*h-5:(i+1)*h]*=.5
sv('shingle',v+no(2,3,.09)+no(20,20,.06))
v=np.ones((N,N))
for i in range(2):
    for j in range(2): v[i*256:(i+1)*256,j*256:(j+1)*256]*=.93+.07*r.random()
for q in (0,256): v[q:q+4]*=.6; v[:,q:q+4]*=.6
sv('stone',v+no(1.2,1.2,.07)+no(22,22,.09)-.03)
sv('iron',np.ones((N,N))*.94+no(2,2,.05)+no(30,30,.12)); sv('paint',np.ones((N,N))*.97+no(24,30,.07)+no(1.5,9,.03))
v=np.ones((N,N))*.96+no(30,30,.05); yy,xx=np.mgrid[:N,:N]; v+=.018*np.sin(yy*2*np.pi/4)+.018*np.sin(xx*2*np.pi/4); v[:,:3]*=.80; v[:,8:10]*=.88; sv('cloth',v)
sv('grass',np.ones((N,N))*.85+no(1.1,2.4,.28)+no(14,14,.16)); sv('plain',np.ones((N,N))); sv('bark',np.ones((N,N))*.9+no(1.6,26,.16)+no(12,30,.09))

# sail with wide sewn panels and the hook-shaped hole low on the right side (see-through), and the sewn one
from PIL import ImageDraw,ImageFont
import math
def noise(n,sg): q=G(r.normal(size=(n,n)),sg); return q/np.abs(q).max()
n=1024; v=.95+.035*noise(n,60)+.02*noise(n,8)+.012*np.sin(np.arange(n)*np.pi/2)[None]
for x in range(0,n,n//7): v[:,max(0,x-2):x+3]*=.80; v[:,x+9:x+12]*=.90
for y in range(0,n,n//5): v[max(0,y-2):y+3]*=.84; v[y+8:y+11]*=.92
v[:14]*=.86; v[-14:]*=.86; v[:,:14]*=.86; v[:,-14:]*=.86
S=Image.fromarray((np.clip(v[...,None]*np.array([1,1,1.]),0,1)*255).astype('u1'))
def pts(k=1.): # a fishing hook: straight shank, round bend, barb
    X,Y,R_=212,752,52*k; p=[(X+R_,Y-150*k),(X+R_,Y)]+[(X+R_*math.cos(a),Y+R_*math.sin(a)) for a in np.linspace(0,math.pi,14)]+[(X-R_,Y-46*k)]; return p
def draw(im,col,w): d=ImageDraw.Draw(im); p=pts(); d.line(p,fill=col,width=w,joint='curve'); [d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=col) for x,y in p]; x,y=p[-1]; d.polygon([(x-w*.6,y+w*.4),(x+w*1.5,y+w*1.6),(x,y-w*1.2)],fill=col); return im
E_=draw(S.copy(),(150,122,90),42); A=draw(Image.new('L',(n,n),255),0,26); E_.putalpha(A); E_.save(O+'sail.png')
W=draw(S.copy(),(214,196,160),30); d=ImageDraw.Draw(W); p=pts(); seg=[(a,b) for a,b in zip(p,p[1:])]; L_=0; k=0
for a,b in seg:
    l=math.dist(a,b)
    while k*17<L_+l: t_=(k*17-L_)/l; x=a[0]+(b[0]-a[0])*t_; y=a[1]+(b[1]-a[1])*t_; ux,uy=(b[0]-a[0])/l,(b[1]-a[1])/l; s_=1 if k%2 else -1; d.line([(x-uy*26-ux*8*s_,y+ux*26-uy*8*s_),(x+uy*26+ux*8*s_,y-ux*26+uy*8*s_)],fill=(196,34,36),width=7); k+=1
    L_+=l
W.save(O+'sail_sewn.png')
def board(name,w,h,bg,fg,lines,border=None):
    b=np.ones((h,w,1))*np.array(bg)*(.95+.05*G(r.normal(size=(h,w)),(1,30))[...,None]*8).clip(.85,1.06); im=Image.fromarray(b.clip(0,255).astype('u1')); d=ImageDraw.Draw(im)
    for q in range(1,3 if h>200 else 1): d.line([(0,h*q//3),(w,h*q//3)],fill=tuple(int(c*.72) for c in bg),width=4)
    if border: d.rectangle((8,8,w-9,h-9),outline=border,width=7)
    for i,t in enumerate(lines):
        s=int(h/len(lines)*.74); f=ImageFont.truetype(F,s)
        while d.textlength(t,font=f)>w*.88: s-=2; f=ImageFont.truetype(F,s)
        d.text((w/2,h*(i+.5)/len(lines)),t,fill=fg,font=f,anchor='mm')
    im.save(O+'sg_'+name+'.png')
import glob
F=[f for f in ['/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf']+glob.glob('/usr/share/fonts/**/*Serif*Bold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/*Bold.ttf',recursive=True) if __import__('os').path.exists(f)][0]
board('rule',1024,366,(236,222,186),(120,28,24),['HE SCREAMS,','WE GO FASTER'],(120,68,42)); board('barber',1024,120,(236,222,186),(44,60,50),['BARBER SHOP']); board('bakery',1024,120,(236,222,186),(120,60,34),['BAKERY'])
im=Image.new('RGB',(256,256),(150,98,62)); d=ImageDraw.Draw(im); d.rectangle((8,8,247,247),outline=(96,58,34),width=8); c=(244,238,222)
for s_ in(-1,1): d.line([(128-s_*52,42),(128+s_*34,170)],fill=c,width=15); d.ellipse((128+s_*46-29,186-26,128+s_*46+29,186+28),outline=c,width=12)
d.ellipse((120,112,136,128),fill=(96,58,34)); im.save(O+'sg_scissors.png')
