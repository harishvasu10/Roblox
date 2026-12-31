HEADS UP, SEVEN UP: how the scene code works (30 Dec 2026)

UNITS. H = 5.6 studs = one standing hero. Floor y = 0. A sitting child's hip is about 2.2 high, a desk lid 2.95.
The camera stands at -Z and looks to +Z: the LEFT of the picture is +X, the right is -X. Looking to -Z: right = +X.
A character looks along its own -Z. To make one face the camera at -Z: CFrame.new(x,0,z) (no turn). Facing +Z: * ANG(0,pi,0).
Classroom plan -> studs: X = -x*H, Z = z*H (RM.at(x,y,z)).
For a new place use your own plan the same way: P.at(x,y,z) = Vector3.new(-x*H, y*H, z*H) gives "x right" for a camera at -Z.

FILES (all plain text here, .luau on the PC)
 Base        ST: lamps, light, camera, faces.  Kit12 KT: parts, meshes, textures.  People PE: makes a figure.
 Cast14      C: our cast, poses, arms, thumbs, mitts.  Grim GR: Grimthumb.  Room14 RM: the classroom = example of a place.
 Film14      the film: S[n] = one shot. DATA: Data14 (shot times, camera moves), Cam13 (plays a camera move).
 mesh lists  HWRoom, HURoom, EHProps, S12Props, S5Props(2), HUHair, GrimManifest: {size, centre, texture, file}.

HOW A PLACE MODULE LOADS. ModuleScript in ReplicatedStorage, loaded once:
   local P = {} function P.init(ST, KT, RM) ... build into a Folder in workspace ... return P end   return P
 Build everything at its true place around (0,0,0) in a folder P.G. The film moves the whole place: P.show(true/false).
 Easiest for me: every part is made through one local helper that remembers {part, CFrame}; P.show(false) puts all at CFrame.new(0,-900,0).
 P.use(light)  sets one light state (fields below) and lamps.   P.see(cameraPosition) hides walls that stand between camera and room.
 Only one place is in the workspace at a time, so all may use the same coordinates.
 Never make parts inside a per-picture function: build once, move by CFrame. Everything is a function of the picture number f,
 never of real time or math.random. Use RM.r(i,k) = fixed random 0..1.

KT (Kit12)
 KT.part(parent,size,cf,col,mat,extra)      KT.cyl(parent,r,h,cf,...) standing    KT.ball(parent,r,at,...)   KT.ell(parent,size,cf,...)
 KT.wedge(parent,size,cf,col,mat)           KT.tile(part,file,studs,face,col,transp,sv) repeating picture    KT.decal(part,file,face,tr,col)
 KT.mesh(parent,name,cf,scale,col,mat,extra) a mesh from the lists (scale number or Vector3), KT.at(piece,cf,scale) moves it
 KT.B = "rbxasset://bubbleboy/" . Only files that are already on the PC can be used. No uploads. No new meshes unless I make them.
ROOM PIECES (Room14, "old wood" look). RM.WP = file prefix of the real surfaces (colour _c, relief _n2, shine _r):
 sets: parq (herringbone floor), ceil (white coffers), pan (dark green panelling), green, dwood (dark wood), oak, pal (many small things), plaster (tile picture, no relief)
 RM.skin(meshpart,set,tint) puts a set on a MESH that has the right UV. Plain Parts take Textures only: Texture "plaster" 13 studs a tile, "parq_c" 10.5 a tile.
 mesh names: R_shade R_shadeI R_rod R_bulb (lamp), R_radP (radiator), R_hbag0-4 (bags), R_desk*, R_chairW/M, R_ring (clock), R_case*, R_flask*, R_open*, R_bookC/P, R_sheet0/1, R_globe, R_tdesk
 outside: E_trunk E_leaves E_blossom E_hedge E_h_home0-3 E_h_school E_lamp E_bench E_mailbox E_fence E_slide E_climb E_bag E_lantern E_basket E_puddle0-2 E_cobble

