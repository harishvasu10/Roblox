import glob,os,re
from PIL import Image
R=r"SHORT14_FOLDER"+"\\"
L=sorted(glob.glob(R+"frames_v2\\*.jpg"),key=os.path.getmtime); bad=[]
for p in L[-400:]:
    try: im=Image.open(p); im.load(); assert im.size==(1800,3200)
    except Exception as e: bad.append((p[-8:],str(e)[:50]))
for p in L[:-400]:
    b=open(p,"rb"); b.seek(-2,2)
    if b.read()!=b"\xff\xd9": bad.append((p[-8:],"end"))
print("bad",bad)
h={int(p[-8:-4]) for p in L}; m=[i for i in range(5070) if i not in h]; r=[]
for i in m:
    if r and r[-1][1]==i-1: r[-1][1]=i
    else: r.append([i,i])
print("missing",len(m),r[:80])
