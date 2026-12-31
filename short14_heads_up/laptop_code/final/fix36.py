import json,os
from PIL import Image
R='SHORT14_FOLDER/'
import re
t=open(R+'src/Data14.luau',encoding='utf8').read(); m=re.search(r'shots=\{(.*?)\}\s*[,\n]\s*\w+\s*=',t,re.S); S=[(int(float(a)),int(float(b))) for a,b in re.findall(r'\{(\d+(?:\.\d+)?),\s*(\d+(?:\.\d+)?)',t)]
c=[x for x in S if x[0]<=1100<x[1]]; print(c[:3]); a,b=1098,c[0][1]; assert c[0][0]<=1098 and 1140<b<1170,(c)
os.makedirs(R+'film/k4fix',exist_ok=True)
for n in range(a,b):
    q=Image.open(R+'film/k4/%05d.jpg'%n); W,H=q.size; q.crop((0,0,round(W*.936),round(H*.936))).resize((W,H),Image.LANCZOS).save(R+'film/k4fix/%05d.jpg'%n,quality=96,subsampling=2)
print('fixed',a,b-1)
