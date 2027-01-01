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

# v2 (Harish 11:50 IST: more texture on everything): real grain, knots, nails, worn edges, old paint, dirt. 1024 px
N=1024
def fb(sx,sy,k=4,g=.5):   # layered noise -1..1
    o=0;a=1
    for q in range(k): o=o+no(max(.6,sx/2**q),max(.6,sy/2**q),1)*a; a*=g
    return o/np.abs(o).max()
def cs(v,c0,c1): v=np.clip(v,0,1)[...,None]; return np.array(c0)*(1-v)+np.array(c1)*v
def svc(n,c): Image.fromarray((np.clip(c,0,1)*255).astype('u1')).save(O+n+'.png')
Y,X=np.mgrid[:N,:N]
def grain(h0,seed,L=1.):   # wood grain along x for one board, with knots
    q=np.random.default_rng(seed); y=Y[:h0].astype(float); x=X[:h0]; w=0*y; kn=0*y
    for _ in range(q.integers(1,4)):
        kx,ky=q.uniform(60,N-60),q.uniform(.2,.8)*h0; s=q.uniform(9,17); d=np.sqrt(((x-kx)/(s*2.3))**2+((y-ky)/s)**2); w+=np.exp(-d**1.3*.8)*s*1.5*np.sign(y-ky+.01); kn+=np.exp(-(d*1.25)**4)
    f=fb(120,5,3)[:h0]*9; r=np.sin((y+w+f)*2*np.pi/q.uniform(9,15)+q.uniform(0,6)); r2=np.sin((y+w*.8+f*1.5)*2*np.pi/q.uniform(3.6,5)); return .5+.5*r,.5+.5*r2,np.clip(kn,0,1)
