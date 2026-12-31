import json,subprocess,sys
from PIL import Image
c=json.load(open("SHORT14_FOLDER/source/eh_captions.json",encoding="utf-8"))
col=[q for q in c if q["color"]!="#FFFFFF"]; seen={}; L=[]
for q in col: seen.setdefault(q["color"],[]).append(q)
for k,v in seen.items(): L+=v[::max(1,len(v)//4)][:4]
w=[q for q in c if q["color"]=="#FFFFFF"]; L+=sorted(w,key=lambda q:-len(q["text"]))[:4]+[w[i] for i in (5,150,300,420,500,560,600)]
fr=sorted(int((q["start"]+q["end"])*15) for q in L); fr=[f for f in fr if not(1673<=f<1767 or 2241<=f<2297 or 4404<=f<4483)]
print(fr,[ (q["text"],q["color"]) for q in L]); P="SHORT14_FOLDER/look/make_test.jpg"; o=[]
for i in range(0,len(fr),9):
    subprocess.run([sys.executable,"eh_make.py","review","0","4924","x","test",",".join(map(str,fr[i:i+9]))],check=True); o.append(Image.open(P).convert("RGB"))
S=Image.new("RGB",(1872,len(o)*370))
for k,im in enumerate(o): S.paste(im.resize((im.width*370//640,370),Image.LANCZOS),(0,k*370))
S.save(P.replace("make_test","caps"),quality=93)
