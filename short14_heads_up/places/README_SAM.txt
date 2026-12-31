SAM'S BLUE HOUSE + THE RED RAINCOAT (made 30 Dec, tested in a small preview, see preview.jpg)

1. Pictures: join pictures_*.b64.txt, base64-decode = one .zip with all sh_*.png; copy them into the bubbleboy content folder (the folder of rbxasset://bubbleboy/).
2. Meshes: join meshes_*.b64.txt, base64-decode = one .npz. For every name N: N_p (points, already centred), N_n (normals, int8 / 127), N_t (uv, v goes UP as in Blender / GL), N_i (triangles).
   Write each one as N.mesh into the bubbleboy folder with YOUR mesh writer (the one of tools/hu_room.py), WITH tangents. Do not centre again. Normal maps are GL style (green = up), as computed from height: flip green if your other _n2 maps are the other way.
   Test for the uv direction: the brass things on SH_back_pal must be gold, the school bag blue.
3. Modules: SamProps, Sam14, Coat14 (.luau.txt -> ModuleScripts next to Room14).
   local SM = require(RS.Sam14) SM.init(ST, KT, RM)   local CO = require(RS.Coat14) CO.init(ST, KT, SM)
   Before a Sam clip: classroom folder RM.G away (parent nil), SM.show(true). Before a classroom clip: SM.show(false), CO.hide().
   Every picture: SM.use("A" | "B" | "C" | "out", f, hallLamp, kitchenLamp), SM.crash(nil or seconds), SM.steps(n), SM.door(a), SM.shadow(k), camera, SM.see(ST.C).
   SM.SKY = name of a night sky you have (bf5_night_ is my guess).
4. Clips: SamClips.luau.txt comes next (clips 77 to 137 in and at the house). Please get this place standing in Studio now and send 4 pictures: same cameras as preview.jpg:
   h1 lookAt (-1,8.5,-11)->(-1.5,7,24) fov 52 light A;  h2 (9,7,8)->(-8,8,36) fov 50 light C crash(3) steps(4);  h4 (-10,8,30)->(15,7,22) fov 55 light A;  coat (3,5,20)->(5,3.2,31.4) fov 42, CO.pose{root=CF(5.04,0,31.4), mask="smile", open=.75, btn={1,1,1,1,1,1}, deep=true, turn=-24, t=1}
   Repair what looks different from preview.jpg (brightness, gloss of the tiles, vinyl shine), write me what you changed.
5. Sam in pyjamas = new person "SamP" (dark skin, round yellow glasses, green pyjamas with small dinosaurs, brown slippers). His code comes with SamClips.
