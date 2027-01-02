import re,json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
D='/tmp/f15/'; s=open(D+'Film.b1').read()
a='local a = rad((o.yaw or 0) + g * az * (o.azk or 1) + (o.az or 0)'; assert s.count(a)==1
s=s.replace(a,'local a = rad((o.yaw or 0) + g * az * (o.azk or 1) * (TN[1] and 1 - bk or 1) + (o.az or 0)')
s=s.replace('math.min(30, 13 * dur0)','math.min(34, 17 * dur0)').replace('math.min(.24, .12 * dur0)','math.min(.3, .16 * dur0)')
s=re.sub(r'F\.TURN = \{.*?\}\}|F\.TURN = \{.*?\} \}','F.TURN = {--[[T]]}',s,1); assert '--[[T]]' in s
M=open('/tmp/pv/mock.luau').read().split('-- modules')[0]; src=lambda n:open(D+n+'.luau').read()
R={k:src(v) for k,v in dict(DT='Data15',A1='Acts1',A2='Acts2',Rec='Rec15').items()}
KIND=('CAMWALL','CAMPOLE','EDGE','LOWFACE','RCHIGH','HIGH','RCLOW','POLE')
def run(sh,cfg,film):
    t=M+f'\nlocal Film=(function()\n{film}\nend)()'
    for k,v in R.items(): t+=f'\nlocal {k}=(function()\n{v}\nend)()'
    t+=f'\nlocal D=Rec(Film,DT,A1,A2)\nfor f = DT.shots[{sh}][1], DT.shots[{sh}][2]-1, 3 do local ok, e = pcall(D.at, f) if ok then D.emit(""..f) else print("ERR",e) end end'
    p=f'/tmp/f15/_p{sh}.luau'; open(p,'w').write(t); r=subprocess.run(['/tmp/lr/target/release/lr',p],capture_output=True,text=True); os.remove(p)
    o=[json.loads(l[1:]) for l in r.stdout.split('\n') if l.startswith('@')]; assert o,r.stdout[:200]+r.stderr[:300]
    return sum(w.split(':')[0] in KIND for x in o for w in x['w'])
def tune(sh):
    base=run(sh,None,open(D+'Film.pre').read()); best=None
    for k in(1,.75,.5,.3):
        for c in((1,.5),(-1,.5),(1,0),(-1,0),(1,1),(-1,1),(1,.25),(-1,.25),(1,.75),(-1,.75)):
            n=run(sh,c,s.replace('--[[T]]',f'[{sh}] = {{{c[0]}, {c[1]}, {k}}}'))
            if best is None or n<best[0]: best=(n,(*c,k))
            if n<=(0 if base<9 else 3): return sh,base,best
    return sh,base,best
B=[int(x) for x in re.findall(r'\[(\d+)\] =',s.split('BOOST = {')[1].split('}')[0])]
with ThreadPoolExecutor(os.cpu_count()) as ex: Q=list(ex.map(tune,B))
print([q for q in Q if q[2][0]>q[1] or q[2][1]!=(1,.5,1)])
open(D+'Film15.luau','w').write(s.replace('[7] = 0.45','[7] = 0.12').replace('[55] = 0.87','[55] = 0.4').replace('--[[T]]',', '.join(f'[{h}] = {{{c[0]}, {c[1]}, {c[2]}}}' for h,_,(n,c) in Q)))
