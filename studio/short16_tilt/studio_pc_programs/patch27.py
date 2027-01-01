# the straps by day hung on every fourth house in the order of the children, and that order changes while the film runs; now by name, so always the same houses
import shutil
S = 'C:/Users/HP/Downloads/roblox_studio_short16/'
shutil.copy(S + 'tools/place16.luau', S + 'safety/place16_0420.luau')
t = open(S + 'tools/place16.luau', encoding='utf8').read()
a = 'local n = 0 for _, h in S.G:GetChildren() do local w'
b = 'local n = 0 local hs = S.G:GetChildren() for m, p in shared.tilt16away or {} do if p == S.G then table.insert(hs, m) end end table.sort(hs, function(x, y) if x.Name ~= y.Name then return #x.Name == #y.Name and x.Name < y.Name or #x.Name < #y.Name end local u, v = x:GetAttribute("b16") or 0, y:GetAttribute("b16") or 0 return u < v end) for _, h in hs do local w'
assert t.count(a) == 1
t = t.replace(a, b); open(S + 'tools/place16.luau', 'w', encoding='utf8', newline='\n').write(t); print('ok')
