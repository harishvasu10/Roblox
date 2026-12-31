# Short 14: Heads Up, Seven Up (monster: Grimthumb)

150 clips, 5,124 pictures at 30 a second, 2:50, filmed in Roblox Studio at 2160x3840.

- `script/` story versions and upload text
- `plan/` clip plan, camera plan, places, sound cues, framing template, plan builder
- `studio/` Roblox Studio modules from the film place (text copies)
- `places/` Sam's house, street and small rooms: Luau for the places and the acting of their clips
- `house_tools/`, `small_places_tools/` Python that makes the meshes and textures, and the rough browser preview
- `captions/`, `final4k/` captions, joining the parts, final file (needs a caption font of your own)
- `sound/` mixing scripts only
- `thumbs/` title script and colour work (brighter creature, four wall colours)
- `laptop_code/` all scene code, recorder, checks and 4K assembly from the filming laptop (newest version)
- `tools/` flicker, brightness flicker and same-surface checks

Not here because the repository is public: voice, music, sounds, videos, Roblox catalog files.

## Learned
- Walls that end on the same plane as a door frame flicker: run `tools/coplanar_check.py` before filming.
- Single pictures can be a little too bright without anybody seeing it in stills: run `tools/brightness_flicker.py` on the finished film.
- Cover the caption band before `tools/flicker_check.py`, otherwise it reports every word change.
- Frame rule: top and bottom 25% stay free, action on the middle cross, captions at 64 to 72%.
