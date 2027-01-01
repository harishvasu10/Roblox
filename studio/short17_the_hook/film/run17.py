# run17.py OUT.json "luau body" : runs the film code, returns data lines. three(): 3 pictures of every clip in a list
import sys,subprocess,json,os,re
HERE=os.path.dirname(os.path.abspath(__file__))
def src(n): return open(f'{HERE}/{n}.luau').read()
ACTS=[a for a in('Acts1','Acts2','Acts3','Acts4','Hooks','Acts5') if os.path.exists(f'{HERE}/{a}.luau')]
def rec(body,out,tag=''):
    t=open(HERE+'/mock.luau').read().split('-- modules')[0]
    for k,n in [('Film','Film17'),('DT','Data17')]+[(a,a) for a in ACTS]+[('Rec','Rec17')]: t+=f'\nlocal {k}=(function()\n{src(n)}\nend)()'
    t+='\nlocal D=Rec(Film,DT,'+','.join(ACTS)+')\n'+body
    p=f'/tmp/f17/_t{tag}.luau'; open(p,'w').write(t); r=subprocess.run(['/tmp/f17/lr',p],capture_output=True,text=True)
    o=[json.loads(l[1:]) for l in r.stdout.split('\n') if l.startswith('@')]; rest=[l for l in (r.stdout+r.stderr).split('\n') if l and not l.startswith('@')]
    json.dump(o,open(out,'w')); return o,rest
def three(clips,us=(.06,.5,.94)): return 'for _, n in {%s} do local q = DT.clip[n] local a, b = q[1], q[2] for i, k in {%s} do local f = math.floor(a + (b - 1 - a) * k + .5) local ok, e = pcall(D.at, f) if not ok then print("ERR clip " .. n .. " f" .. f .. " " .. tostring(e)) else D.emit(string.format("%%03d_%%d", n, i)) end end end'%(','.join(map(str,clips)),','.join(map(str,us)))
if __name__=='__main__':
    cl=[]
    for a in sys.argv[1].split(','): x,*y=a.split('-'); cl+=range(int(x),int(y[0] if y else x)+1)
    us=(.06,.5,.94) if len(sys.argv)<4 else tuple(float(x) for x in sys.argv[3].split(','))
    o,rest=rec(three(cl,us),'/tmp/f17/d.json'); print(len(o),'pictures'); print('\n'.join(rest[:15]))
    for x in o:
        if x['w']: print(x['tag'],'; '.join(x['w'])[:300])
