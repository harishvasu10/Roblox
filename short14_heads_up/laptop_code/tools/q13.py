from PIL import Image, ImageDraw
import os
R="SHORT14_FOLDER/film/"
L=[("review",2120),("review_aside_repairs2",2120),("h1",2110),("review",2150),("review",2166),("review",2200),("review_aside_repairs2",2200),("review",2320),("review_aside_repairs2",2320),("review",2462),("review",2582),("review",3010),("review",4625),("review",4460)]
S=Image.new("RGB",(7*266,2*473))
for i,(d,f) in enumerate(L):
    p=R+f"{d}/{f:05d}.jpg"
    if not os.path.exists(p): continue
    im=Image.open(p).convert("RGB").resize((266,473),Image.LANCZOS); ImageDraw.Draw(im).text((6,6),f"{d[-9:]} {f}",fill="yellow"); S.paste(im,((i%7)*266,(i//7)*473))
S.save(R+"../look/rp.jpg",quality=92)
