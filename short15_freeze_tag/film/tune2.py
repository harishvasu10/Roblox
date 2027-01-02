import sys,json,subprocess,itertools,collections,re
from concurrent.futures import ThreadPoolExecutor
from run15 import rec
SH=[tuple(map(int,m)) for m in re.findall(r'\{(\d+), (\d+), \d+, \d+, "',open('Data15.luau').read())]
C=[c for c in itertools.product((0,-6,6,-12,12,-18,18,-25,25),(1,1.09,1.18),(1,.5,-.6,-1),(0,))]
C.sort(key=lambda c:abs(c[0])/6+(c[1]-1)*10+(1-abs(c[2]))*5+(c[2]<0)*.4)
def go(s):
    q,r=SH[s-1]; lua='local C={'+','.join('{%g,%g,%g,%g}'%c for c in C)+'} for i,k in C do FF.FIX[%d]=k for f=%d,%d,%d do local ok,e=pcall(D.at,f) if ok then D.emit(i.."_"..f) else print("ERR",e) end end end'%(s,q,r-1,max(3,(r-q)//9))
    o,_=rec(lua,f'/tmp/f15/t2_{s}.json'); 
    return s,subprocess.run(['python3','occ.py',f't2_{s}.json','1','T'],capture_output=True,text=True).stdout
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for s,t in ex.map(go,map(int,sys.argv[1:])):
            R=sorted((v,i) for i,v in ((int(l.split()[0]),float(l.split()[1])) for l in t.splitlines() if l[0].isdigit()))
            b=dict((i,v) for v,i in R)[1]; m=R[0][0]; i=min(i for v,i in R if v<=m+.6); print(s,'now',b,'best',dict((i,v) for v,i in R)[i],C[i-1],'min',m)
