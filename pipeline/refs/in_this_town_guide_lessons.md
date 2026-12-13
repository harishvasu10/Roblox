# Lessons from the "roblox-in-this-town" guide (github.com/laSenu/roblox-in-this-town, MIT)

Harish shared it on 2026-12-13. It is a knowledge-only Claude skill for Roblox Studio + Studio MCP (Windows).
No code, characters or maps. Our pipeline (Blender bpy + three.js + headless render) stays; these are the rules we adopt.
Our own summary, not a copy.

## Adopt for Short #4
1. Hook: hero big and readable by 1.5 s (11/12 hits vs 0/5 weak), then pull back to the wide. Fits SensBlox's opening pull-back.
2. Base camera = player camera: FOV 55-70, camera 2-6 m.. (studs) above head height, looking down 15-30 deg, subject plus place in frame.
   Two or more people in 40-60 % of shots; close-ups 10-15 %, never two close-ups in a row; punch-in max 1-1.5 s.
3. Shot mix target: ~50 % wide/full, 30-40 % medium, 10-15 % close, 5-10 % inserts. New place = wide within its first 2 s.
4. Cuts land on the word that names the thing, 0-3 frames early. Same subject twice = 30 deg or 1.5x size change. Keep the 180 deg line.
   One visible change per sentence; no static picture over 3 s unless the stillness is the point.
5. No motion blur in frame-by-frame renders: pans between ~4 deg/s and a whip pan strobe. Travel with the subject, or turn slow or fast.
6. Camera route: blend yaw/pitch (or look-at point), not direction vectors. After a character turns, use a fixed camera for that shot.
7. Night faces: a soft fill light that follows the camera, pointed at the subject, no shadows.
8. Crowds: ~100 clones switching between a few states on the beats (face, pose, prop as a function of time). For us: instanced zombies.
9. Staging: show the sentence literally, then top it (bigger, more). Groups open to camera in a horseshoe. Big things read big only when near + low camera.
10. Workflow: render PLACE 1 ONLY (first 5-15 s) for Harish's yes, then the rest.
11. Composition probe from the plan, every 0.5 s, before rendering: people in frame (0/1/2+), biggest head share of frame height
    (close >= 30 %, medium close 18-30, medium 10-18, full 5-10, wide < 5), FOV, camera height. -> render/composition probe.
12. Quality report on the finished video: first cut/strong motion by 1.5 s, median shot length 1.4-2.6 s, camera moving share,
    saturation 0.45-0.75, brightness 0.27-0.55, flash/black-frame scan, -14 to -16 LUFS, music 8-12 dB under voice.
