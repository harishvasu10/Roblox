# all pictures of a list of clips -> text file for the Dell + jump check (camera and hands)
import sys,json,numpy as np,re; from run17 import rec
cl=[]
for a in sys.argv[1].split(','): x,*y=a.split('-'); cl+=range(int(x),int(y[0] if y else x)+1)
o,rest=rec('for _, n in {%s} do local q = DT.clip[n] for f = q[1], q[2] - 1 do local ok, e = pcall(D.at, f) if not ok then print("ERR " .. f .. " " .. tostring(e)) else D.emit(tostring(f)) end end end'%','.join(map(str,cl)),'/tmp/f17/full.json')
print(len(o),'pictures',rest[:4])
w={}
for x in o:
    for q in x['w']:
        if q.split(':')[0] in('REACH','GREACH','STEP','BODY','HIGH','TWICE','NOCAM','HANDLOW','INLENS'): w.setdefault((x['shot'],q.split(' ')[0]+' '+' '.join(q.split(' ')[1:3])),[]).append(x['f'])
for k,v in sorted(w.items()): print(k,len(v),v[0])
for a,b in zip(o,o[1:]):
    if b['f']!=a['f']+1 or a['shot']!=b['shot']: continue
    d=np.linalg.norm(np.subtract(a['cam']['cf'][:3],b['cam']['cf'][:3])); D=np.linalg.norm(np.subtract(a['cam']['P'],a['cam']['cf'][:3]))
    if d/D>.16: print('CAMJUMP',b['f'],round(d,1),round(D,1))
    for n in b['act']:
        if n in a['act']:
            for s in 'RL':
                j=np.linalg.norm(np.subtract(a['act'][n][s][2],b['act'][n][s][2]))
                if j>1.9*b['act'][n]['z']: print('HANDJUMP',b['f'],n,s,round(j,2))
if len(sys.argv)>2: open(sys.argv[2],'w').write('\n'.join(json.dumps(x,separators=(',',':')) for x in o)); import os; print(os.path.getsize(sys.argv[2])//1000,'KB')
