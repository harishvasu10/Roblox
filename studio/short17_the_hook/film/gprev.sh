# gprev.sh SHEET.jpg shot shot ... : one row per glide: last picture before, then 8 pictures of the first clip
O=$1; shift; python3 - "$@" <<'P'
import json,sys
A={}
for l in open('/tmp/f17/all.txt'): q=json.loads(l); A[int(q['f'])]=q
o=[]
for s in sys.argv[1:]:
    J={1026:1500,1055:2950,1075:4119}; X=[f for f in sorted(A) if int(A[f]['shot'])==int(s)%1000 and f>=J.get(int(s),0)]; f0=X[0]; n=min(len(X)-1,44)
    for i,f in enumerate([f0-1,f0]+[f0+round(n*k) for k in(.08,.16,.25,.36,.5,.7,1)]): q=dict(A[f]); q['tag']=f'{int(s):02d}_{i}'; o.append(q)
json.dump(o,open('/tmp/f17/d.json','w'))
P
rm -rf /tmp/f17/o; for i in 0 1 2 3; do node shot17.mjs /tmp/f17/d.json /tmp/f17/o 216 $i/4 & done; wait
python3 - $O <<'P'
import sys,glob; from PIL import Image
f=sorted(glob.glob('/tmp/f17/o/*.jpg')); m=[Image.open(x) for x in f]; w,h=m[0].size; S=Image.new('RGB',(9*(w+3),(len(f)+8)//9*(h+3)))
from PIL import ImageDraw
for i,x in enumerate(m): ImageDraw.Draw(x).text((4,4),f[i][-8:-4],fill='#fff'); S.paste(x,(i%9*(w+3),i//9*(h+3)))
S.save(sys.argv[1],quality=85); print(S.size)
P
