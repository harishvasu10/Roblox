# strip.sh DIR OUT.jpg clip... : 9 pictures over the first ~32 of each clip, plus last picture of the clip before (the glide, real film)
D=$1; O=$2; shift 2; rm -rf /tmp/st; mkdir -p /tmp/st
for n in "$@"; do ( p=$(printf %03d $((n-1))); c=$(printf %03d $n)
 ffmpeg -v error -y -sseof -0.2 -i $D/clip_$p.mp4 -vf scale=216:-1 -update 1 /tmp/st/${c}_0.png
 ffmpeg -v error -y -i $D/clip_$c.mp4 -vf "select='eq(n,0)+eq(n,4)+eq(n,8)+eq(n,12)+eq(n,16)+eq(n,20)+eq(n,26)+eq(n,34)',scale=216:-1" -vsync 0 -start_number 1 /tmp/st/${c}_%d.png ) & done; wait
python3 - $O "$@" <<'P'
import sys,os
from PIL import Image,ImageDraw
N=sys.argv[2:]; S=None
for i,n in enumerate(N):
    for j in range(9):
        p=f'/tmp/st/{int(n):03d}_{j}.png'
        if not os.path.exists(p): continue
        m=Image.open(p).convert('RGB'); w,h=m.size
        if S is None: S=Image.new('RGB',(9*(w+3),len(N)*(h+3)))
        ImageDraw.Draw(m).text((4,4),f'{n}.{j}',fill='#ff0'); S.paste(m,(j*(w+3),i*(h+3)))
S.save(sys.argv[1],quality=85)
P
