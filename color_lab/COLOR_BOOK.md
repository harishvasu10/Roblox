# Colour book

For the `colorist` agent. **Measured** = numbers from pictures, 30 December 2026. **Source** = a colourist or a study said it (links at the end). **Judgement** = our own choice, change it when Harish or the results say so.

## 1. The five questions, in this order
A good colourist answers them in this order. Never start with a "cool look".
1. **What must the viewer feel here?** (story)
2. **Where must the eye go first?** (one thing per picture)
3. **Can it be read in black and white?** (light and dark come before colour)
4. **Which colour belongs to whom?** (monster, hero, place)
5. **Does it fit the clip before and after?** (one film, not 144 pictures)

## 2. Emotion
| Feeling | Colour | Light | Look in `grade.py` |
|---|---|---|---|
| Wonder, first sight of a world | clean, a little richer, warm lights and cool shadows | open | `wonder` |
| Joy, win, friends | warm light, clear colours | bright | `joy` |
| Home, love, relief | soft warm, low contrast | calm | `safe` |
| Curiosity, secret | cooler, a bit less colour, one warm spot | slightly dark | `mystery` |
| Waiting, hiding | most colours go quiet, cold shadows | darker, face still clear | `suspense` |
| Fear, dread: the monster is here | cold green-blue shadows, the monster keeps the strongest colour | strong contrast | `fear` |
| Attack, chase, anger | the strongest colour contrast of the film, warm against cold | hard | `danger` |
| Loss, alone, being mocked | little colour, cool | flat, grey | `sad` |
| Flashback | pale, warm, low contrast | soft | `memory` |

Mapping to the feelings in the camera plans (`sens_emotions.json`): wonder, triumph = `wonder` or `joy`; curiosity, understanding = `mystery`; suspense = `suspense`; dread, fear = `fear`; panic, surprise, face_off, determination = `danger`; lonely, sadness, goodbye, mocked = `sad`; love = `safe`; joke = `clean`.

