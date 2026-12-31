CLIPS IN AND AT SAM'S HOUSE (77-85, 88-103, 105-106, 112-131, 134-137), tried out in a small preview with Grimthumb only as a rough shape. sheet_1 to sheet_5.jpg = what each clip should look like (sheet_5 is newest: it replaces c128, c134, c135, c136 in sheet_4) (yellow line = 25 %, blue = caption band, pink = 42 and 58 %).

1. pictures2.b64.txt = one zip: pat_dino.png, aw_face_blank.png -> bubbleboy folder. NEW versions of Sam14 (door angle is remembered) and Coat14 (thumb tip).
2. SamCast = Sam in pyjamas "SamP" and the kid from 1985 "Neon". In Cast14, C.build(), directly before the last loop (the one that switches off small shadows) add:
   require(script.Parent:WaitForChild("SamCast"))(C, KT, {rig = rig, extra = extra, hair = hair, faces = faces, round = round, disc = disc, ell = ell})
   SamProps must already be in KT.MF only for the coat, not for this. Pants pattern: pat_dino.png.
3. SamClips: local S2 = {} require(RS.SamClips)(S2, {ST = ST, KT = KT, RM = RM, C = C, GR = GR, P = SM, CO = CO})   after GR.build, SM.init and CO.init.
   S2.SamX.T = {name = {first picture, last picture}} for all 31 shots. Play one with S2.c98(f, (f - a) / (b - a), a, b). They call ST.lampsBegin themselves, take the classroom away (RM.G.Parent = nil), hide everybody else and set the camera with ST.aimAt; ST.lampsEnd afterwards as usual.
   Before a classroom clip: RM.G.Parent = workspace, SM.show(false), CO.hide(), C.hide("SamP"), C.hide("Neon"), S2.SamX.cube(nil), S2.SamX.fly(nil).
4. Faces used: smile joy startled worried scared curious amazed proud nervgrin yell blink oneeye; the coat's face: smile, blank, startled.
5. PLEASE CHECK AND REPAIR (I could not see him properly): Grimthumb's face, lids and lid of the desk (brow 104 outside, 122 when he leans in): six eyes visible in 96-102, 105-106, 119-137, eyes below the 25 % line. Fists (c98: thumb up, taps his chest), hand on the hem (c128), hand at the hood (c134/135), four hands at the cloth (c136), arm reach under 1.25, nothing through the window frame, the curtain, the glass teeth, the bars (outside at z 41.2, so he stays behind z 41.9 until picture 3948).
   Hero and Sam: hands on the door flap (c79), hands over the eyes (c90), hand on the chest (c98), umbrella in both fists (c114).
   Same order as always: stills of start, middle, end > overlap test on every picture > same-surface test > one picture twice > film in one pass > flicker check.
