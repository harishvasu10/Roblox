#!/bin/bash
# usage: stills_by_frame.sh outname "k1,k2,..." [query]  -> /tmp/st/outname.jpg sheet labelled F<frame> (PAGE=web/x.html to change page)
cd "$(dirname "$0")/../.."
o=${ST_DIR:-/tmp/st}/$1; rm -rf $o; mkdir -p $o
q=""; [ -n "$3" ] && q="--query $3"
timeout 600 node render/stills.mjs ${PAGE:-web/short04.html} $o --scale 0.4 --frames $2 $q >/dev/null 2>&1
python3 - "$o" <<'PY'
import sys,glob
from PIL import Image,ImageDraw
o=sys.argv[1]; fs=sorted(glob.glob(o+'/s_*.png'))
ims=[Image.open(f) for f in fs]; w,h=ims[0].size; n=len(ims); c=min(n,4); r=(n+c-1)//c
S=Image.new('RGB',(w*c,h*r))
for i,(f,im) in enumerate(zip(fs,ims)):
  d=ImageDraw.Draw(im); d.rectangle([0,0,110,22],fill=(0,0,0)); d.text((4,4),'F'+str(int(f[-8:-4])+1),fill=(255,255,0))
  S.paste(im,((i%c)*w,(i//c)*h))
S.save(o+'.jpg',quality=82)
PY
echo $o.jpg
