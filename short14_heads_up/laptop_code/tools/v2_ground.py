"""python v2_ground.py picture[,picture] : where on the ground (set units, height 0) the points of the picture grid are, x and y in parts of the picture. For putting things into empty places. Films nothing."""
import sys; L = sys.argv[1]; sys.argv = ["s12_rec.py"]
import s12_rec as r
s = r.Studio(); r.load(s)
try:
    assert r.play(s)
    print(s.luau('''local F=shared.F local o={} for _,f in {%s} do F.at(f/30) local K=F.K local c=K.ST.cf*CFrame.Angles(0,0,-math.pi/2) local t=math.tan(math.rad(K.CM.fov)/2) o[#o+1]="PICTURE "..f.." camera "..tostring(c.Position/K.Z).." fov "..K.CM.fov for _,y in {.6,.7,.8,.92} do local m="y "..y..": " for _,x in {.1,.3,.5,.7,.9} do local d=c:VectorToWorldSpace(Vector3.new((x-.5)*2*t*9/16,(.5-y)*2*t,-1)) if d.Y<-.01 then local p=(c.Position+d*(c.Position.Y/-d.Y))/K.Z m..=("(%%.1f, %%.1f) "):format(p.X,p.Z) else m..="- " end end o[#o+1]=m end end return table.concat(o,"\\n")''' % L, "Client"))
finally: r.stop(s); s.close()
