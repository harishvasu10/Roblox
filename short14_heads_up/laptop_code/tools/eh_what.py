from studio import Studio
s = Studio()
print(s.luau('local o={} for _,m in workspace.Cast:GetChildren() do if m.Name=="Miss" then for _,p in m:GetChildren() do if p:IsA("BasePart") then o[#o+1]=p.Name.." "..tostring(p.Color).." "..tostring(p.Size).." @"..tostring(p.Position) end end end end return table.concat(o,"\\n")'))
s.close()
