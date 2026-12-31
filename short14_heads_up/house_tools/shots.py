import sys,subprocess,re
from PIL import Image,ImageDraw
W=int(sys.argv[1]); L=sys.argv[2:]
import os
src="".join(open("new/"+n+".luau.txt").read() for n in ("SamClips","RoomClips","StreetClips") if os.path.exists("new/"+n+".luau.txt")); T={k:(int(a),int(b)) for k,a,b in re.findall(r"(c\d+) = \{(\d+), (\d+)\}",src)}
J=[]
for x in L:
    if ':' in x: n,fs=x.split(':'); J+=[(n,int(f)) for f in fs.split(',')]
    else: a,b=T[x]; J+=[(x,a),(x,(a+b)//2),(x,b-1)]
open('tt.luau','w').write(open('head.luau').read()+'\n'.join(f'SHOT("{n}",{f})' for n,f in J)+'\n')
r=subprocess.run(['python3','run.py','tt.luau'],capture_output=True,text=True); print(r.stdout[-1500:],r.stderr[-1500:])
if r.returncode: sys.exit(1)
r=subprocess.run(['node','shot.mjs',str(W)],capture_output=True,text=True); print(r.stdout[-300:] if 'ERR' in r.stdout else '',r.stderr[-800:])
H=round(W*16/9); n=len(J); c=min(8,n); rows=(n+c-1)//c; o=Image.new('RGB',(c*W,rows*H))
for i,(m,f) in enumerate(J):
    a=Image.open(f'out/{m}_{f}.jpg').resize((W,H)); d=ImageDraw.Draw(a)
    for y in (.25,.653,.714): d.line([0,H*y,W,H*y],fill=(255,255,0) if y==.25 else (0,255,255))
    for x in (.42,.58): d.line([W*x,0,W*x,H],fill=(255,0,255))
    d.text((4,4),f'{m} {f}',fill=(255,255,255)); o.paste(a,(i%c*W,i//c*H))
o.save('out/sheet.jpg',quality=88)
