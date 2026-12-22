from patch_util import edit
edit("../src/film.luau", [
    ("local shakeAmt = 0", "-- how far each clip tips the camera down, so eyes sit near 35% of the height and captions stay clear of faces\nlocal TIP, tip = {9.5, 0, 4, 3, 4, 3, 0, 2, 6.5, 0, 3, 3}, 0"),
    ("CFrame.lookAt(pos, look) * ANG(0, 0, rad(90", "CFrame.lookAt(pos, look) * ANG(rad(-tip), 0, 0) * ANG(0, 0, rad(90"),
    ("S[i](t, (t - CUT[i])", "tip = TIP[i] S[i](t, (t - CUT[i])"),
    ("L.OutdoorAmbient = C3(160, 152, 170)", "L.OutdoorAmbient = C3(172, 154, 150) cc.TintColor = C3(255, 247, 238)"),
    ("L.OutdoorAmbient = C3(130, 138, 172)", "L.OutdoorAmbient = C3(130, 138, 172) cc.TintColor = C3(255, 255, 255)"),
    ("L.OutdoorAmbient = C3(142, 148, 160)", "L.OutdoorAmbient = C3(160, 152, 148) cc.TintColor = C3(255, 249, 242)"),
])
