# Music book

## What we measured
SensBlox, one full Short (Stairway, 120 s), 22 December 2026. The voice was separated from everything else with Demucs, so "everything else" is music **and** sound effects together.

| | SensBlox |
|---|---|
| Music plus effects under the voice | about 8 dB (6.8 to 10.3 dB from second 5 to 115) |
| First 5 seconds | as loud as the voice |
| Last 5 seconds | louder again, 2.5 dB under the voice |
| Holes with no music or effects | none found, in 5-second blocks |
| Whole film | -14.3 LUFS |

### Music under six competitor Shorts, 22 December 2026
Baseplate "You Won" and "Undefeated", Blocko "Hard Mode" and "Birthday Thief", Volze "The Last Chair" (28 s each, from second 8, measured while they played) and SensBlox "Stairway".

- No clear, strong beat in any of them. No tempo stood out.
- Bass (40 to 120 Hz) is 13 to 26 dB quieter than the band from 120 to 1500 Hz.
- The two Blocko Shorts have almost the same notes and levels underneath, and so do the two Baseplate Shorts. Each channel probably reuses one house track. That is our reading, not a fact.
- No song names are shown on the videos.

These numbers were taken with the voice playing, so the exact notes are not certain. Gneef is not measured.

An earlier vidIQ description of one Baseplate Short says: low eerie drone, a sting on the twist, silence at the very end.

## Our settings
- Music sits **15 dB** under the voice, measured as RMS over the whole film, and drops up to 6 dB more while someone speaks. This matches Short #6, as Harish asked. Effects are added on top. `studio/tools/music_mix.py` does this.
- The "10" in older notes was the setting in the old Short #6 mix script, not the measured result. `music/tools/score.py` still starts at `under_voice_db: 10`. It measures loudness in LUFS, not RMS, and does not lower the music during speech, so check its result against the 15 dB before using it.
- A 4 dB dip from 1 to 4 kHz in the music, where speech is clearest.
- Every piece is set to the same loudness first, so one cue never jumps out.
- Music starts on the first word. No silent intro.
- One fixed gain on the final mix, peak at -1 dB. No compressor.

## The kinds of music

| Kind | When | Sound |
|---|---|---|
| SHOW | the deadly game, its host, its rules | dark but fun, ticking, low plucked bass, organ stabs |
| HERO | the hero and the useless power | small, warm, funny tune that is easy to remember: marimba, plucked strings |
| GAME | a round is being played | driving pulse, 120 to 140 BPM, drums and low strings |
| REVEAL | the secret behind the game | almost no beat, low drone, one lonely note |
| WIN | the useless power wins | full, bright, brass and drums, HERO's key and tempo |
| HOME | the last warm lines | HERO again, then stop before the final line |

Dark rooms: use GAME again with `"lowpass": 700`, so it sounds muffled, then let it open up when the hero finds the way.

## House theme: what Harish wants
Harish did not like 10 ready-made tracks. He asked for one unique, original tune inspired by competitors (not "Numbers", which everybody uses): **not too scary, not too happy, not funky**.

No original theme is approved yet. Harish chose the "Numbers" loop for Bubble Boy, see the rights warning below.

**The tones he likes:** Baseplate "Only Monster" and SensBlox "The Last Hug". Copy the tone, never the notes or the sound.

| | Only Monster | The Last Hug |
|---|---|---|
| Repeats every | 62 s | 22 s |
| New chord | about every 3 s | about every 5.5 s |
| Feel | soft, a little sad, chords slide by half steps | very slow, warm, wide, hardly any tune |
| Drums | none found | none found |

Samples in both tones wait for a later Short in the project folder `music/samples_round3/`.

**Rejected, do not offer again:** the 10 Kevin MacLeod tracks in `music/game_show_free/`, and the soft piano and marimba theme in `music/house_theme/`. The three samples in `music/samples_round2/` were not picked.

The six kinds of music above are the other way to score a Short. Use them only if he asks for music that changes with the story.

## Where music may come from, in this order
0. **Our own tune, written as notes in code** and played with FluidSynth and the FluidR3 sound set (MIT licence). No credits, no credit line. Setup: `apt-get install fluidsynth fluid-soundfont-gm`, plus `mido pedalboard pyloudnorm soundfile` in Python.
1. **ElevenLabs Music**, on Harish's Creator plan. Its current terms allow online commercial use on that plan, except film, TV, radio and studio games, and need no credit. They do not mention Content ID. They cap music at 62 minutes made per month. Cost measured on 22 December 2026: 7.5 credits per second.
2. **Kevin MacLeod (incompetech.com)**, free, but the credit line is required, and his tracks are registered in Content ID. Seven horror tracks with credit text are in the project folder `music/horror/`.
3. **Music Harish licenses himself**, with the licence saved next to the file.

Not allowed:
- **Epidemic Sound**: search works, but this account may not download (checked 22 December 2026). The preview files are not a licence. Use it only if Harish buys a plan that covers the channel.
- Songs bought on iTunes or Spotify, or taken from YouTube. Buying a song does not give the right to use it in a video. This includes "Numbers", the loop from Short #6: use it only with written permission.
- Mixkit's music pages block automatic visits. Harish can download from there by hand.

YouTube asks for an AI label when AI music is the main focus of a video. Background music under a story is not that, as we read [the rule](https://support.google.com/youtube/answer/14328491). Check it again before each upload.

Terms change. Read the [ElevenLabs music terms](https://elevenlabs.io/eleven-music-model-specific-terms) again if the plan or the music model changes.
