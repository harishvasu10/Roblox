"""python bf_burn.py <frames> : burnt white areas per clip (middle and end picture), biggest first; sheet of the worst -> look/v2_burn.jpg"""
import json, sys
from PIL import Image, ImageChops, ImageFilter, ImageDraw
R="SHORT14_FOLDER/"
J=json.load(open(R+"kit/studio_brief/butterfingers_full_clips.json",encoding="utf-8")); S=[c["startFrame"] for c in J]+[5070]
o=[]
for n in range(int(sys.argv[2]),int(sys.argv[3])+1):
    for k in (.1,.5,.95):
        f=S[n-1]+int((S[n]-S[n-1]-1)*k); im=Image.open(R+f"{sys.argv[1]}/{f:04d}.jpg").convert("RGB").resize((540,960)); r,g,b=im.split()
        m=ImageChops.darker(ImageChops.darker(r,g),b).point(lambda v:255 if v>=250 else 0).filter(ImageFilter.MinFilter(5)); o.append((m.histogram()[255],n,f,m.getbbox()))
o.sort(reverse=True); seen=[];
for q in o:
    if q[1] not in [s[1] for s in seen]: seen.append(q)
print([(q[1],q[0]) for q in seen if q[0]>150])
W,H=270,480; L=seen[:32]; sh=Image.new("RGB",(W*8,H*4))
for i,q in enumerate(L):
    im=Image.open(R+f"{sys.argv[1]}/{q[2]:04d}.jpg").resize((W,H)); d=ImageDraw.Draw(im); d.text((6,6),f"clip {q[1]}  {q[0]}",fill=(255,255,0)); sh.paste(im,(i%8*W,i//8*H))
sh.save(R+"look/v2_burn.jpg",quality=88)
