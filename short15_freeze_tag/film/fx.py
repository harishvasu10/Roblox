import sys,arm,run15,re,collections
arm.WU=.72
SH=[tuple(map(int,m)) for m in re.findall(r'\{(\d+), (\d+), \d+, \d+, "',open('Data15.luau').read())]
def go(ids,step=5,lim=.25,out='/tmp/f15/fx.json'):
    b=''
    for s in ids:
        if s.startswith('hook'): b+=f'for f=0,102,{step} do local ok,e=pcall(D.at,f,"{s}") if ok then D.emit("{s}_"..f) else print("ERR {s} "..f.." "..tostring(e)) end end\n'
        else:
            q,r=SH[int(s)-1]; b+=f'for f={q},{r-1},{step} do local ok,e=pcall(D.at,f) if ok then D.emit(""..f) else print("ERR {s} "..f.." "..tostring(e)) end end\n'
    o,rest=run15.rec(b,out); print(rest[:5] if rest else '')
    G=collections.defaultdict(dict); W=collections.defaultdict(list)
    for x in o:
        k=x['tag'].split('_')[0] if x['tag'].startswith('hook') else str(x['shot'])
        for w in x['w']: W[k,w.split(' ')[0]+' '+(w.split(' ')[1] if ' ' in w else '')].append(x['f'])
        for q,d in arm.one(x)[2]:
            if d>G[k].get(q,(0,))[0]: G[k][q]=(d,x['f'])
    for s in ids:
        l=sorted(((d,f,q) for q,(d,f) in G[s].items() if d>(lim if not q[1].startswith('own') else .4)),reverse=True)
        print('S',s,'; '.join(f'{q[0]}|{q[1]} {d:.2f}@{f}' for d,f,q in l[:10]) or 'OK',' W:',{k[1]:len(v) for k,v in W.items() if k[0]==s and 'STEP' not in k[1]})
if __name__=='__main__': go(sys.argv[1:])