def boards(k,joints,gap,base,tone,gr,edge,paint=None,nail=True,seed=0):
    c=np.ones((N,N,3)); h=N//k; streak=fb(60,.9,3); big=fb(120,70,3)
    for i in range(k):
        q=np.random.default_rng(seed*100+i); g1,g2,kn=grain(h,seed*31+i); ty=(np.arange(h)[:,None]/h); e=np.minimum(ty,1-ty)*h
        cuts=[int(x)%N for x in joints(i,q)]; seg=np.zeros(N,int)
        for a in sorted(cuts): seg[a:]+=1
        seg[seg==len(cuts)]=0
        tn=np.array([1-q.random()*tone for _ in range(len(cuts)+1)])[seg][None]; hue=np.array([q.uniform(-.035,.035) for _ in range(len(cuts)+1)])[seg][None]
        v=tn*(1-gr*(.55*g1+.45*g2)*(.55+.45*big[i*h:(i+1)*h]))*(1+.10*streak[i*h:(i+1)*h]); v=v*(1-.55*kn)
        dx=np.min([np.minimum((X[:h]-a)%N,(a-X[:h])%N) for a in cuts],0) if cuts else np.full((h,N),99.)
        ed=np.minimum(e,dx); v=v*(1-edge*np.exp(-ed/7.))*(1+.10*np.exp(-((ed-gap-4)/2.5)**2))
        v=np.where(ed<gap,.22,v)
        if nail and cuts:
            for a in cuts:
                for s in(-1,1):
                    for yy in(.24,.76): d=np.hypot((X[:h]-a-s*17+N//2)%N-N//2,Y[:h]-yy*h); v=np.where(d<3.6,.30,v); v=np.where((d<6)&(d>=3.6),v*.80,v)
        r=np.dstack([v*(1+hue),v,v*(1-hue*1.2)])
        c[i*h:(i+1)*h]=r
    if paint is not None:
        m=np.clip((fb(34,7,4)*.65+fb(7,2.2,3)*.55-paint)*7,0,1); 
        worn=np.dstack([c[...,0]*.70,c[...,1]*.56,c[...,2]*.42]); soft=1-(1-c)*.55; c=soft*(1-m[...,None])+worn*m[...,None]
    d=np.clip(fb(90,60,4),0,1)*.22; return c*(1-d[...,None]*np.array([.8,1.,1.25]))
svc('plank',boards(8,lambda i,q:[(i*397)%N,(i*397+430+q.integers(0,120))%N],2.6,1,.30,.30,.32,seed=1)*1.10)
svc('hullwood',boards(6,lambda i,q:[(i*467)%N],3.4,1,.12,.26,.40,paint=.50,seed=2)*1.03)
def clapb():
    c=boards(8,lambda i,q:[(i*311)%N],1.2,1,.06,.20,.10,paint=.62,nail=False,seed=3); h=N//8; ty=(Y%h)/h; s=np.interp(ty,[0,.05,.5,.90,.955,1],[1.10,1.06,1.0,.93,.45,.62]); drip=np.clip(fb(3,60,3),0,1)*.16*ty; return c*(s*(1-drip))[...,None]
svc('clap',clapb()*1.03)
def shin():
    c=np.ones((N,N,3)); k=8; h=N//k; w=N//10
    for i in range(k):
        off=(i%2)*w//2+0; x=(X[:h]+off)%N; j=x*10//N; q=np.random.default_rng(50+i); t=q.uniform(.62,1.08,10)[j]; hu=q.uniform(-.06,.06,10)[j]; fx=x-(j*N/10); ty=Y[:h]/h; e=np.minimum(fx,N/10-fx); cut=q.uniform(-.05,.05,10)[j]
        v=t*np.interp(ty,[0,.12,.86,1],[.50,.88,1.10,1.12])*(1-.55*np.exp(-e/2.6))*np.where(ty>.955+cut,.38,1)*(1+.22*no(1.1,9,1)[i*h:(i+1)*h])*(1+.12*no(2,2,1)[i*h:(i+1)*h]); c[i*h:(i+1)*h]=np.dstack([v*(1+hu),v,v*(1-hu)])
    m=np.clip((fb(26,18,4)-.34)*4,0,1)[...,None]; return c*(1-m*.55)+c*np.array([.72,.98,.52])*m*.55
svc('shingle',shin())
def stones():
    c=np.ones((N,N,3)); 
    for i in range(3):
        for j in range(2):
            y0,y1=i*N//3,(i+1)*N//3; off=(i%2)*N//4; q=np.random.default_rng(70+i*7+j); xs=(np.arange(N//2)+j*N//2+off)%N; yy=np.arange(y1-y0)[:,None]; xx=np.arange(N//2)[None]; e=np.minimum(np.minimum(yy,y1-y0-yy),np.minimum(xx,N//2-xx)); v=q.uniform(.84,1.06)*(1-.30*np.exp(-e/9.))*np.where(e<4,.42,1)*(1+.08*np.exp(-((e-9)/4)**2)); hu=q.uniform(-.03,.03); c[np.ix_(np.arange(y0,y1),xs)]=np.dstack([v*(1+hu)*np.ones((1,N//2)),v*np.ones((1,N//2)),v*(1-hu)*np.ones((1,N//2))])
    sp=np.random.default_rng(3).random((N,N)); sp=G(np.where(sp>.985,1.,0),.9,mode='wrap'); cr=np.exp(-(fb(70,70,4)/.012)**2)*np.clip(fb(150,150,2)*3,0,1); return c*(1+.10*fb(3,3,3)+.10*fb(60,60,3)-.9*sp*.30-.32*cr)[...,None]
svc('stone',stones())
def plates():   # riveted steel plates, old green paint: seams, rivets, scratches, chips, rain streaks
    c=np.ones((N,N))*.98+.07*fb(50,60,4)+.05*fb(4,4,3); W_,H_=N//2,N//3
    for i in range(3):
        off=(i%2)*W_//2; x=(X+off)%W_; y=Y-i*H_; k=(y>=0)&(y<H_); e=np.minimum(np.minimum(x,W_-x),np.minimum(y,H_-y)); c=np.where(k&(e<3),.36,c); c=np.where(k&(e>=3)&(e<7),c*1.13,c)
        sx=W_/8; sy=H_/5
        for dx,dy,cond in((((x+sx/2)%sx)-sx/2,np.minimum(np.abs(y-16),np.abs(H_-16-y)),1),(np.minimum(np.abs(x-16),np.abs(W_-16-x)),((y+sy/2)%sy)-sy/2,1)):
            d=np.hypot(dx,dy); sh=np.clip(1.05-(dx+dy)*.05,.7,1.35); c=np.where(k&(d<6.2),sh,c); c=np.where(k&(d>=6.2)&(d<9),c*.72,c)
    c=c*(1-.20*np.clip(fb(2.2,90,3),0,1)); sc=np.exp(-(fb(90,3,3)/.010)**2)*np.clip(fb(60,40,2)*4-.8,0,1); c=c*(1+.35*sc); m=np.clip((fb(13,11,4)-.60)*9,0,1)[...,None]; return c[...,None]*(1-m)+np.array([1.25,.86,.62])*m*c[...,None]
svc('plate',plates())
def paintw(chip): c=np.ones((N,N))*.98+.05*fb(60,4,4)+.06*fb(70,60,3)-.09*np.clip(fb(2.5,60,3),0,1); m=np.clip((fb(15,6,4)-chip)*8,0,1)[...,None]; return c[...,None]*(1-m)+np.array([.66,.52,.40])*m
svc('paint',paintw(.62)); 
c=np.ones((N,N))*.92+.10*fb(3,3,3)+.14*fb(50,50,4); m=np.clip((fb(24,26,4)-.30)*4,0,1)[...,None]*.7; svc('iron',c[...,None]*(1-m)+np.array([1.35,.88,.60])*m*.85)
v=np.ones((N,N))*.95+.06*fb(60,60,3)+.03*np.sin(Y*2*np.pi/8)+.03*np.sin(X*2*np.pi/8)+.03*fb(1.5,20,2)+.03*fb(20,1.5,2); v[:,:4]*=.74; v[:,14:17]*=.86; svc('cloth',np.dstack([v*1.02,v,v*.96]))
def gras():
    v=np.ones((N,N))*.40; q=np.random.default_rng(9); from PIL import ImageDraw as D_; im=Image.new('RGB',(N,N),(70,92,58)); d=D_.Draw(im)
    for n_ in range(15000):
        x,y=q.uniform(0,N,2); a=q.uniform(-.7,.7); l=q.uniform(16,34); s=.45+.60*(n_/15000)*q.uniform(.75,1.1); hu=q.uniform(0,1); col=tuple(int(255*min(1,s*z)) for z in(.72+.38*hu,1.0,.55+.12*hu))
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                if -40<x+ox<N+40 and -40<y+oy<N+40: d.line([(x+ox,y+oy),(x+ox+np.sin(a)*l,y+oy-np.cos(a)*l)],fill=col,width=3)
    g=np.asarray(im)/255.; g=G(g,(.6,.6,0),mode='wrap'); f=q.random((N,N))>.99994; return g*(1+.16*fb(90,90,3))[...,None]*1.12
svc('grass',gras()); svc('plain',np.ones((8,8,3)))
v=np.ones((N,N))*.95; g=np.sin((X+fb(9,150,3)*26)*2*np.pi/23)*.5+.5; v=v*(1-.26*g)*(1+.13*fb(1.4,70,3))*(1-.5*np.clip((np.exp(-(fb(12,220,3)/.02)**2)-.3),0,1)); svc('bark',np.dstack([v*1.02,v,v*.95]))
def brick():
    c=np.ones((N,N,3)); 
    for i in range(8):
        y0=i*128; off=(i%2)*128; x=(X[:128]+off)%N; j=x//256; q=np.random.default_rng(90+i); t=q.uniform(.72,1.12,4)[j]; e=np.minimum(np.minimum(x%256,256-x%256),np.minimum(Y[:128],128-Y[:128])); v=np.where(e<8,1.25,t*(1-.22*np.exp(-(e-8)/8.)))*(1+.13*no(2,2,1)[y0:y0+128]); m=(e<8)[...,None]; c[y0:y0+128]=np.where(m,np.array([.95,1.35,1.55])*v[...,None]*.82,v[...,None])
    return c
svc('brick',brick()); svc('leafy',gras()*np.array([1.0,1.0,1.0]))
N=512

# sail with wide sewn panels and the hook-shaped hole low on the right side (see-through), and the sewn one
from PIL import ImageDraw,ImageFont
import math
def noise(n,sg): q=G(r.normal(size=(n,n)),sg); return q/np.abs(q).max()
n=1024; v=.95+.055*noise(n,60)+.035*noise(n,8)+.03*np.sin(np.arange(n)*2*np.pi/5)[None]*.5+.03*np.sin(np.arange(n)*2*np.pi/5)[:,None]*.5-.10*np.clip(noise(n,(90,3)),0,1)-.08*np.clip(noise(n,(3,90)),0,1)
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
N=1024
c=np.ones((N,N))*.86+.18*fb(5,5,4)+.22*fb(40,40,4); m=np.clip((fb(20,24,4)-.05)*3,0,1)[...,None]; svc('rusty',c[...,None]*(1-m)+np.array([.62,.50,.46])*c[...,None]*m+.10*np.clip(fb(9,9,3),0,1)[...,None]*np.array([1.3,.7,.3]))
d_=lambda n,w,h,bg:(Image.new('RGB',(w,h),bg))
im=d_(0,1024,672,(48,84,70)); d=ImageDraw.Draw(im); f1=ImageFont.truetype(F,92); d.text((512,110),'GIANT WORDS',fill=(238,240,232),font=f1,anchor='mm'); d.line((190,170,834,170),fill=(238,240,232),width=6); d.text((200,300),'1.',fill=(238,240,232),font=ImageFont.truetype(F,130),anchor='mm'); im.save(O+'sg_words.png')
im=d_(0,1024,760,(246,236,206)); d=ImageDraw.Draw(im); L=(40,50,60)
d.ellipse((300,260,720,560),fill=(150,200,214),outline=L,width=9); d.polygon([(700,410),(880,280),(880,540)],fill=(150,200,214),outline=L); d.ellipse((370,330,450,410),fill='white',outline=L,width=7); d.ellipse((398,358,428,388),fill=L); d.arc((360,410,470,500),20,150,fill=L,width=9); d.rectangle((430,150,600,262),fill=(40,40,46)); d.rectangle((380,252,650,276),fill=(40,40,46)); d.rectangle((430,222,600,248),fill=(236,190,72)); d.arc((250,430,350,560),20,250,fill=(120,126,134),width=16); d.line((345,60,345,500),fill=(120,126,134),width=9); d.polygon([(480,470),(560,440),(560,500)],fill=(236,190,72)); im.save(O+'sg_fishmayor.png')
im=d_(0,1024,330,(236,222,186)); d=ImageDraw.Draw(im); d.text((500,165),'WELCOME',fill=(44,92,120),font=ImageFont.truetype(F,176),anchor='mm'); d.line([(300,230),(620,120),(1010,60)],fill=(196,44,36),width=26); im.save(O+'sg_welcome.png')
