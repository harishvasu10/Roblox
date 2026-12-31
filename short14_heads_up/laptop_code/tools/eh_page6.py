"""private page for version 2: new film in 14 parts, then only the changed clips"""
import json, html, os, shutil
from PIL import Image, ImageDraw, ImageFont
R="SHORT14_FOLDER/"; O=R+"look/page_review2/"; os.makedirs(O,exist_ok=True)
C=json.load(open(R+"kit/egg_hunt_full_clips.json",encoding="utf-8")); C=C if isinstance(C,list) else C["clips"]
CH=[*range(33,39),61,96,97,*range(129,140)]; f=ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf",22); sh=[]
G=[("Clips 33 to 38",range(33,39)),("Clips 61, 96 and 97",(61,96,97)),("Clips 129 to 134",range(129,135)),("Clips 135 to 139",range(135,140))]
for k,(t,L) in enumerate(G,1):
    L=list(L); S=Image.new("RGB",(4*300,len(L)*560),(20,20,24))
    for j,n in enumerate(L):
        c=C[n-1]; a,b=c["startFrame"],c["endFrame"]
        for i in range(4):
            q=a+int((b-1-a)*(.04+.94*i/3)); im=Image.open(R+f"film/review/{q:05d}.jpg").convert("RGB").resize((300,533),Image.LANCZOS); S.paste(im,(i*300,j*560+27))
        ImageDraw.Draw(S).text((8,j*560-2),f"{n}   {c['text']}",font=f,fill="white")
    S.save(O+f"changed_{k}.jpg",quality=85); sh.append(f'<h3>{t}</h3><img loading="lazy" class="w" src="changed_{k}.jpg" width="{S.width}" height="{S.height}" alt="{t}, four pictures of each clip">')
v=[]
for k in range(1,15): shutil.copy(R+f"look/review2_{k}.mp4",O+f"part{k}.mp4"); v.append(f'<figure><video controls playsinline preload="metadata" src="part{k}.mp4" width="360" height="640"></video><figcaption><b>Part {k}</b></figcaption></figure>')
css=open(R+"look/page_review/index.html",encoding="utf-8").read().split("<style>")[1].split("</style>")[0]
open(O+"index.html","w",encoding="utf-8").write(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Egg Hunt: review video, version 2</title>
<meta name="claude:search" content="Egg Hunt Short 13, review video version 2 in 14 parts, changed clips 33 to 38, 61, 96, 97, 129 to 139">
<style>{css}</style></head><body><main>
<h1>Egg Hunt: review video, version 2</h1>
{open(R+"look/review2_notes.html",encoding="utf-8").read()}
<h2>The video</h2><div class="g">{"".join(v)}</div>
<h2>The changed clips, four pictures of each</h2>{"".join(sh)}
</main></body></html>"""); print(len(v),[(x,os.path.getsize(O+x)//1024) for x in sorted(os.listdir(O))])