import sys; sys.path.append(r"C:\Python313\Lib\site-packages")
import json, glob
from PIL import Image, ImageDraw
R="SHORT14_FOLDER/"; D={}
for f in glob.glob(R+"look/small5_*.json"): D.update(json.load(open(f)))
L=[int(x) for x in sys.argv[2].split(",")]; S=Image.new("RGB",(4*330*2,-(-len(L)//2)*340)) 
for j,n in enumerate(L):
    b,y,x,w=D.get(str(n),[0,.5,.5,1]); X=min(max(int(x*1800)-320,0),1160); Y=min(max(int(y*3200)-320,0),2560)
    for k in range(4):
        try: im=Image.open(f"{R}frames_k2/{n-1+k:04d}.jpg").crop((X,Y,X+640,Y+640)).resize((326,326))
        except OSError: continue
        ImageDraw.Draw(im).text((4,4),f"{n-1+k} {b}/{w}",fill=(255,0,0)); S.paste(im,(j%2*1320+k*330,j//2*340))
S.save(R+"look/"+sys.argv[1],quality=90)
