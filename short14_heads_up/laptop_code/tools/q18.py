import re, os
from PIL import Image, ImageDraw, ImageFont
O="SHORT14_FOLDER/look/page_review/"; h=open(O+"index.html",encoding="utf-8").read()
f=ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf",26); out=[]
for k in range(12):
    S=Image.new("RGB",(4*360,3*640),(20,20,24))
    for j in range(12):
        n=k*12+j+1; im=Image.open(O+f"c{n:03d}.jpg"); d=ImageDraw.Draw(im); w=d.textlength(str(n),font=f)+18; d.rounded_rectangle((8,8,8+w,46),8,fill=(12,14,24)); d.text((8+w/2,27),str(n),font=f,fill="white",anchor="mm"); S.paste(im,(j%4*360,j//4*640))
    S.save(O+f"clips_{k+1}.jpg",quality=84); out.append(f'<h3>Clips {k*12+1} to {k*12+12}</h3><img loading="lazy" class="w" src="clips_{k+1}.jpg" width="1440" height="1920" alt="Clips {k*12+1} to {k*12+12}">')
a=h.index("<h2>One picture per clip</h2>"); b=h.index("<h2>Every 36th picture</h2>"); h=h[:a]+"<h2>One picture per clip</h2>"+"".join(out)+h[b:]
x="every picture was compared with the one before and after it"; assert x in h; h=h.replace(x,"every picture was compared with its neighbours in the same clip")
open(O+"index.html","w",encoding="utf-8").write(h); fs=set(re.findall(r'src="([^"]+)"',h)); print(len(fs),[q for q in fs if not os.path.exists(O+q)],round(sum(os.path.getsize(O+q) for q in fs)/1e6,1),"MB")
