# SensLight kit for the Bubble Boy film (Roblox Studio)

Light and shadows measured from 28 SensBlox Shorts. **Not run in Studio yet**: the patch script was tested on copies of the film files, the Luau module was not run anywhere. Expect to fix a small error on the first load.

1. Copy `senslight.luau` to `src/`. Copy `patch_senslight.py`, `light_tune.py` and `sens_light_targets.json` to `tools/`.
2. In `tools/`: `python patch_senslight.py`. It adds two lines to `film.luau` and loads the module in `filmio.py`, with backups. It stops without changing anything in a file if the lines it looks for were edited.
3. `python render.py set 1,10,24,43,54,68,80,122` for a first look, then `python light_tune.py` (5 to 10 minutes). It writes its numbers into `senslight.luau` and saves `light_sheet.jpg` next to `sheet.jpg`.
4. `python render.py check` for errors, then stills of a few clips per place. Send `light_sheet.jpg` and those stills back for a side by side with SensBlox **before** the full recording.

What it changes: sun and moon direction, Ambient, exposure, colour strength, bloom and depth of field off, plus one key light with shadows and one back light that follow the shot. `light(m)` still sets clouds, haze, windows and street lamps.

Look out for:
- Party room, school hall, Lily's room, bedroom and booths are found by camera position (`SL.ROOMS`). If a set was moved, change the numbers there.
- Lamps inside the sets were chosen for the old, brighter light. Turn them down if a wall burns out.
- The purple portal behind clips 37 to 43 is flat neon and the strongest colour in the film. Make it darker.
- `fast.py` records many pictures: check that the two extra lights do not make it skip any.

Camera, from checking the old render: speed already matches SensBlox (21% of the picture per second, his is 20). Clips 2, 8, 25, 42 and 108 stop dead, let them end on a slow drift. We push in a bit more than he does (64% against 56%) and pull out twice as often (19% against 9%), so when a clip is being changed anyway, prefer a sideways slide or a tilt.
