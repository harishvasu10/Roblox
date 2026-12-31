"""contact sheet of filmed pictures: v2_eyes.py first last step out"""
import sys; sys.path.append(r"C:\Python313\Lib\site-packages")
from PIL import Image, ImageDraw
a,b,s=map(int,sys.argv[1:4]); R="SHORT14_FOLDER/"; L=list(range(a,b,s)); c=10; S=Image.new("RGB",(c*196,-(-len(L)//c)*350))
for i,n in enumerate(L):
    im=Image.open(R+f"frames_k2/{n:04d}.jpg"); im.draft("RGB",(225,400)); im=im.convert("RGB").resize((194,345)); d=ImageDraw.Draw(im); d.rectangle((0,0,32,13),fill=0); d.text((3,1),str(n),fill=(255,255,0)); S.paste(im,(i%c*196,i//c*350))
S.save(R+"look/"+sys.argv[4],quality=88)
