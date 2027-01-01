import sys,re,subprocess,json,os
S='/tmp/src/'; W='/tmp/pv/new/'
def mod(n):
    p=W+n+'.luau.txt' if os.path.exists(W+n+'.luau.txt') else S+n+'.txt'
    if os.environ.get('REAL') and os.path.exists('/tmp/pv/real/'+n+'.luau.txt'): p='/tmp/pv/real/'+n+'.luau.txt'
    t=open(p).read() if os.path.exists(p) else ''
    if n=='Cast14': t=t.replace('''		for _, m in PE.Cast:GetChildren() do if m.Name ~= "Hero" then for _, p in m''','''		require(script.Parent:WaitForChild("SamCast"))(C, KT, {rig = rig, extra = extra, hair = hair, faces = faces, round = round, disc = disc, ell = ell})
		if MODS and MODS["TiltCast"] or script.Parent:FindFirstChild("TiltCast") then require(script.Parent:WaitForChild("TiltCast"))(C, KT, {rig = rig, extra = extra, hair = hair, faces = faces, round = round, disc = disc, ell = ell, PE = PE}) end
		for _, m in PE.Cast:GetChildren() do if m.Name ~= "Hero" then for _, p in m''',1)
    return f'MODS["{n}"]=function() local v=(function()\n{t}\nend)() return v end\n' if os.path.exists(p) else f'MODS["{n}"]=function() return {{}} end\n'
def build(test,mods="Base Kit12 S12Props S5Props S5Props2 HURoom HWRoom EHProps Room14 GrimManifest Grim HUHair People Cast14 Data14 Cam13 SamProps SamCast Sam14 Coat14 SamClips RoomProps RoomProps_frames Rooms14 RoomClips StreetProps Street14 StreetClips".split()):
    pre=open('mock.luau').read()+'''
local cast=Instance.new("Folder",workspace) cast.Name="Cast" local hm=Instance.new("Model",cast) hm.Name="Hero" hm:SetAttribute("Scale",1)
do local function p(l,s,o,c,n) local q=Instance.new("Part") q.Name=n or l q.Size=s q.Color=c q:SetAttribute("Limb",l) q:SetAttribute("Off",o) q.Parent=hm return q end local N,c=Vector3.new,CFrame.new local teal,blk,w=Color3.fromRGB(20,150,160),Color3.fromRGB(30,30,34),Color3.fromRGB(229,229,228)
p("Torso",N(2,2,1),c(),blk) for _,x in {-1,1} do p("Torso",N(.76,2.1,1.2),c(x*.66,0,0),teal) end p("RA",N(1,2,1),c(),w) p("LA",N(1,2,1),c(),w) p("RA",N(1.07,1.5,1.07),c(0,.27,0),teal) p("LA",N(1.07,1.5,1.07),c(0,.27,0),teal) p("RL",N(1,2,1),c(),blk) p("LL",N(1,2,1),c(),blk) p("RL",N(1.1,.4,1.24),c(0,-.8,-.07),w) p("LL",N(1.1,.4,1.24),c(0,-.8,-.07),w) p("Head",N(1.25,1.25,1.25),c(),w,"Head") p("Head",N(1.5,.6,1.5),c(0,.55,0),blk,"HairBox") for _,f in {"smile","scared","startled","worried","amazed","curious","proud","nervgrin","yell","joy","blink","sure","gulp","sad","oneeye"} do local d=Instance.new("Decal",hm.Head) d.Name=f d.Texture=(f=='oneeye' and 'aw_face_oneeye2' or 'face_'..f)..'.png' d.Transparency=f=='smile' and 0 or 1 end end
'''
    open('t.luau','w').write(pre+''.join(mod(m) for m in mods)+open(test).read())
    r=subprocess.run(['./luau','t.luau'],capture_output=True,text=True)
    if r.returncode or '@@' not in r.stdout: print(r.stdout[-1500:],r.stderr[-2500:]); sys.exit(1)
    open('scene.txt','w').write(r.stdout); print([l for l in r.stdout.split('\n') if l and not l[0] in 'PCLS@'][:40])
    print(len(r.stdout)//1000,'KB')
M16=("Base Kit12 S12Props S5Props S5Props2 HURoom HWRoom EHProps TiltRM HUHair People Cast14 SamCast TiltCast StreetProps Street14 TiltProps TiltFrames TiltRooms TiltThings TiltAct TiltData TiltCam TiltGlide TiltStage TiltTownProps TiltTown TiltExtra TiltClipsA TiltClipsB TiltClipsC TiltHooks TiltFilm Stage16 Data16X"+(" Data16 Sizes16 Kit16 Street16 Flower16" if os.environ.get("REAL") else "")).split()
build(sys.argv[1],M16) if len(sys.argv)>2 else build(sys.argv[1])
