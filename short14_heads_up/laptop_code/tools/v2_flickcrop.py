"""look at the worst flicker blocks: v2_flickcrop.py folder out n,n,n  -> rows: picture before, the picture, picture after, cut at the block with most neighbours flagged"""
import sys; sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image
import v2_flick4 as V
R=V.R; d,out=sys.argv[1:3]; L=[int(x) for x in sys.argv[3].split(",")]; S=Image.new("RGB",(4*380,len(L)*380))
for r,n in enumerate(L):
    p,c,q=[V.load(d,n+k) for k in (-1,0,1)]; f=np.minimum(V.diff(c,p),V.diff(c,q))-1.15*V.diff(p,q); f[f<0]=0
    for by,bx in np.argwhere(f>4): f[by,bx]=min(f[by,bx],V.found(c,p,by,bx),V.found(c,q,by,bx))
    m=(f>7).astype(float); k=sum(np.roll(m,(a,b),(0,1)) for a in range(-3,4) for b in range(-3,4)); by,bx=np.unravel_index(k.argmax(),k.shape)
    im=[Image.open(f"{R}{d}/{n+j:04d}.jpg") for j in (-1,0,1)]; W,H=im[0].size; s=W//3; X=int(min(max(0,(bx+.5)/28*W-s/2),W-s)); Y=int(min(max(0,(by+.5)/50*H-s/2),H-s))
    for j in range(3): S.paste(im[j].crop((X,Y,X+s,Y+s)).resize((376,376)),(j*380,r*380))
    M=im[1].resize((214,376)).convert("L").convert("RGB"); a=np.asarray(M).copy(); mm=np.asarray(Image.fromarray((m*255).astype("uint8")).resize((214,376),0))>0; a[mm]=[255,0,0]; S.paste(Image.fromarray(a),(3*380,r*380)); print(n,int(m.sum()),round(bx/28,2),round(by/50,2))
S.save(R+"look/"+out)
