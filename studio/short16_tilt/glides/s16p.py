import sys,subprocess,re
from PIL import Image,ImageDraw
W=int(sys.argv[1]); L=sys.argv[2:]
src=open('new/TiltStage.luau.txt').read(); F=[int(x) for x in re.search(r'E\.F = \{([\d,]+)\}',src).group(1).split(',')]
J=[]
for x in L:
    if '-' in x: a,b=map(int,x.split('-')); J+=[(c,(F[c-1]+F[c])//2) for c in range(a,b+1)]
    elif ':' in x: n,fs=x.split(':'); n=int(n); J+=[(n,F[n-1]+int(q)) for q in fs.split(',')]
    else: c=int(x); J+=[(c,F[c-1]+1),(c,(F[c-1]+F[c])//2),(c,F[c]-2)]
open('tt.luau','w').write(open('head16.luau').read()+'\n'.join(f'SHOT("c{n}",{f})' for n,f in J)+'\n')
r=subprocess.run(['python3','run.py','tt.luau','16'],capture_output=True,text=True); print(r.stdout[-2500:],r.stderr[-1500:])
if r.returncode: sys.exit(1)
r=subprocess.run(['node','shotp.mjs',str(W)],capture_output=True,text=True); print(r.stdout[-300:] if 'ERR' in r.stdout else '',r.stderr[-800:])
H=round(W*16/9); n=len(J); c=min(int(__import__("os").environ.get("COLS","8")),n); rows=(n+c-1)//c; o=Image.new('RGB',(c*W,rows*H))
for i,(m,f) in enumerate(J):
    a=Image.open(f'out/c{m}_{f}.jpg').resize((W,H)); d=ImageDraw.Draw(a)
    for y in (.25,.64,.72): d.line([0,H*y,W,H*y],fill=(255,255,0) if y==.25 else (0,255,255))
    d.text((4,4),f'{m} {f}',fill=(255,255,255)); o.paste(a,(i%c*W,i//c*H))
o.save('out/sheet.jpg',quality=85)
