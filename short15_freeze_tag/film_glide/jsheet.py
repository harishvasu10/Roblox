import json,subprocess,sys
from PIL import Image,ImageDraw
sys.path.insert(0,'/tmp/rm'); import rooms15 as R
src,out=sys.argv[1:3]; B=[int(b) for b in sys.argv[3].split(',')]; off=[int(o) for o in (sys.argv[4] if len(sys.argv)>4 else '-12,-8,-5,-2,0,2,5,8,12,18').split(',')]
d={int(x['tag']):x for x in json.load(open(src)) if x['tag'].isdigit()}
L=[]
for b in B:
    for o in off:
        x=dict(d[min(4772,b+o)]); x['tag']=f'g{b+o}'
        if x['place'][0]=='freezer': x['fd']=R.fdoors(x['place'][2] or {},x['place'][1])
        L.append(x)
P=[]
for j in range(4): json.dump(L[j::4],open(f'm{j}.json','w'),default=lambda v:v.tolist()); P.append(subprocess.Popen(['node','/tmp/pv/shotp.mjs',f'/tmp/f15/m{j}.json','/tmp/pv/rx','270',str(8140+j)]))
[p.wait() for p in P]
n=len(off); I=Image.new('RGB',(n*166,len(B)*296))
for k,x in enumerate(L):
    im=Image.open(f"/tmp/pv/rx/{x['tag']}.jpg").resize((164,292));g=ImageDraw.Draw(im);g.line([0,73,164,73],fill='#f33');g.text((3,3),x['tag'][1:]+f" s{x['shot']}",fill='white');I.paste(im,(k%n*166,k//n*296))
I.save(out,quality=85)
