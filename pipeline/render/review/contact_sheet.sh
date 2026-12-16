#!/bin/bash
# usage: contact_sheet.sh outdir "t0 t1 step"  (seconds; 63 stills per sheet, labelled with time; PAGE=web/x.html to change page)
cd "$(dirname "$0")/../.."
O=$1; rm -rf $O; mkdir -p $O
python3 - "$O" "$2" <<'PY'
import sys
o,(a,b,st)=sys.argv[1],map(float,sys.argv[2].split())
fr=[]; t=a
while t<b: fr.append(str(round(t*30))); t+=st
for w in range(4): open(f'{o}/l{w}','w').write(','.join(fr[w::4]))
PY
for w in 0 1 2 3; do node render/stills.mjs ${PAGE:-web/short04.html} $O --scale 0.25 --frames $(cat $O/l$w) > $O/log$w 2>&1 & done
wait
python3 - "$O" <<'PY'
import sys,glob
from PIL import Image, ImageDraw
o=sys.argv[1]; fs=sorted(glob.glob(o+'/s_*.png')); W,H=135,240
for k in range(0,len(fs),63):
    ch=fs[k:k+63]; cols=9; rows=(len(ch)+cols-1)//cols
    sh=Image.new('RGB',(cols*W,rows*H)); d=ImageDraw.Draw(sh)
    for i,f in enumerate(ch):
        x,y=(i%cols)*W,(i//cols)*H; sh.paste(Image.open(f).convert('RGB').resize((W,H)),(x,y)); n=int(f[-8:-4]); d.text((x+3,y+3),f"{n/30:.1f}",fill='yellow')
    sh.save(f'{o}/sheet{k//63}.jpg',quality=85)
print(len(fs))
PY
grep -il "error" $O/log* | head
