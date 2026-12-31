from PIL import Image
import os
R="SHORT14_FOLDER/"; o=Image.new("RGB",(1800,900))
for i,k in enumerate(("T1","T2","T3")):
    im=Image.open(R+f"thumb_aw/{k}.png").convert("RGB"); print(im.size, "edges", [im.getpixel(p) for p in ((3,1600),(1852,1600),(900,3),(900,3292))]); im=im.resize((2160,3840),Image.LANCZOS)
    for q,ss in ((95,0),(95,2),(93,2),(90,2)):
        im.save(R+f"review_page/thumb_{k}.jpg",quality=q,subsampling=ss,optimize=True)
        if os.path.getsize(R+f"review_page/thumb_{k}.jpg")<4000000: break
    print(k,q,ss,os.path.getsize(R+f"review_page/thumb_{k}.jpg")); o.paste(im.crop((640,1720,1540,2620)).resize((600,600)),(i*600,0)); o.paste(im.resize((169,300)),(i*600+200,600))
o.save(R+"f5.jpg",quality=92)
h=open(R+"tools/index_full.html",encoding="utf-8").read()
s='<!--thumb-->\n<main class="film">\n<h2>Pictures for the thumbnail</h2><p>Clean pictures without words. The big words come on top next.</p>\n</main>\n<main>\n'+"".join(f'<figure><img src="thumb_{k}.jpg" alt="{t}"><figcaption><b>{k}</b>{t}</figcaption></figure>\n' for k,t in (("T1","The door is about to bite"),("T2","Between both doors"),("T3","The 0 / 100 test")))+"</main>\n<!--/thumb-->\n"
if "<!--thumb-->" not in h: h=h.replace("<!--final-->",s+"<!--final-->",1)
assert "<!--thumb-->" in h
for q in (R+"tools/index_full.html",R+"review_page/index.html"): open(q,"w",encoding="utf-8",newline="\n").write(h)
