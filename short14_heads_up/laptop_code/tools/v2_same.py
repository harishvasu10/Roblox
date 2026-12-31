"""(Blender's python) v2_same.py [film | pieces n,n,...] : EVERY picture of the finished film (or pieces) against the filmed picture of the same number, upper 58 % (above the captions).
Lists pictures that differ, and says if a neighbour picture would fit better (= shifted or old picture)."""
import sys, json, subprocess, time
sys.path.append(r"C:\Python313\Lib\site-packages")
import guard; guard.start("same", 15, 1.5, 9)
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
R="SHORT14_FOLDER/"; CC="HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; W,H=108,192; K=112
B=[0,275,518,764,1020,1287,1549,1791,2050,2320,2584,2868,3123,3382,3655,3899,4148,4389,4632,4893,5229]
def dec(f):
    r=subprocess.run([CC,"-v","error","-hwaccel","qsv","-hwaccel_output_format","qsv","-c:v","h264_qsv","-i",f,"-map","0:v","-vf","hwdownload,format=nv12,scale=108:192:flags=area:in_color_matrix=bt709:in_range=tv,format=rgb24","-f","rawvideo","-"],capture_output=True)
    return np.frombuffer(r.stdout,np.uint8).reshape(-1,H,W,3)[:,:K].astype(np.int16)
def src(i): im=Image.open(f"{R}frames_k2/{i:04d}.jpg"); return np.asarray(im.convert("RGB").resize((W,H),Image.BOX))[:K].astype(np.int16)
def check(f,a,n):
    A=dec(f); assert len(A)==n,(f,len(A),n)
    with ThreadPoolExecutor(4) as ex: O=np.stack(list(ex.map(src,range(a,a+n))))
    A=A-A.mean((1,2,3),keepdims=True); O=O-O.mean((1,2,3),keepdims=True); d=np.array([np.abs(A[i]-O[i]).mean() for i in range(n)]); bad=[]
    for i in range(n):
        nb=[np.abs(A[i]-O[j]).mean() for j in (i-1,i+1) if 0<=j<n]
        if d[i]>4 or min(nb)<d[i]-.05: bad.append((a+i,round(float(d[i]),2),round(float(min(nb)),2)))
    return round(float(d.mean()),2),round(float(d.max()),2),bad
t=time.time(); a=sys.argv[1]
if a=="pieces":
    for n in map(int,sys.argv[2].split(",")): print("piece",n,B[n],B[n+1]-1,*check(f"{R}look/seg4k/{n:02d}.mp4",B[n],B[n+1]-B[n]),round(time.time()-t),"s",flush=True)
else: print("film",*check(a,0,5229),round(time.time()-t),"s")
