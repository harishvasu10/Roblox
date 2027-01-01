#!/bin/bash
# go.sh "2,22,44" SHEET.jpg [us]: data + pictures (4 at once) + sheet with the framing lines
cd /mnt/project-files/short20/film; python3 run17.py "$1" x $3; rm -rf /tmp/f17/o; for i in 0 1 2 3; do node shot17.mjs /tmp/f17/d.json /tmp/f17/o ${W:-270} $i/4 & done; wait
python3 - "$2" <<'P'
import sys,glob,math; from PIL import Image,ImageDraw
fs=sorted(glob.glob('/tmp/f17/o/*.jpg')); n=len(fs); 
if n:
    ims=[Image.open(f) for f in fs]; w,h=ims[0].size; c=min(n,9 if n>12 else 6); S=Image.new('RGB',(c*(w+4),math.ceil(n/c)*(h+4)))
    for i,m in enumerate(ims):
        d=ImageDraw.Draw(m)
        for y,k in((.25,'#ff0'),(.5,'#0ff'),(.64,'#f80'),(.72,'#f80'),(.75,'#ff0')): d.line((0,h*y,w,h*y),fill=k)
        d.line((w/2,0,w/2,h),fill='#0ff'); d.text((3,3),fs[i].split('/')[-1][:-4],fill='#fff'); S.paste(m,(i%c*(w+4),i//c*(h+4)))
    S.save(sys.argv[1],quality=88); print(S.size)
P
