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
