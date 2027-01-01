# dump.sh : all pictures of the film in road coordinates -> /tmp/gl/all.txt
for i in 0 1 2 3; do d=/tmp/gl/$i; a=$((i*1170)); b=$((a+1169)); (cd $d; python3 - $a $b <<'P'
import sys
h=open('head16.luau').read()
t='''
local RF=T E.noglide=true
for f=%s,%s do local c=E.clip(f) local ok,e=pcall(S["c"..c],f) if not ok then print("ERR "..f.." "..tostring(e)) else local I=RF.R():Inverse() local function n(v) return string.format("%%.4f,%%.4f,%%.4f",v.X,v.Y,v.Z) end
print(string.format("K %%d %%d %%s %%s %%.4f %%.3f",f,c,n(I*ST_.C),n(I*(ST_.C+ST_.Fw)),ST_.V,ST_.Roll or 0)) print(string.format("Q %%d %%s %%s",f,n(ST_.C),n(ST_.C+ST_.Fw))) for k,w in E.C.who do local F=w.F if F and F.Torso and F.Torso.Position.Y>-300 then local a,b=ST_.px(F.Torso.Position) print(string.format("P %%d %%s %%s %%.0f %%.0f",f,k,n(I*F.Torso.Position),a or -1,b or -1)) print(string.format("X %%d %%s %%s %%s",f,k,n(F.Torso.Position),n(F.Torso.Position-F.Torso.UpVector*3))) end end end end print("@@end")'''%(sys.argv[1],sys.argv[2])
open('tt.luau','w').write(h+t)
P
REAL=1 python3 run.py tt.luau 16 > log 2>&1; [ -s scene.txt ] || tail -c 400 log) & done; wait; cat /tmp/gl/[0-3]/scene.txt | grep -E "^(K|P|Q|X|ERR) " > /tmp/gl/all.txt; wc -l /tmp/gl/all.txt; grep -c ERR /tmp/gl/all.txt
