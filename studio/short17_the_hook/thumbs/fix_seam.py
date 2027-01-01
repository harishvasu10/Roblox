# removes the hard edge between the plain light band and the dark sky in raw_2: the band becomes one smooth blue sky running into the dark
from PIL import Image,ImageFilter;import numpy as np
a=np.asarray(Image.open('raw_2_finger.png').convert('RGB')).astype('f4');H,W,_=a.shape;b=np.median(a[5:60,5:60].reshape(-1,3),0)
g=a.mean(2);e=int(np.abs(np.diff(a[:,:W//6].mean((1,2)))).argmax());print('seam',e/H)
m=np.clip(1-(np.abs(a-b).sum(2)-40)/70,0,1);m[e+1:]=0;d=np.median(a[e+6:e+40,:W//6].reshape(-1,3),0)
y=np.linspace(0,1,H);k=np.clip(y/(.50),0,1)[:,None];top=np.array([28,104,232.]);sky=top*(1-k)**1.3+d*(1-(1-k)**1.3)
S=np.repeat(sky[:,None],W,1);o=a*(1-m[...,None])+S*m[...,None]
dk=np.clip(1-(np.abs(a-d).sum(2)-30)/50,0,1);dk[:e+1]=0;dk*=np.clip((.56-y)/.2,0,1)[:,None];dk[:e+1]=0;o=o*(1-dk[...,None])+S*dk[...,None]
r=slice(e-14,e+16);f=np.asarray(Image.fromarray(o.clip(0,255).astype('u1')).filter(ImageFilter.GaussianBlur(1))).astype('f4')
ss=np.clip(1-(np.abs(o-S).sum(2)-60)/90,0,1)[...,None];z=np.zeros((H,1,1));z[r]=1;o=o*(1-ss*z)+S*ss*z
sk=np.abs(o-S).sum(2)<45;c=sk[e-14]&sk[e+16];o[e-13:e+16][:,c]=S[e-13:e+16][:,c]
Image.fromarray(o.clip(0,255).astype('u1')).save('raw_2_finger_sky.png')
