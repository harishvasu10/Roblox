-- tiny stand-in for Roblox
local V3mt,CFmt,C3mt={}, {}, {}
local sqrt,sin,cos,abs=math.sqrt,math.sin,math.cos,math.abs
local rawtypeof=typeof
local function V(x,y,z) return setmetatable({X=x or 0,Y=y or 0,Z=z or 0},V3mt) end
Vector3={new=V}
V3mt.__add=function(a,b) return V(a.X+b.X,a.Y+b.Y,a.Z+b.Z) end
V3mt.__sub=function(a,b) return V(a.X-b.X,a.Y-b.Y,a.Z-b.Z) end
V3mt.__unm=function(a) return V(-a.X,-a.Y,-a.Z) end
V3mt.__mul=function(a,b) if type(a)=="number" then return V(a*b.X,a*b.Y,a*b.Z) elseif type(b)=="number" then return V(a.X*b,a.Y*b,a.Z*b) end return V(a.X*b.X,a.Y*b.Y,a.Z*b.Z) end
V3mt.__div=function(a,b) if type(b)=="number" then return V(a.X/b,a.Y/b,a.Z/b) end return V(a.X/b.X,a.Y/b.Y,a.Z/b.Z) end
V3mt.__eq=function(a,b) return a.X==b.X and a.Y==b.Y and a.Z==b.Z end
local vm={} function vm.Dot(a,b) return a.X*b.X+a.Y*b.Y+a.Z*b.Z end function vm.Cross(a,b) return V(a.Y*b.Z-a.Z*b.Y,a.Z*b.X-a.X*b.Z,a.X*b.Y-a.Y*b.X) end
function vm.Lerp(a,b,k) return a+(b-a)*k end
V3mt.__index=function(a,k) if k=="Magnitude" then return sqrt(a.X^2+a.Y^2+a.Z^2) elseif k=="Unit" then local m=sqrt(a.X^2+a.Y^2+a.Z^2) return V(a.X/m,a.Y/m,a.Z/m) elseif k=="x" then return a.X elseif k=="y" then return a.Y elseif k=="z" then return a.Z end return vm[k] end
Vector3.zero=V() Vector3.yAxis=V(0,1,0) Vector3.xAxis=V(1,0,0) Vector3.zAxis=V(0,0,1) Vector3.one=V(1,1,1)
-- CFrame: p + 3x3 (rows)
local function mk(p,m) return setmetatable({p=p,m=m},CFmt) end
local I={1,0,0,0,1,0,0,0,1}
local function rot(m,v) return V(m[1]*v.X+m[2]*v.Y+m[3]*v.Z,m[4]*v.X+m[5]*v.Y+m[6]*v.Z,m[7]*v.X+m[8]*v.Y+m[9]*v.Z) end
local function mm(a,b) local o={} for r=0,2 do for c=1,3 do o[r*3+c]=a[r*3+1]*b[c]+a[r*3+2]*b[3+c]+a[r*3+3]*b[6+c] end end return o end
local function tr(a) return {a[1],a[4],a[7],a[2],a[5],a[8],a[3],a[6],a[9]} end
local function cols(p,x,y,z) return mk(p,{x.X,y.X,z.X,x.Y,y.Y,z.Y,x.Z,y.Z,z.Z}) end
CFrame={} function CFrame.new(x,y,z,...) if x==nil then return mk(V(),I) end if type(x)=="table" then if y then return CFrame.lookAt(x,y) end return mk(x,I) end local e={...} return mk(V(x,y,z),#e>=9 and e or I) end
function CFrame.Angles(a,b,c) local X={1,0,0,0,cos(a),-sin(a),0,sin(a),cos(a)} local Y={cos(b),0,sin(b),0,1,0,-sin(b),0,cos(b)} local Z={cos(c),-sin(c),0,sin(c),cos(c),0,0,0,1} return mk(V(),mm(mm(X,Y),Z)) end
CFrame.fromEulerAnglesXYZ=CFrame.Angles function CFrame.fromEulerAnglesYXZ(a,b,c) return CFrame.Angles(0,b,0)*CFrame.Angles(a,0,0)*CFrame.Angles(0,0,c) end CFrame.fromOrientation=CFrame.fromEulerAnglesYXZ
function CFrame.fromAxisAngle(u,t) u=u.Unit local c,s,C=cos(t),sin(t),1-cos(t) local x,y,z=u.X,u.Y,u.Z return mk(V(),{c+x*x*C,x*y*C-z*s,x*z*C+y*s,y*x*C+z*s,c+y*y*C,y*z*C-x*s,z*x*C-y*s,z*y*C+x*s,c+z*z*C}) end
function CFrame.fromMatrix(p,x,y,z) z=z or x:Cross(y) return cols(p,x,y,z) end
function CFrame.lookAt(a,b,up) local z=(a-b).Unit local x=(up or V(0,1,0)):Cross(z) if x.Magnitude<1e-6 then x=V(1,0,0) end x=x.Unit return cols(a,x,z:Cross(x),z) end
CFmt.__mul=function(a,b) if getmetatable(b)==V3mt then return a.p+rot(a.m,b) end return mk(a.p+rot(a.m,b.p),mm(a.m,b.m)) end
CFmt.__add=function(a,v) return mk(a.p+v,a.m) end CFmt.__sub=function(a,v) return mk(a.p-v,a.m) end
CFmt.__eq=function(a,b) if a.p~=b.p then return false end for i=1,9 do if a.m[i]~=b.m[i] then return false end end return true end
local cm={} function cm.Inverse(a) local t=tr(a.m) return mk(-rot(t,a.p),t) end function cm.ToObjectSpace(a,b) return a:Inverse()*b end function cm.ToWorldSpace(a,b) return a*b end
function cm.PointToObjectSpace(a,v) return a:Inverse()*v end function cm.PointToWorldSpace(a,v) return a*v end function cm.VectorToWorldSpace(a,v) return rot(a.m,v) end function cm.VectorToObjectSpace(a,v) return rot(tr(a.m),v) end
function cm.GetComponents(a) return a.p.X,a.p.Y,a.p.Z,table.unpack(a.m) end
function cm.ToAxisAngle(a) local m=a.m local t=math.acos(math.clamp((m[1]+m[5]+m[9]-1)/2,-1,1)) if t<1e-5 then return V(1,0,0),0 end return V(m[8]-m[6],m[3]-m[7],m[4]-m[2]).Unit,t end
function cm.Lerp(a,b,k) local d=a:Inverse()*b local u,t=mk(V(),d.m):ToAxisAngle() return mk(a.p:Lerp(b.p,k),mm(a.m,CFrame.fromAxisAngle(u,t*k).m)) end
function cm.Orthonormalize(a) return a end
function cm.ToEulerAnglesYXZ(a) local m=a.m return math.asin(-m[6]),math.atan2(m[3],m[9]),math.atan2(m[4],m[5]) end cm.ToOrientation=cm.ToEulerAnglesYXZ
CFmt.__index=function(a,k) local m=a.m if k=="Position" then return a.p elseif k=="Rotation" then return mk(V(),m) elseif k=="XVector" or k=="RightVector" then return V(m[1],m[4],m[7]) elseif k=="YVector" or k=="UpVector" then return V(m[2],m[5],m[8]) elseif k=="ZVector" then return V(m[3],m[6],m[9]) elseif k=="LookVector" then return V(-m[3],-m[6],-m[9]) elseif k=="X" then return a.p.X elseif k=="Y" then return a.p.Y elseif k=="Z" then return a.p.Z end return cm[k] end
CFrame.identity=CFrame.new()
local function C(r,g,b) return setmetatable({R=r or 0,G=g or 0,B=b or 0},C3mt) end
Color3={new=C,fromRGB=function(r,g,b) return C((r or 0)/255,(g or 0)/255,(b or 0)/255) end,fromHSV=function() return C(.5,.5,.5) end}
C3mt.__index={ToHSV=function(a) local mx,mn=math.max(a.R,a.G,a.B),math.min(a.R,a.G,a.B) return 0,mx>0 and (mx-mn)/mx or 0,mx end,Lerp=function(a,b,k) return C(a.R+(b.R-a.R)*k,a.G+(b.G-a.G)*k,a.B+(b.B-a.B)*k) end} C3mt.__eq=function(a,b) return abs(a.R-b.R)+abs(a.G-b.G)+abs(a.B-b.B)<1e-6 end
UDim2={fromScale=function() return 0 end,new=function() return 0 end} UDim={new=function() return 0 end}
Vector2={new=function(x,y) return {X=x,Y=y} end}
local Emt={} Enum=setmetatable({},{__index=function(t,k) local g=setmetatable({},{__index=function(q,n) local v={Name=n,Enum=k} rawset(q,n,v) return v end}) rawset(t,k,g) return g end})
local NI=Enum.NormalId for _,n in {"Front","Back","Left","Right","Top","Bottom"} do local _=NI[n] end rawset(NI,"GetEnumItems",function() return {NI.Front,NI.Back,NI.Left,NI.Right,NI.Top,NI.Bottom} end)
Content={fromUri=function(u) return {uri=u} end,fromObject=function(o) return o end}
NumberSequence={new=function(...) return {...} end} ColorSequence={new=function(...) return {...} end} NumberRange={new=function(...) return {...} end} NumberSequenceKeypoint={new=function(...) return {...} end} ColorSequenceKeypoint=NumberSequenceKeypoint
Instmt={} ALL={}
local BP={Part=true,WedgePart=true,MeshPart=true,CornerWedgePart=true}
local function inst(c) local o=setmetatable({_c={},_a={},_p={ClassName=c,Name=c,Transparency=0,CastShadow=true}},Instmt) if BP[c] then o._p.Size=V(4,1,2) o._p.CFrame=CFrame.new() o._p.Color=C(.6,.6,.6) o._p.Material=Enum.Material.SmoothPlastic end ALL[#ALL+1]=o return o end
Instance={new=function(c,p) local o=inst(c) if p then o.Parent=p end return o end}
local im={} function im.GetChildren(o) return table.clone(o._c) end function im.GetDescendants(o) local l={} local function w(x) for _,c in x._c do l[#l+1]=c w(c) end end w(o) return l end
function im.FindFirstChild(o,n,rec) for _,c in o._c do if c.Name==n then return c end end if rec then for _,c in o:GetDescendants() do if c.Name==n then return c end end end end im.WaitForChild=im.FindFirstChild
function im.FindFirstChildOfClass(o,n) for _,c in o._c do if c.ClassName==n then return c end end end im.FindFirstChildWhichIsA=im.FindFirstChildOfClass
function im.IsA(o,n) local c=o._p.ClassName if n=="BasePart" then return BP[c]==true end return c==n end
function im.Destroy(o) o.Parent=nil o._dead=true end
function im.SetAttribute(o,k,v) o._a[k]=v end function im.GetAttribute(o,k) return o._a[k] end function im.GetAttributes(o) return o._a end
function im.Clone(o) local q=inst(o._p.ClassName) for k,v in o._p do if k~="Parent" then q._p[k]=v end end for k,v in o._a do q._a[k]=v end for _,c in o._c do local d=c:Clone() d.Parent=q end return q end
function im.PivotTo() end function im.BulkMoveTo(o,P,CC) for i,p in P do p._p.CFrame=CC[i] end end
function im.GetPropertyChangedSignal() return {Connect=function() end} end
Instmt.__index=function(o,k) local v=o._p[k] if v~=nil then return v end if k=="Position" then return o._p.CFrame and o._p.CFrame.p end if im[k] then return im[k] end for _,c in o._c do if c._p.Name==k then return c end end return nil end
Instmt.__newindex=function(o,k,v) if k=="Parent" then local q=o._p.Parent if q then local i=table.find(q._c,o) if i then table.remove(q._c,i) end end o._p.Parent=v if v then table.insert(v._c,o) end elseif k=="Position" then o._p.CFrame=CFrame.new(v) else if k=="Size" then v=V(math.max(v.X,.001),math.max(v.Y,.001),math.max(v.Z,.001)) end o._p[k]=v end end
Lighting=inst("Lighting") Lighting._p.Name="Lighting"
im.GetSunDirection=function(o) local h=((o._p.ClockTime or 12)-12)/12*math.pi local la=math.rad(o._p.GeographicLatitude or 0) return V(sin(h)*-1,cos(h)*cos(la),cos(h)*sin(la)) end
workspace=inst("Workspace") workspace.Terrain=inst("Terrain") workspace.CurrentCamera=inst("Camera")
local AS={CreateMeshPartAsync=function(_,c) local p=inst("MeshPart") p._p.MeshId=c.uri p._p.Size=V(1,1,1) return p end,CreateEditableImageAsync=function(_,c) return c end,CreateEditableMeshAsync=function(_,c) return c end}
game={GetService=function(_,n) if n=="Lighting" then return Lighting elseif n=="AssetService" then return AS elseif n=="Workspace" then return workspace end return inst(n) end} im.Raycast=function() end
shared={} task={wait=function() end,spawn=function(f) f() end}
typeof=function(x) if rawtypeof(x)~="table" then return rawtypeof(x) end local m=getmetatable(x) if m==V3mt then return "Vector3" elseif m==CFmt then return "CFrame" elseif m==C3mt then return "Color3" elseif m==Instmt then return "Instance" end return "table" end
-- modules
MODS={} local got={} local RSF={} function RSF.WaitForChild(_,n) return {mod=n} end RSF.FindFirstChild=RSF.WaitForChild
script={Parent=RSF} function require(m) local n=m.mod if got[n]==nil then if not MODS[n] then error("no module "..tostring(n)) end got[n]=MODS[n]() end return got[n] end
-- dump of what is seen
local function n3(v) return string.format("%.4f,%.4f,%.4f",v.X,v.Y,v.Z) end
function DUMP(tag) print("@@"..tag) local cf=ST_.cf print(string.format("CAM %s|%s|%.3f|%.2f",n3(ST_.C),n3(ST_.Fw),ST_.V,ST_.Roll)) print("LIGHT "..n3(V(Lighting.Ambient.R,Lighting.Ambient.G,Lighting.Ambient.B)).."|"..(Lighting.Brightness or 0).."|"..n3(Lighting:GetSunDirection()).."|"..n3(V((Lighting.ColorShift_Top or Color3.new(1,1,1)).R,(Lighting.ColorShift_Top or Color3.new(1,1,1)).G,(Lighting.ColorShift_Top or Color3.new(1,1,1)).B)))
 for _,o in workspace:GetDescendants() do local p=o._p if BP[p.ClassName] and p.CFrame.p.Y>-100 then
  if p.ClassName=="Part" or p.ClassName=="WedgePart" or p.ClassName=="MeshPart" then local l=o:FindFirstChildOfClass("SpotLight") or o:FindFirstChildOfClass("PointLight") if l and l.Enabled~=false then print("SPOT "..n3(p.CFrame.p).."|"..n3(p.CFrame.LookVector).."|"..n3(V(l.Color.R,l.Color.G,l.Color.B)).."|"..string.format("%.3f|%.2f|%.2f|%s",l.Brightness or 1,l.Range or 16,l.Angle or 90,tostring(l.Shadows))) end
  if (p.Transparency or 0)<.98 or #o._c>0 then local m=p.CFrame.m local sm=o:FindFirstChildOfClass("SpecialMesh") local shape=p.ClassName=="WedgePart" and "wedge" or p.ClassName=="MeshPart" and "mesh:"..tostring(p.MeshId) or sm and "ell" or p.Shape and p.Shape.Name or "Block"
   local tx={} if p.TextureID then tx[#tx+1]="ID,"..p.TextureID end for _,d in o._c do local q=d._p if (q.ClassName=="Decal" or q.ClassName=="Texture") and (q.Transparency or 0)<.98 then tx[#tx+1]=string.format("%s,%s,%s,%s,%s,%s",q.Face and q.Face.Name or "Front",tostring(q.Texture),tostring(q.StudsPerTileU or 0),tostring(q.StudsPerTileV or 0),tostring(q.Transparency or 0),q.Color3 and string.format("%.3f_%.3f_%.3f",q.Color3.R,q.Color3.G,q.Color3.B) or "1_1_1") end end
   print("P "..shape.."|"..n3(p.CFrame.p).."|"..string.format("%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f",table.unpack(m)).."|"..n3(p.Size).."|"..n3(V(p.Color.R,p.Color.G,p.Color.B)).."|"..p.Material.Name.."|"..string.format("%.2f",p.Transparency or 0).."|"..table.concat(tx,";").."|"..p.Name) end end end end end
