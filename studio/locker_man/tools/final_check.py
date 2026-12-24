import re,subprocess,os
from PIL import Image
R="C:/Users/Admin/Downloads/roblox_studio_locker_man/"
src=open("lm_review.py",encoding="utf-8-sig").read()
print([l for l in src.splitlines() if "ffmpeg" in l.lower()][:4])
X=R+"captions_kit/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe"
for f in ("locker_man_review_v2.mp4","locker_man_review_v2_phone.mp4"):
    r=subprocess.run([X,"-i",R+f,"-map","0:v","-c","copy","-f","null","-"],capture_output=True,text=True,errors="replace").stderr
    print(f,[l.strip()[:150] for l in r.splitlines() if "Stream #0" in l and "->" not in l or "Duration" in l][:3],re.findall(r"frame=\s*(\d+)",r)[-1])
    r=subprocess.run([X,"-i",R+f,"-map","0:a","-af","volumedetect","-f","null","-"],capture_output=True,text=True,errors="replace").stderr
    print(re.findall(r"(mean_volume.*|max_volume.*)",r))
s=Image.new("RGB",(400*7,711))
for k,t in enumerate((1.5,20,40,74,84.4,135,165)):
    subprocess.run([X,"-v","error","-y","-ss",str(t),"-i",R+"locker_man_review_v2.mp4","-frames:v","1","-vf","scale=400:711",R+"z_1.png"],check=True); s.paste(Image.open(R+"z_1.png"),(400*k,0))
s.save(R+"z_final.jpg",quality=90)
p="review2_weak.txt"; t=open(p,encoding="utf-8-sig").read()
for a,b in (("Clip 65 |","Clip 64 | the kid he grabs is only a dark shape.\n"),("Clips 90 and 100","Clip 75 | the nine kids are very small.\nClip 76 | the tip of one claw may touch the floor for a moment.\nClips 87 and 106 | Lag is small on purpose, to show how alone he is.\n")):
    if b not in t: t=t.replace(a,b+a,1)
open(p,"w",encoding="utf-8").write(t)
