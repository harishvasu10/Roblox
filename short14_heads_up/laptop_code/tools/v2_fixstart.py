"""(Blender's python) v2_fixstart.py : repairs clip starts where the camera stood inside a wall.
Clip 138: pictures 4658-4664 were plain dark red. 4665-4671 are spread over 4658-4671 (motion interpolation), so the push starts slowly.
Clip 92: picture 3092 was plain grey, it becomes 3093. The wrong pictures go to frames_k2_old_4658, nothing is deleted."""
import os, shutil, subprocess, sys
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/"; D = R + "frames_k2/"; O = R + "frames_k2_old_4658/"; W = R + "look/fix138/"; CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"
os.makedirs(O, exist_ok=True); os.makedirs(W, exist_ok=True)
assert not os.listdir(O), "done already"
subprocess.run([CC, "-y", "-v", "error", "-framerate", "15", "-start_number", "4665", "-i", D + "%04d.jpg", "-frames:v", "15", "-vf", "trim=end_frame=9,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none", "-q:v", "1", "-start_number", "0", W + "%02d.png"], check=True)
print(sorted(os.listdir(W)))
for k in [3092] + list(range(4658, 4672)): shutil.copy2(D + f"{k:04d}.jpg", O + f"{k:04d}.jpg")
shutil.copy2(O + "../frames_k2/3093.jpg", D + "3092.jpg")
for j in range(14):  # new picture j shows the moment 4665 + j / 2; whole moments stay the filmed picture
    dst = D + f"{4658 + j:04d}.jpg"
    if j % 2 == 0: shutil.copy2(O + f"{4665 + j // 2:04d}.jpg", dst)
    else: Image.open(W + f"{j:02d}.png").convert("RGB").save(dst, "JPEG", quality=97, subsampling=2)
S = Image.new("RGB", (8 * 300, 2 * 533)); p = None
for i, k in enumerate(range(4657, 4673)):
    im = Image.open(D + f"{k:04d}.jpg").convert("RGB"); a = np.asarray(im.resize((450, 800))).astype(float); print(k, im.size, "diff", None if p is None else round(float(np.abs(a - p).mean()), 2)); p = a
    t = im.resize((300, 533)); ImageDraw.Draw(t).text((6, 6), str(k), fill=(255, 0, 0)); S.paste(t, (i % 8 * 300, i // 8 * 533))
S.save(R + "look/fix138.jpg", quality=90)
