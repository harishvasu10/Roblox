import sys
class Ed:
    def __init__(s): s.t={n:open(f'/tmp/f15/{n}.luau').read() for n in('Acts1','Acts2')}
    def __call__(s,n,a,b,cnt=1):
        n='Acts'+str(n); c=s.t[n].count(a)
        if c!=cnt: print('!!',c,'x',a[:90]); return
        s.t[n]=s.t[n].replace(a,b)
    def save(s): [open(f'/tmp/f15/{n}.luau','w').write(t) for n,t in s.t.items()]
