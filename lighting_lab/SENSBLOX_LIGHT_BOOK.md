# SensBlox light and shadow book

Measured 2026-12-22 from all 28 of his "In this world" Shorts: 2,410 pictures, one every 1.5 seconds, plus 28 full-size pictures for the shadows on faces. Numbers: 0 is black, 100 is pure white, unless it says RGB (0 to 255).

**Measured** = a number from his pictures. **Seen** = judged by eye, no number behind it.

## The seven rules

1. **White is never burnt out (measured).** Pure white covers 0.2% of his picture. His pure white head reads about 230 of 255 in sun, 205 at night. Ours was 2.5% in the middle clip and up to 33%.
2. **One side of the face is darker (measured).** The shaded side of his white head is about 60 to 85% as bright as the lit side, and usually a little bluer. This is what makes the head look round.
3. **One main light, from the side (seen).** It sits to one side and above, about 45 degrees. Never straight from the camera, never equal light from everywhere.
4. **Shadows touch the ground (seen).** Sharp shadow edges in sun. Indoors the edges are soft, but there is always a dark patch right under feet, tables and boxes.
5. **Night is blue with small warm lamps (seen).** The lamp lights the person, the sky and the background stay dark blue. The person is always readable.
6. **Colours are calm (measured).** Colour strength 15 (middle half of his pictures: 10 to 22). Ours was 24. Only one thing per picture is strongly coloured.
7. **A light edge from behind (seen).** A thin bright edge on hair and shoulders separates people from the background. Cool by day, warm at sunset, orange in lava.

**Harish's rule (2026-12-22):** in dark places only the main character is a little brighter than everyone and everything else.

## Targets for each place

| Place | Darkest | Middle | Brightest | Colour | White head: lit / shaded (RGB) | Watch it here |
|---|---|---|---|---|---|---|
| Day | 12-36 | 48-60 | 74-84 | 13-18 | 230 / 193 | Stone Gives You Animal Powers 0:17, Pets Turn Into Ghosts 0:18 |
| Sunset | 4-14 | 34-50 | 66-78 | 16-27 | 208 / 150 | Ocean Pulls Back 0:02, Zombies Chase Sounds 0:48 |
| Night with lamps | 6-11 | 22-32 | 59-72 | 15-28 | 203 / 144 | Don't Get Chased By The Horse 0:24 |
| Moon and stars | 4-9 | 21-30 | 59-70 | 15-24 | 200 / 140 | Guess It Right 1:20 |
| Room by day | 8-26 | 45-71 | 82-91 | 14-24 | 232 / 176 | Guess It Right 0:59, Animal Powers 0:35 |
| Lava and fire | 2-8 | 16-32 | 47-72 | 15-32 | 207 / 178 | Water And Fire 1:14 |
| Dark place, maze | 2-8 | 18-28 | 54-74 | 10-22 | 205 / 165 | Midnight Radio Tower 0:44 and 1:18 |
| Big arena | 7-15 | 32-49 | 74-86 | 15-28 | 215 / 160 | A Rank Above Your Head 0:38 |

The night, maze and room rows are a little brighter than his, because Harish wants rooms readable on a TV. The same numbers for the computer are in `pipeline/light/sens_light_targets.json`.

## How to get it in Roblox Studio

`pipeline/studio/senslight.luau` does this. By hand it is:

1. **Lighting > Ambient and OutdoorAmbient: low** (about 30 to 100). High values fill every shadow with light, and the shadows disappear. This was our biggest mistake (110 to 178).
2. **GlobalShadows on, LightingStyle Realistic.** ShadowSoftness about 0.15 outside, 0.35 inside.
3. **Turn the sun** with ClockTime and GeographicLatitude until it comes from the side of the shot.
4. **Too dark or too bright? Change ExposureCompensation**, not Brightness or Ambient. Exposure keeps the shadows.
5. **One SpotLight with Shadows on** for the face, 50 degrees to the side. **One without shadows** behind for the light edge.
6. **Bloom off, depth of field off.** Harish's rule: crisp light, no haze.
7. **Saturation slightly down** (about -0.1), Contrast slightly up (about 0.1).

## What is not known

- How dark his shadows on the ground are. The hand-picked spots were not reliable.
- His exact light set-up. He does not publish it; rules 3, 4, 5 and 7 come from looking.
- Captions are in his pictures and add a tiny bit of white.
