"""python v2_probe.py picture,picture : camera place, what the camera is inside of, and the first thing in the middle of the picture. Films nothing."""
import sys; L = sys.argv[1]; sys.argv = ["s12_rec.py"]
import s12_rec as r
s = r.Studio(); r.load(s)
try:
    assert r.play(s)
    print(s.luau('''local F=shared.F local o={} for _,f in {%s} do F.at(f/30) local K=F.K local c=K.ST.cf*CFrame.Angles(0,0,-math.pi/2) local m="" local q=c.Position local l={} for _,p in workspace:GetDescendants() do if p:IsA("BasePart") and p.Transparency<.95 then local v=p.CFrame:PointToObjectSpace(q) local h=p.Size/2 if math.abs(v.X)<h.X+.05 and math.abs(v.Y)<h.Y+.05 and math.abs(v.Z)<h.Z+.05 then m..=" IN "..p.Name.." "..tostring(p.Size).." at "..tostring(p.Position) end local d=c.LookVector local a=p.CFrame:VectorToObjectSpace(d) local t0,t1=0,1e4 for _,x in {"X","Y","Z"} do if math.abs(a[x])<1e-6 then if math.abs(v[x])>h[x] then t0=1e9 end else local u1,u2=(-h[x]-v[x])/a[x],(h[x]-v[x])/a[x] if u1>u2 then u1,u2=u2,u1 end t0=math.max(t0,u1) t1=math.min(t1,u2) end end if t0<=t1 and t0>0 then l[#l+1]={t0,p} end end end table.sort(l,function(x,y) return x[1]<y[1] end) for i=1,math.min(3,#l) do m..=(" | %%.1f %%s %%s at %%s"):format(l[i][1],l[i][2].Name,tostring(l[i][2].Size),tostring(l[i][2].Position)) end o[#o+1]=("%%d Z %%.1f cam %%.2f %%.2f %%.2f look %%.2f %%.2f %%.2f"):format(f,K.Z,q.X/K.Z,q.Y/K.Z,q.Z/K.Z,c.LookVector.X,c.LookVector.Y,c.LookVector.Z)..m end return table.concat(o,"\\n")''' % L, "Client"))
finally: r.stop(s); s.close()
