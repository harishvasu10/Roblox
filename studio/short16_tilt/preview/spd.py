import re,math,numpy as np,collections
F={};exec(open('/dev/null').read())
fr=[]
for l in open('scene.txt'):
    if l.startswith('CAMX'):
        p=l.split(); a=[np.array(list(map(float,x.split(',')))) for x in p[3:5]]; fr.append((p[1],int(p[2]),a[0],a[1]/np.linalg.norm(a[1]),float(p[5]),float(p[6])))
sh=eval('['+','.join('(%s,%s,"%s",%s,%s)'%m for m in re.findall(r'\{(\d+),(\d+),move="(\w+)".*?c=\{(\d+),(\d+)\}',open('new/TiltData.luau.txt').read()))+']')
def basis(d):
    r=np.cross(d,[0,1,0]);r/=np.linalg.norm(r)+1e-9;return r,np.cross(r,d)
v={}
for a,b in zip(fr,fr[1:]):
    if a[0]!=b[0] and b[1]!=a[1]+1: continue
    D=fr and 14.
    fa=a[4]; t=math.tan(math.radians(fa/2)); r,u=basis(a[3]); r2,u2=basis(b[3]); m=[]
    for x in(-.6,0,.6):
        for y in(-.6,0,.6):
            P=a[2]+D*(a[3]+r*x*t*9/16+u*y*t)-b[2]; z=P@b[3]; t2=math.tan(math.radians(b[4]/2))
            m.append(math.hypot((P@r2)/z/t2/(9/16)-x,((P@u2)/z/t2-y)*16/9)/2)
    v[b[1]]=100*30*np.mean(m)
A=[]
for s,e,mv,c1,c2 in sh:
    w=[v[f] for f in range(s+1,e) if f in v]
    if w: A.append(np.mean(w)); print(f'{c1}-{c2} {mv:14s} mean {np.mean(w):5.0f}  first.3s {np.mean(w[:9]):5.0f} last {np.mean(w[-9:]):5.0f} max {max(w):5.0f}')
print('median',np.median(A))
