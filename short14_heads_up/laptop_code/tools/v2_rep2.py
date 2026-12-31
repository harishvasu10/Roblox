import sys; sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image
R="SHORT14_FOLDER/"
S=Image.new("RGB",(1500,900))
for i,n in enumerate((2050,2058)):
    a,b=[Image.open(f"{R}{d}/{n}.jpg").convert("RGB").resize((250,444)) for d in ("frames_k2","look/rep")]
    d=np.clip(np.abs(np.asarray(a,int)-np.asarray(b,int))*6,0,255).astype("uint8")
    for k,x in enumerate((a,b,Image.fromarray(d))): S.paste(x,((i*3+k)*250,0))
S=Image.new("RGB",(1500,800)); a=Image.open(R+"frames_k2/2050.jpg"); b=Image.open(R+"look/rep/2050.jpg"); w,h=a.size
for k,x in enumerate((a,b)): S.paste(x.crop((int(w*.28),int(h*.27),int(w*.7),int(h*.27+w*.42))).resize((748,748)),(k*750,0))
S.save(R+"look/rep2.jpg")
