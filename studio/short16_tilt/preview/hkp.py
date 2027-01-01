import subprocess,sys
from PIL import Image,ImageDraw
J=[(h,int(f)) for a in sys.argv[2:] for h,fs in [a.split(':')] for f in fs.split(',')]; W=int(sys.argv[1])
open('tt.luau','w').write(open('head16.luau').read()+'\n'.join(f'SHOT("{h}",{f})' for h,f in J)+'\n')
r=subprocess.run(['python3','run.py','tt.luau','16'],capture_output=True,text=True); print(r.stdout[-2500:],r.stderr[-1500:])
if r.returncode: sys.exit(1)
r=subprocess.run(['node','shotp.mjs',str(W)],capture_output=True,text=True); print(r.stderr[-500:]); H=round(W*16/9); c=8; o=Image.new('RGB',(c*W,-(-len(J)//c)*H))
for i,(m,f) in enumerate(J):
    a=Image.open(f'out/{m}_{f}.jpg').resize((W,H)); d=ImageDraw.Draw(a)
    for y in (.25,.64,.72): d.line([0,H*y,W,H*y],fill=(255,255,0) if y==.25 else (0,255,255))
    d.text((4,4),f'{m} {f}',fill='white'); o.paste(a,(i%c*W,i//c*H))
o.save('out/sheet.jpg',quality=85)
