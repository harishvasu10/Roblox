# Short 17, "The Hook" (Roblox Studio, real 4K)

2:40, 128 clips, 4,801 pictures. A sky ship town has a giant on its hook; the boy's Dad is held by it.

- `script/`: storyline, script and the locked voice text.
- `plan/`: clip plan with exact words, camera data, colour plan, sound cues.
- `town/`, `wrathmoor/`: Python builders of the ship town and of the giant.
- `film/`: `Acts1-5.luau` (what happens in each clip), `Film17.luau` / `Rec17.luau` (player and recorder), `glide.py` (one gliding camera per place), `*fix.py` (repairs after the reviews), `README17.txt` (data format).
- `captions/`: one word at a time captions, fast review film builder, checks.
- `finish4k/`: caption strip, joining of the 4K clips (H.264 High, closed GOP 15, ~47 Mbit/s, no edit list) and `cmp.py`, which compares every 4K picture with the approved review film and looks for flicker.
- `thumbs/`, `upload_text.txt`: thumbnail builder, titles, hashtags, first comment.

Lessons: one rope lies in the same place in every clip; loose things never go under the floor; layers of one object never share a side face (flicker); nothing appears or vanishes inside a picture, clouds too; clear old pieces out of the place file before the 4K.

Not here on purpose: voice, music, videos, bought sounds, catalog files, built meshes.

`finish4k/laptop/`: what ran on the filming laptop. `film4k.py` films in true 4K with Studio's capture service, `enc4k.py` checks and encodes beside it, `cap4k.py` adds captions and joins, `final4k.py` is the last check. They need the laptop's own helpers (film_all, play17, world17, engine, guard). In `enc4k.py` the `OK=` line with clips 20 to 24 is only for this film.
