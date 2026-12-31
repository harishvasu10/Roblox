"""private page with the stills of the fixed clips -> look/page7"""
import os, json
from PIL import Image
R="SHORT14_FOLDER/"; O=R+"look/page7/"; os.makedirs(O,exist_ok=True)
C={c["n"]:c for c in json.load(open(R+"kit/egg_hunt_full_clips.json",encoding="utf-8"))}
G=[("The story now shows its line",[
(1849,"He holds the basket himself, one red egg in it. Other children wait in line behind him."),(1900,"The claw reaches over from the house and taps the egg. All five eyes stay free."),(1912,"The egg is safe, he smiles."),
(2215,"The boards of the house are already behind the window, a claw tip comes down the glass."),(2236,"One orange eye fills the window."),
(3956,"The birdhouse stands and looks at us: two eyes, door, roof. It falls over only in the last moments."),(3987,"It is turned so that part of its face is seen."),(4015,"It knocks: its little door claps twice while it bows."),
(4079,"Side windows, the gaps round the doors, the cracks above and the boxes are lit."),(4140,"The baby runs in."),
(4451,"Two rows of nests with children on both sides, he is small at the left."),(4602,"The belly sits down on the children."),(4632,"Only faces, shoulders and hands look out, and it wiggles."),
(1795,"No tree in front of the monster, all five eyes are on him."),(1222,"The henhouse on the hill is bigger and lies in moonlight."),(1246,"The same shot, closer."),
(2996,"Brock is turned to us."),(3076,"His sleeves are no longer pure white."),(3119,"The eggs are poured in."),(3569,"Mom is scared with open eyes, his hand goes to hers."),
(4562,"The slide comes from behind and ends in the nest, it no longer cuts through Ruby."),(4512,"Feet stay inside the nest."),(4535,"The same shot.")]),
("Look",[(812,"The red bag is gone."),(1567,"Fence, hedges, houses and trees behind the park."),(1287,"Windows warm and clear."),(1333,"The waving shadow can be read."),
(2470,"Frame and sill are no longer pure white."),(2547,"The same window over Mom's shoulder."),(3625,"The hall is brighter, its length is seen."),(1154,"The lid hangs at the side, the eyes are free."),(1185,"The same shot.")])]
A=[f for _,l in G for f,_ in l]; per=12; h=""
for s in range(0,len(A),per):
    im=Image.new("RGB",(2160,1280))
    for k,f in enumerate(A[s:s+per]): im.paste(Image.open(R+f"film/f1/{f:05d}.jpg").convert("RGB").resize((360,640),Image.LANCZOS),((k%6)*360,(k//6)*640))
    im.save(O+f"f{s//per+1}.jpg",quality=84)
i=0
for t,l in G:
    h+=f"<h2>{t}</h2><div class=g>"
    for f,d in l:
        n=max(c for c in C if C[c]["startFrame"]<=f); k=i%per
        h+=f'<figure><div class=p role=img aria-label="Clip {n}" style="background-image:url(f{i//per+1}.jpg);background-position:{(k%6)*20}% {(k//6)*100}%"></div><figcaption><b>Clip {n}</b> <q>{C[n]["text"]}</q><br>{d}</figcaption></figure>'; i+=1
    h+="</div>"
open(O+"index.html","w",encoding="utf-8").write('''<!DOCTYPE html><html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Egg Hunt: the fixed clips</title><meta name="claude:search" content="Egg Hunt Short 13 stills of the fixed clips"><style>
:root{--b:#faf7f1;--t:#26211c;--m:#6b6259}@media(prefers-color-scheme:dark){:root{--b:#191613;--t:#f1ebe2;--m:#aaa096}}body{margin:0;background:var(--b);color:var(--t);font:16px/1.45 system-ui,sans-serif}main{max-width:1180px;margin:auto;padding:28px 18px 60px}h1{font-size:28px;margin:0 0 6px}h2{font-size:20px;margin:34px 0 12px}p{max-width:68ch;color:var(--m);margin:0}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:20px 14px}figure{margin:0}.p{width:100%;aspect-ratio:9/16;background-size:600% 200%;border-radius:6px}figcaption{font-size:14px;margin-top:7px;color:var(--m)}figcaption b,q{color:var(--t)}</style></head><body><main><h1>The fixed clips</h1><p>Small test pictures from Roblox Studio, taken before filming at full size. The final pictures are sharper. Captions are not in yet.</p>'''+h+"</main></body></html>")
print(i,sum(os.path.getsize(O+x) for x in os.listdir(O))//1024,"KB",os.listdir(O))
