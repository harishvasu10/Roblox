from studio import Studio
s=Studio()
print(s.luau('''local F=shared.F F.at(2996/30) local m=F.K.PE.Cast.Brock local l={} for _,p in m:GetDescendants() do if p:IsA('BasePart') and p.Position.Y>1 then local c=p.Color l[#l+1]=p.Name..' '..math.floor(c.R*255)..','..math.floor(c.G*255)..','..math.floor(c.B*255)..' '..string.format('%.1f %.1f %.1f',p.Size.X,p.Size.Y,p.Size.Z)..' '..p.Material.Name..(p:IsA('MeshPart') and ' mesh' or '')..(p.Transparency>0 and ' tr' or '') end end return table.concat(l,' | '):sub(1,4000)'''))
s.close()