What is known, and what is not:
- **Source (study, Wilms and Oberfeld 2018):** strong colours excite most, grey least. Red excites more than green, green more than blue. Brighter feels more pleasant. So **colour strength and brightness are the main emotion controls**, more than the choice of hue.
- **Source:** horror does not have to be blue or green (Mitch Paulson, colourist of Longlegs), and bright pictures can be scary too (Joanne Rourke).
- **Source:** a colour that comes back becomes an idea. Give the monster ONE colour and keep it for him.
- **Source:** calm the palette first and the one new colour hits harder (WALL-E's green plant among tan and orange).
- **Source:** the tone may shift a little inside a scene when the power changes (The Last Jedi's throne room). It should be felt, not noticed.
- **Judgement:** the exact colours in the table.

## 3. The colour script (before filming)
One line per scene: feeling, main colour, second colour, the one strong colour, brightness 1 to 5. Rules:
- The scene before a big moment is quieter in colour than the big moment.
- Two scenes next to each other must not have the same main colour, unless it is the same place.
- The worst moment has the least or the hardest colour. The end is the brightest and warmest (or the opposite, if the end is a twist).
- **The place never takes the monster's colour.** Write the monster's main colour at the top of the page and pick every sky, wall and floor against it.

| Monster is | Best behind it | Never behind it |
|---|---|---|
| orange, brown wood | blue, blue-grey, violet dusk | orange sunset, warm lamp light, brown walls |
| red | teal, pale blue, cream | red, dark brown |
| green | orange, violet, warm cream | grass, leaves, teal |
| purple, blue | warm yellow, orange, pale sky | night blue |
| pale, cream | dark blue, dark red | cream walls, fog |
| black | light sky, fire, bright room | night, dark room (or give it a light edge) |

## 4. Contrast
There are seven kinds (Johannes Itten): light and dark, warm and cold, opposite colours, pure and dull, different hues, big and small areas, and the eye's own after-colour. The first four do nearly all the work.
- **Light and dark first.** Turn the picture grey. If the monster is gone, no colour will save it.
- **Two kinds of contrast on the main figure, not one.** The orange thumbnail had light and dark contrast (-20) and still failed, because the sky had 99% of the monster's colour.
- **One loud thing.** About 60% quiet main colour, 30% second colour, 10% strong colour. The 10% is the face, the eyes or the danger.

## 5. Our numbers (measured)
| | Colour strength, middle picture | 9 of 10 pictures between |
|---|---|---|
| SensBlox (Stairway, 61 pictures) | 18 | 9 and 32 |
| Baseplate (16 best covers) | 16 | 9 and 28 |
| **Ours, Egg Hunt review v2 (144 clips)** | **27** | **13 and 38** |
| Our 25 thumbnails | 27 | 19 and 38 |

- **Film: aim for 15 to 22.** Ours is about one and a half times as colourful as both, everywhere at once, so nothing is special. This agrees with the older light study (15.5 over 28 SensBlox films).
- **Thumbnails: 25 to 40 is fine.** They have half a second and stand among other bright pictures.
- Limits in `color_check.py`: ONE COLOUR = 90% of all colour within one slice of the colour circle and strength 28 or more. TOO COLOURFUL = strength over 32. FLAT = less than 42 between dark and bright. TOO DARK = middle under 16.
- Standing out: `shared` = how much of the figure's colour the background near it has too. BLENDS from 65%, unless it is 30 lighter or darker. Tested on 17 figures in 14 of our and Baseplate's pictures: orange Egg Hunt 99, blue 34, purple 39. One flag was wrong by eye (Baseplate's navy monster on a grey-blue road, 72%), so **a flag means look**.

What Egg Hunt taught us (review v2, not the final file):
- 15-16, 19-23, 29-32, 125-126: orange sky, orange ground, orange monster: 90 to 96% one colour. The most dangerous scenes had the weakest monster.
- 132-137 inside Clutchmaw: all orange-brown. Fits the story (warm and safe), but the kids need one cool light.
- 140-144 the end: strength 41, the loudest of the film. Good place for it, still 5 to 8 too much.
- 1-7 night: orange on blue. This is the best colour in the film.

## 6. Tone
- White is white: the hero's skin stays pure white in every look. It is the viewer's anchor.
- Black is not empty: detail in dark places, faces always readable, also on a TV.
- Tint the shadows more than the lights. Tinted white looks like a mistake, tinted shadow looks like mood.
- No glow, no haze, no blur (Harish).
- Not everything may be colourful: when all is loud, nothing is.

## 7. Matching
- One master picture per place. Match all clips of that place to it (Rourke's way of working).
- Same time of day = same shadow colour. COLOUR JUMP in the checker = same place, next clip, different colour.
- A look may only change on a cut.

## 8. Thumbnails
1. Background = opposite of the monster (table in 3).
2. The monster's eyes or mouth is the strongest colour, then the title.
3. Title: white + yellow. On a yellow or orange background the big word is red `#FF1414` or the background changes.
4. At most three big colours, plus black and white.
5. Check at 90 pixels wide, in grey, and with eyes half closed (`color_check.py` makes all three).
6. It must not look like our last thumbnail: change the background colour each time. Shorts 9, 10, 11, 12 and 13 each had an orange version among their options.
7. Clicks decide, not taste. When YouTube Studio has numbers for two colours, write them here.

## Not known yet
- If calmer colours keep more people watching. Nobody has tested it on our channel.
- The `studio` numbers in `looks.json` are first guesses, not tuned in Roblox Studio.
- SensBlox numbers in the table come from one film, Baseplate from covers only.

## Sources
- Wilms and Oberfeld 2018, Color and emotion: https://www.staff.uni-mainz.de/oberfeld/downloads/Wilms-Oberfeld2018_Article_ColorAndEmotionEffectsOfHueSat.pdf
- Mitch Paulson: https://nofilmschool.com/colorist-mitch-paulson
- Joanne Rourke: https://nofilmschool.com/joanne-rourke-colorist
- Walter Volpatto, The Last Jedi and Dunkirk: https://www.motionpictures.org/2018/03/last-jedi-dunkirks-colorist-subtly-manipulated-feelings/
- Pixar's colour scripts (Danielle Feinberg), Moonlight, WALL-E: https://www.ted.com/ideas/how-color-helps-a-movie-tell-its-story/
- Roblox ColorCorrectionEffect: https://create.roblox.com/docs/reference/engine/classes/ColorCorrectionEffect.md
