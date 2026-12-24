"""python take_report.py: the camera of each take in numbers: height, up/down angle, lens, travel, turn, and how big hero / kid / monster are in the picture and where they sit."""
import sys, json
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import *
s = Studio(); load(s)
try:
    assert play(s)
    print(s.luau('''local F=shared.F local K=F.K local o={} local CUT=F.CUT or require(game.ReplicatedStorage:FindFirstChild("Cuts",true))
for i,T in K.TK do local a,b=CUT[T[1]],CUT[T[2]+1]-.02 local L,trav,turn,pp,pd={},0,0,nil,nil
 for q=0,40 do local t=a+(b-a)*q/40 local p,l,v,r=K.view(T,t) local d=(l-p).Unit if pp and (p-pp).Magnitude<12 then trav+=(p-pp).Magnitude turn+=math.deg(math.acos(math.clamp(d:Dot(pd),-1,1))) end pp,pd=p,d
  if q%20==0 then L[#L+1]=string.format("[height %.1f, %s %.0f, lens %.0f deg = %.0f mm, roll %.0f]",p.Y,d.Y>0 and "up" or "down",math.abs(math.deg(math.asin(d.Y))),v,18/math.tan(math.rad(v/2)),r) end end
 o[#o+1]=string.format("take %d  %.1f s  travel %.0f  turn %.0f  ",i,b-a,trav,turn)..table.concat(L," ") end return table.concat(o,"\\n")''', "Client", 60)[:9000])
finally: stop(s); s.close()
