import json,sys,subprocess,os
from PIL import Image,ImageDraw
sys.path.insert(0,'/tmp/rm'); import rooms15 as R
S=[int(x) for x in sys.argv[2].split(',')]; ks=[float(k) for k in sys.argv[3].split(',')]
by={}
for x in json.load(open('/tmp/f15/full.json')):
    if x['tag'].isdigit() and x['shot'] in S: by.setdefault(x['shot'],[]).append(x)
L=[]
for s in S:
    for i,k in enumerate(ks):
        x=dict(by[s][int((len(by[s])-1)*k)]); x['tag']=f's{s}_{i}'
        if x['place'][0]=='freezer': x['fd']=R.fdoors(x['place'][2] or {},x['place'][1])
        L.append(x)
P=[]
for j in range(4): json.dump(L[j::4],open(f'/tmp/f15/m{j}.json','w'),default=lambda v:v.tolist()); P.append(subprocess.Popen(['node','/tmp/pv/shotp.mjs',f'/tmp/f15/m{j}.json','/tmp/pv/rx','270',str(8140+j)]))
[p.wait() for p in P]
C=12; I=Image.new('RGB',(C*164,-(-len(L)//C)*292))
for k,x in enumerate(L):
    im=Image.open(f"/tmp/pv/rx/{x['tag']}.jpg").resize((162,288)); g=ImageDraw.Draw(im)
    for y in(.25,.75): g.line([0,288*y,162,288*y],fill='#f33')
    g.line([81,0,81,288],fill='#0f0'); g.line([0,144,162,144],fill='#0f0'); g.text((3,3),x['tag'],fill='white'); I.paste(im,(k%C*164,k//C*292))
I.save(sys.argv[1],quality=86)
