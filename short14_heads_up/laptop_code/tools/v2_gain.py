"""python v2_gain.py : finds the steps of Studio's exposure (whole picture the same factor brighter or darker) and writes look/gain.json {picture: factor}"""
import numpy as np, json, os
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
R=r"SHORT14_FOLDER"+"\\"
S=[c["startFrame"] for c in json.load(open(R+"kit/studio_brief/butterfingers_full_clips.json",encoding="utf-8"))]+[5070]
def L(f):
    im=Image.open(R+f"frames_v2/{f:04d}.jpg"); im.draft("RGB",(225,400)); return np.asarray(im.convert("RGB").resize((90,160),Image.BOX),np.float32)
with ThreadPoolExecutor(8) as ex: P=list(ex.map(L,range(5070)))
cl=np.searchsorted(S,np.arange(5070),side="right")
rows=[]
for f in range(1,5070):
    a,b=P[f-1],P[f]; ok=(a>12)&(a<225)&(b>12)&(b<225)
    r=np.log(np.where(ok,b,1)/np.where(ok,a,1)); q=[]
    for y in range(4):
        for x in range(3):
            m=ok[y*40:y*40+40,x*30:x*30+30]; v=r[y*40:y*40+40,x*30:x*30+30][m]
            if v.size>300: q.append(float(np.median(v)))
    q=np.array(q) if q else np.zeros(1); rows.append((f,int(cl[f]),float(np.median(q)),float(np.percentile(q,20)),float(np.percentile(q,80))))
json.dump(rows,open(R+"look/gain_rows.json","w"))
A=np.array([r[2] for r in rows]); same=np.array([r[0] not in S for r in rows]); h,e=np.histogram(A[same],np.arange(-.12,.121,.01))
for c,x in zip(h,e): print(f"{x:+.2f} {c}")
st=[r for r in rows if r[0] not in S and abs(r[2])>.04]; print(len(st)); print(" ".join(f"{r[0]}/{r[1]}:{r[2]:+.3f}({r[3]:+.2f},{r[4]:+.2f})" for r in st))
