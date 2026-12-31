"""Studio shows SkyboxLf at +X and SkyboxRt at -X, and the top the other way up: bf4 -> bf5."""
import os
from PIL import Image
D=os.environ['LOCALAPPDATA']+'/Roblox/Versions/version-f5b76192db064e09/content/bubbleboy/'
for n in ('night','day','dawn'):
    for k in ('Up','Dn','Bk','Ft','Lf','Rt'):
        if not os.path.exists(D+f'bf4_{n}_{k}.png'): print('no',n,k); continue
        im=Image.open(D+f'bf4_{n}_{dict(Lf="Rt",Rt="Lf").get(k,k)}.png').convert('RGB')
        if k in ('Up','Dn'): im=im.transpose(Image.FLIP_TOP_BOTTOM)
        im.save(D+f'bf5_{n}_{k}.png')