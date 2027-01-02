import sys,rooms15 as R,copl,numpy as np
import props15 as Q
def run(mk,n,st,gap=.012):
    g=mk(n); D={}
    for (t,m,c),(P,N,F) in g.items():
        if st and t in st: continue
        if len(D)<999: D[f'{t}|{m}|{c}']=(P,F,str(c))
    r=copl.check(D,gap=gap,min_area=.02,same_tex=False); return r
for n in sys.argv[1:]:
    r=run(R.make if n in R.ROOMS else Q.make,n,None); print('==',n,len(r),'area',round(sum(x[0] for x in r),1)); 
    for x in r[:9]: print('  ',x)