ST (Base)
 ST.light{lat,clock,amb,out,tint,con,sat,sun,top,exp,dif,spec,bri}   sun direction = lat + clock.   RM.use shows how the values are set.
 ST.spot(name, from, to, colour, brightness, range, angle, shadows)  a spot lamp for this picture only (call it every picture). At most about 6 with shadows.
 ST.lookAt(P,T,fov,roll)  camera at P looks at T, fov = VERTICAL degrees.   ST.aimAt(P,point,px,py,fov) puts point on pixel px,py of 1080x1920.
 F.viewAt(P,T,E,pct,fov,roll)  turned to the side of T, tipped so that point E is pct (0.25 = 25 %) from the top.
 view(T,az,el,D,fov,roll)  az = degrees round T (0 = from -Z), el = height angle, D = distance.
 cam(n,u,a,b,subject,subject2,{sizeMul,px,floor,mirror})  plays the SensBlox move of shot n; subject = sub(position,height,yaw).

C (Cast14)   names: Hero Lily Jake Sam Penny Bell Kid1..Kid19.   C.flush() after posing.
 C.stand(name, root, q, face)   root = feet on the floor. q (degrees): Torso/Head/RA/LA/RL/LL = {x,y,z}; x + = arm or leg forward/up, Head x + = looks up, y + = turns to its own left
     q.off = Vector3 shift, q.back = hands behind the back, q.thR/q.thL = 0..1 thumb up, q.ownR/q.ownL = {hand point, elbow point, finger direction, thumb-side direction, "fist"|"flat"} exact arm in world space
 C.seat(name, desk, o)   desk = C.desk(name) or {cf = CFrame} (sits RM.SEAT = 2.4 behind cf, height as on a chair). o.lean side yaw pitch roll face t up feet hang={r,l} RA/LA = own arm as above, down 0..1 = head on the desk, th, press
 C.hide(name), C.none(), C.class(fn), C.asleep, C.peek, C.limb(name,side,shoulder,elbow,wrist,handframe,kind,thumb,press), C.mitt("X",frame,side,thumb)
 C.who[name].tipR = tip of the thumb, .hcR = hand frame, .F.Head/.Torso = frames, .z = scale
 faces: smile curious startled worried nervgrin scared yell gulp amazed proud joy blink sure sad side sideR oneeye strain peek cry (not every child has all)
 New person: rig(name,{scale,skin,shirt,sleeve,pants,shoe,sole,pat,hood,skirt,print,vest,zip,...}) then hair(model,"crop|long|spike|tails|short|pony|mop|bob|wavy|curls|puffs|bun",colour), faces(model,{...}); see Cast14 C.build.

GR (Grim)  GR.pose{root,s=.92,y,lean,side,twist,pivot=2,brow,jaw,lid,eye,arms={RF,RB,LF,LB,RH,LT},t}. An arm = {c=hand frame, f=fingers, th=thumb, sc, pole}; false hides it.
 GR.floor(point,dir,24,s,sc) hand on the floor, GR.byTip(tip,rot,g,h,s) thumb tip on a point, GR.byFinger(i,tip,dir,nail,g,h,s), GR.rot(fingerDir,thumbDir,g). GR.hide().
 Head centre about 8.6 studs over root when y = 5.6; eyes GR.F.headAt. Arm reach 10.8 studs (up to 1.7 times that, never use more than 1.25).

HOW A CLIP IS DEFINED
 S[n] = function(f, u, a, b)   f = picture number of the film (may be a fraction), u = 0..1 in the shot, a..b its pictures
   1. light   2. pose people (all others C.hide)   3. props   4. Grimthumb or GR.hide()   5. C.flush()   6. spots   7. camera (always last)
 ss(x,a,b) soft 0..1, lin(x,a,b) straight 0..1, out(x,a,b,n) fast then slow, lerp(a,b,k), path(f,{{picture,point,height},...}).
 Times: heads_up_full_clips.json. One shot = one S[n]; clips that share a camera take are in one shot.

HOW TO GIVE A FILE BACK
 Place:  <Name>14.luau.txt = one ModuleScript that returns P with init(ST,KT,RM,C), show(on), use(light), see(camPos), at(x,y,z) and named movable things (P.door(a), P.coat{...}).
 Clips:  <Name>Clips.luau.txt = ModuleScript: return function(S, E) ... S.c77 = function(f,u,a,b) ... end ... end
         E = {ST,KT,RM,C,GR,PE,P,ss,lin,out,lerp,path,view,viewAt,cam,sub,glight,nosheet}. Name the shot by its first clip number (S.c77), write a..b in a comment. I sort them into the film.
 One statement line may be long, but at most 180 local variables in one function (Luau limit 200). No "]==]" in the text. No Greek letters or typographic quotes in code.
 I load it, run the overlap test and the same-surface test, look at start, middle and end of each clip and repair.
