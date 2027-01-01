import re,numpy as np,collections
K={};P=collections.defaultdict(dict)
for l in open('/tmp/gl/all.txt'):
    p=l.split()
    if p[0]=='K': c=np.array(eval(p[3])),;K[int(p[1])]=(np.array(eval(p[3])),np.array(eval(p[4]))-np.array(eval(p[3])),float(p[5]),float(p[6]))
    elif p[0]=='P': P[int(p[1])][p[2]]=(np.array(eval(p[3])),int(p[4]),int(p[5]))
t=open('/tmp/pv/new/TiltData.luau.txt').read(); sh=[(int(a),int(b),int(c),int(d)) for a,b,c,d in re.findall(r'\{(\d+),(\d+),move="\w+".*?c=\{(\d+),(\d+)\}',t)]
B={}
for f in 'ABC':
    for l in open(f'/tmp/pv/new/TiltClips{f}.luau.txt'):
        for m in re.finditer(r'\b(shot|street|air|far|town)\((\d+), ?([^f]*?),? ?function',l): B[int(m[2])]=(m[1],m[3].strip(', '))
fm=lambda v:'(%.0f,%.0f,%.0f)'%tuple(v)
if __name__=='__main__':
  for i in range(3,len(sh)):
    f=sh[i][0]; a,b=K[f-1],K[f]
    ppl=[]
    for n in sorted(set(P[f-1])|set(P[f])):
        x,y=P[f-1].get(n),P[f].get(n); ppl.append(f"{n}:{fm(x[0]) if x else '-'}>{fm(y[0]) if y else '-'}")
    print(f"{i}>{i+1} f{f} c{sh[i][2]} {B.get(i)}>{B.get(i+1)} cam {fm(a[0])}>{fm(b[0])} turn {np.degrees(np.arccos(np.clip(a[1]@b[1],-1,1))):.0f} | "+' '.join(ppl)[:230])
