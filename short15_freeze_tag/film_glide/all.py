import sys,json,subprocess
from PIL import Image,ImageDraw
sys.path.insert(0,'/tmp/rm'); import rooms15 as R
src,out,step=sys.argv[1],sys.argv[2],int(sys.argv[3])
D=[x for x in json.load(open(src)) if x['tag'].isdigit()][::step]
for x in D:
    if x['place'][0]=='freezer': x['fd']=R.fdoors(x['place'][2] or {},x['place'][1])
P=[]
for j in range(4): json.dump(D[j::4],open(f'm{j}.json','w'),default=lambda v:v.tolist()); P.append(subprocess.Popen(['node','/tmp/pv/shotp.mjs',f'/tmp/f15/m{j}.json','/tmp/pv/rx','270',str(8140+j)]))
[p.wait() for p in P]
W,H,C,R_=122,217,16,9
for pg in range(0,len(D),C*R_):
    I=Image.new('RGB',(C*W,R_*H))
    for k,x in enumerate(D[pg:pg+C*R_]):
        im=Image.open(f"/tmp/pv/rx/{x['tag']}.jpg").resize((W-2,H-2));g=ImageDraw.Draw(im);g.line([0,H*.25,W,H*.25],fill='#f33');g.line([0,H*.75,W,H*.75],fill='#f33');g.text((2,2),f"{x['tag']} s{x['shot']}",fill='white');I.paste(im,(k%C*W,k//C*H))
    I.save(f'{out}{pg//(C*R_)}.jpg',quality=84)
