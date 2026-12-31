"""python s10_revpage.py v1 : after s10_review.py. Makes film.mp4 (one small file for the player) and index.html in review_page_<v>."""
import sys, os, subprocess, hashlib, html, glob
R = r"SHORT14_FOLDER" + "\\"; F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc" + "\\"
V = sys.argv[1]; P = R + f"review_page_{V}\\"; ph = R + f"backwards_review_{V}_phone.mp4"
for k in ("1", "2"): subprocess.run([F + "ffmpeg.exe", "-y", "-v", "error", "-i", ph, "-c:v", "libx264", "-preset", "fast", "-b:v", "1220k", "-pass", k, "-passlogfile", R + "p3", "-threads", "8"] + (["-an", "-f", "null", "NUL"] if k == "1" else ["-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", P + "film.mp4"]), check=True, creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS, cwd=F)
sha = hashlib.sha256(open(ph, "rb").read()).hexdigest(); parts = sorted(os.path.basename(p) for p in glob.glob(P + "part_*"))
WEAK = [("The whole film", "the camera is still calmer than in Locker Man and Short 9. The measure is 10.3, the goal is 15 to 22. The calmest parts are clips 22 to 29, 42 to 70, 103 to 119, 129 to 149, 152 to 164 and 168 to 184."),
 ("Clip 10", "there is a fast swing at the start, so for a moment you see mostly the floor and the crowd."),
 ("Clip 15", "the hero passes the left edge for a moment while the camera swings to them."),
 ("Clip 19", "the kid with the orange hat stands partly in front of the hero."),
 ("Clips 42 to 44", "you see the hero and Dad from behind while the book opens, so their faces are hidden."),
 ("Clips 86 and 151", "Inkjaw's head is close to the right edge."),
 ("Clips 89 and 90", "mostly crowd and rats. This is on purpose."),
 ("Clips 91 to 93", "Dad is mostly hidden behind the hero."),
 ("Clips 96 to 98", "the hero is low in the picture, because the star needs the space."),
 ("Clip 103", "the hero and Dad stand close to the right edge at the end."),
 ("Clip 118", "the ring of ink spikes covers the legs of the hero and Dad."),
 ("Clip 120", "Dad's sleeve touches the right edge."),
 ("Clip 177", "the card turns red for one single picture when the word changes. This is a fault. The repair is written, but the clip must be filmed again.")]
open(P + "index.html", "w", encoding="utf-8").write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Backwards review video</title>
<meta name="claude:search" content="Review page for the animated Roblox-style Short Backwards with the creature Inkjaw. Holds the numbered review video of all 184 clips with voice, song, sound effects and captions, a list of weaker clips and one picture of every clip.">
<style>
:root{{color-scheme:dark;--bg:#160f0b;--ink:#f7ead2;--wood:#57301a}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 Georgia,serif;overflow-x:clip}}
header{{background:var(--wood);padding:36px 16px}}
header div,section{{max-width:1240px;margin:auto}}
section{{padding:36px 16px}}
h1,h2{{line-height:1.08;margin:0 0 12px}}h1{{font-size:clamp(32px,6vw,52px)}}h2{{font-size:28px}}
p{{max-width:62ch;margin:0 0 12px}}
video{{display:block;width:min(100%,420px);aspect-ratio:9/16;background:#000}}
.sheet{{overflow-x:auto}}.sheet img{{display:block;width:2400px;max-width:none;height:auto}}
a{{color:#ffd071}}li{{max-width:66ch;margin-bottom:8px}}code{{overflow-wrap:anywhere;font-size:14px}}
</style></head><body>
<header><div><h1>Backwards review video</h1><p>The whole film is ready to watch. Every clip has its number in the top corner.</p></div></header>
<section><h2>The film with clip numbers</h2><p>184 clips, 2 minutes 46 seconds, with voice, song, sound effects and captions. Tell me the number of any clip you want changed.</p>
<video controls playsinline preload="metadata" src="film.mp4"></video>
<p style="margin-top:16px">This is a smaller copy for the phone (720 x 1280). The full 1080 x 1920 file is on your PC.</p></section>
<section><h2>What I think is weaker</h2><ul>{"".join(f"<li><b>{html.escape(a)}:</b> {html.escape(b)}</li>" for a, b in WEAK)}</ul>
<p>In clips 2 and 3 the word reads SH RK. That is the story: the A is missing.</p></section>
<section><h2>All 184 clips</h2><p>One picture of each clip, with its number. Scroll sideways, or <a href="sheet.jpg">open the full sheet</a>.</p>
<div class="sheet" tabindex="0" role="region" aria-label="Sheet of all clips"><img src="sheet.jpg" loading="lazy" alt="One numbered picture from each of the 184 clips"></div></section>
<section><h2>Sharper copy in {len(parts)} parts</h2><p>Only for passing the video on. To watch it, use the player at the top.</p><ol>{"".join(f"<li>{p}</li>" for p in parts)}</ol><p>SHA-256 of the joined file: <code>{sha}</code></p></section>
</body></html>''')
for f in sorted(os.listdir(P)): print(f, os.path.getsize(P + f), hashlib.sha256(open(P + f, "rb").read()).hexdigest())
print("joined", os.path.getsize(ph), sha)
