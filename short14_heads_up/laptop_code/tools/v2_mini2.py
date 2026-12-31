"""small copy of only the named clips, film time in the corner -> look/mini2_page/new.mp4"""
import sys, os, json, subprocess
sys.path.append(r"C:\Python313\Lib\site-packages")
from PIL import Image, ImageDraw, ImageFont
R="SHORT14_FOLDER/"; FF="HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; C=json.load(open(R+"kit/winner_pays_full_clips.json",encoding="utf-8")); C=C if isinstance(C,list) else C["clips"]
S=[c["startFrame"] for c in C]+[5229]; F=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",20)
p=subprocess.Popen([FF,"-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","432x768","-r","30","-i","-","-c:v","h264_qsv","-global_quality","25","-pix_fmt","nv12","-movflags","+faststart",R+"look/mini2_page/new.mp4"],stdin=subprocess.PIPE); m=0
for k in map(int,sys.argv[1].split(",")):
    print(k,S[k-1],S[k],f"film {S[k-1]/30:.1f}s at {m/30:.1f}s")
    for n in range(S[k-1],S[k]):
        im=Image.open(f"{R}frames_k2/{n:04d}.jpg"); im.draft("RGB",(432,768)); im=im.convert("RGB").resize((432,768),Image.BILINEAR); d=ImageDraw.Draw(im); d.rectangle((0,0,150,28),fill=(0,0,0)); d.text((6,3),f"{n//1800}:{n/30%60:05.2f}  c{k}",font=F,fill=(255,255,255)); p.stdin.write(im.tobytes()); m+=1
p.stdin.close(); print(p.wait(),m,os.path.getsize(R+"look/mini2_page/new.mp4"))
