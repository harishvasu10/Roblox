# jsheet.py joints... : 6 pictures per joint (start, mid, last before, first after, mid, end) -> args for sheets.sh
import sys,re,subprocess,json
WANT=sys.argv[1:]
exec(open('/tmp/gl/bake.py').read().split("CFG=")[0]); CFG=eval(open('/tmp/gl/cfg.py').read())
F=eval('['+re.search(r'E\.F = \{([\d,]+)\}',open('/tmp/pv/new/TiltStage.luau.txt').read()).group(1)+']')
rows=[]
for i,f,d,ang,_,_ in J:
    c=sh[i][2]
    if WANT and str(c) not in WANT: continue
    if CFG.get(c,{}).get('skip'): continue
    n0=max(sh[i-1][0],f-26); n1=min(sh[i][1]-1,f+30)
    rows.append([f-min(24,f-n0),f-10,f-1,f,f+10,min(f+24,n1)])
def cl(f): return max(k for k in range(1,135) if F[k-1]<=f)
n=max(1,min(4,-(-len(rows)*6//24))); parts=[rows[k*4:(k+1)*4] for k in range(-(-len(rows)//4))]
for p in range(0,len(parts),4):
    q=[' '.join(f'{cl(x)}:{x-F[cl(x)-1]}' for r in part for x in r) for part in parts[p:p+4]]
    subprocess.run(['bash','-c',"cd /tmp/pv; IB=%d bash sheets.sh 165 "%p+' '.join("'%s'"%x for x in q)])
print(len(parts),'sheets')
