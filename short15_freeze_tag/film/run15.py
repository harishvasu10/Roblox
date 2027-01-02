import sys,subprocess,json
M='/tmp/pv/mock.luau'
def src(n): return open(f'/tmp/f15/{n}.luau').read()
def rec(body,out):
    t=open(M).read().split('-- modules')[0]
    for k,n in (('Film','Film15'),('DT','Data15'),('A1','Acts1'),('A2','Acts2'),('Rec','Rec15')): t+=f'\nlocal {k}=(function()\n{src(n)}\nend)()'
    t+='\nlocal FF local D=Rec(function(...) FF=Film(...) return FF end,DT,A1,A2)\n'+body
    p='/tmp/f15/_t_'+out.split('/')[-1]+'.luau'; open(p,'w').write(t); r=subprocess.run(['/tmp/lr/target/release/lr',p],capture_output=True,text=True)
    o=[json.loads(l[1:]) for l in r.stdout.split('\n') if l.startswith('@')]
    rest=[l for l in (r.stdout+r.stderr).split('\n') if l and not l.startswith('@')]
    json.dump(o,open(out,'w')); return o,rest
THREE='''for n, q in DT.clip do local a, b = q[1], q[2] for i, k in {.06, .5, .94} do local f = math.floor(a + (b - 1 - a) * k + .5) local ok, e = pcall(D.at, f) if not ok then print("ERR clip " .. n .. " f" .. f .. " " .. tostring(e)) else D.emit(n .. "_" .. i) end end end
for _, h in {"hook2", "hook3"} do for i, f in {3, 20, 38, 50, 62, 90} do local ok, e = pcall(D.at, f, h) if not ok then print("ERR " .. h .. " " .. tostring(e)) else D.emit(h .. "_" .. i) end end end'''
if __name__=='__main__':
    o,rest=rec(THREE,'/tmp/f15/three.json'); print(len(o)); print('\n'.join(rest[:40]))
    from collections import Counter; print(Counter(w.split(':')[0] for x in o for w in x['w']))
