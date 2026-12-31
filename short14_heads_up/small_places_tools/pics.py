from base import *
rng=np.random.default_rng(3)
def tile_noise(n,s,k):
    a=np.random.default_rng(k).standard_normal((n,n)); f=np.fft.fft2(a); y=np.fft.fftfreq(n)[:,None]; x=np.fft.fftfreq(n)[None]; f*=np.exp(-((x*x+y*y)*(s*s)*20)); r=np.fft.ifft2(f).real; return (r-r.mean())/r.std()
def nrm(h,k,name):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; n=np.dstack([-gx,gy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); Image.fromarray(((n*.5+.5)*255).astype('u1')).save(TEX+name)
def paper(name,base,draw,rough=205,emb=1.2):
    n=1024; im=Image.new('RGB',(n,n),base); mask=Image.new('L',(n,n),0); draw(ImageDraw.Draw(im),ImageDraw.Draw(mask),n)
    A=np.asarray(im,float); A*=(1+.022*tile_noise(n,30,1)+.012*tile_noise(n,2,2))[...,None]; h=np.asarray(mask.filter(ImageFilter.GaussianBlur(1.2)),float)/255*emb+.25*tile_noise(n,2.2,4)
    Image.fromarray(np.clip(A,0,255).astype('u1')).save(TEX+name+'_c.png'); nrm(h,.8,name+'_n.png'); Image.fromarray(np.clip(rough+10*tile_noise(n,6,5)-22*np.asarray(mask,float)/255,0,255).astype('u1')).save(TEX+name+'_r.png')
def wrap(fn,x,y,r,n):
    for dx in (-n,0,n):
        for dy in (-n,0,n):
            if -r<x+dx<n+r and -r<y+dy<n+r: fn(x+dx,y+dy)
def stars(d,m,n):
    r=np.random.default_rng(11); pts=[]
    while len(pts)<34:
        x,y=r.uniform(0,n,2)
        if all(min(abs(x-a),n-abs(x-a))**2+min(abs(y-b_),n-abs(y-b_))**2>135**2 for a,b_ in pts): pts.append((x,y))
    for k,(x,y) in enumerate(pts):
        c=[(120,140,176),(196,188,160),(92,112,152)][k%3]; s=r.uniform(16,30)
        def star(X,Y): P=[(X+cos(a*pi/5-pi/2+k)*(s if a%2==0 else s*.45),Y+sin(a*pi/5-pi/2+k)*(s if a%2==0 else s*.45)) for a in range(10)]; d.polygon(P,fill=c); m.polygon(P,fill=255)
        def plan(X,Y):
            for q,f in ((d,c),(m,255)): q.ellipse([X-s,Y-s,X+s,Y+s],fill=f)
            for q,f in ((d,tuple(int(v*.82) for v in c)),(m,140)): q.ellipse([X-1.7*s,Y-.35*s,X+1.7*s,Y+.35*s],outline=f,width=5)
        wrap(plan if k%5==0 else star,x,y,60,n)
paper('sr_stars',(68,86,124),stars)
def stripe(d,m,n):
    for k in range(8):
        x=k*128; d.rectangle([x,0,x+62,n],fill=(176,158,122)); d.rectangle([x+66,0,x+69,n],fill=(196,166,104)); d.rectangle([x+121,0,x+124,n],fill=(196,166,104)); m.rectangle([x,0,x+62,n],fill=170)
        for j in range(8): 
            X,Y=x+95,j*128+(64 if k%2 else 0)
            for a in range(6): 
                p=[(X+cos(a*pi/3+t)*rr,Y+sin(a*pi/3+t)*rr) for t,rr in ((0,18),(.35,8),(-.35,8))]; d.polygon([p[0],p[1],(X,Y),p[2]],fill=(150,112,74)); m.polygon([p[0],p[1],(X,Y),p[2]],fill=255)
paper('sr_stripe',(200,184,148),stripe)
def leaf(d,m,n):
    for k in range(6):
        for j in range(6):
            X,Y=(k+.5*(j%2))*n/6,j*n/6
            def f(X,Y):
                d.line([X,Y-70,X,Y+70],fill=(104,124,140),width=4); m.line([X,Y-70,X,Y+70],fill=255,width=4)
                for q in range(-2,3):
                    for s in (-1,1): bx=[X+(0 if s>0 else -40),Y+q*26-9,X+(40 if s>0 else 0),Y+q*26+7]; d.ellipse(bx,fill=(98,118,136)); m.ellipse(bx,fill=230)
            wrap(f,X,Y,90,n)
paper('sr_leaf',(72,90,108),leaf)
# gift paper, big letters for the clock, chalk pictures, brick wall
def gift(d,m,n):
    for k in range(-8,9): d.polygon([(k*128,0),(k*128+52,0),(k*128+52+n,n),(k*128+n,n)],fill=(198,92,84))
    for k in range(8):
        for j in range(8): X,Y=k*128+90,j*128+20; d.ellipse([X-9,Y-9,X+9,Y+9],fill=(236,204,120))
paper('sr_gift',(150,46,58),gift,150,.3)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SEG={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcfgd'}
for k in range(10):
    im=Image.new('RGBA',(160,256),(0,0,0,0)); d=ImageDraw.Draw(im); w=22; X0,X1,Y0,YM,Y1=30,130,24,128,232
    H=lambda y:[(X0+8,y),(X0+8+w/2,y-w/2),(X1-8-w/2,y-w/2),(X1-8,y),(X1-8-w/2,y+w/2),(X0+8+w/2,y+w/2)]; V=lambda x,a,c:[(x,a+8),(x+w/2,a+8+w/2),(x+w/2,c-8-w/2),(x,c-8),(x-w/2,c-8-w/2),(x-w/2,a+8+w/2)]
    P=dict(a=H(Y0),g=H(YM),d=H(Y1),f=V(X0,Y0,YM),b=V(X1,Y0,YM),e=V(X0,YM,Y1),c=V(X1,YM,Y1))
    for s,p in P.items(): d.polygon(p,fill=(255,176,70,255) if s in SEG[k] else (60,34,20,255))
    im.save(TEX+f'sr_dig{k}.png')
