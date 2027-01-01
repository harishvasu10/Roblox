import sys
class Ed:
    def __init__(s,f): s.f=f; s.s=open(f).read(); s.bad=0
    def R(s,a,b,n=1):
        k=s.s.count(a)
        if k!=n: print('NOT',k,a[:90]); s.bad+=1; return
        s.s=s.s.replace(a,b)
    def shot(s,n,new):
        i=s.s.index(f'\tS[{n}] = function'); j=s.s.index('\n',s.s.index(' end',i)); 
        # to the next line that begins a new shot, comment or local
        import re; m=re.search(r'\n\t(?=S\[|S\.|--|local|function|E\.)|\nend',s.s[i+5:]); s.s=s.s[:i]+new.strip('\n')+s.s[i+5+m.start():]
    def save(s): open(s.f,'w').write(s.s); print('saved, bad:',s.bad)
