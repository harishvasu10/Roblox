"""python s10_page3.py : page for review video v3 (after s10_review.py ... v3 par and s10_revpage.py v3 film)."""
import re, json, html, os
R = "SHORT14_FOLDER/"; s = open(R + "tools/s10_revpage.py", encoding="utf-8").read(); css = re.search(r"<style>(.*?)</style>", s, re.S).group(1).replace("{{", "{").replace("}}", "}")
W = json.load(open(R + "source/film/weak_v3.json", encoding="utf-8")); P = R + "review_page_v3/"
li = "".join(f"<li><b>{html.escape(a)}:</b> {html.escape(b)}</li>" for a, b in W)
open(P + "index.html", "w", encoding="utf-8").write(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Backwards review video 3</title>
<meta name="claude:search" content="Review page for the animated Roblox-style Short Backwards with the creature Slim Inkjaw. Holds the numbered review video with voice, song, sound effects and captions, and one picture of every clip.">
<style>{css}</style></head><body>
<header><div><h1>Backwards review video 3</h1><p>The full film with Slim Inkjaw and the new camera. Every clip has its number in the top corner.</p></div></header>
<section><h2>The full film</h2><p>2 minutes 46 seconds, with voice, song, sound effects and captions. Tell me the number of any clip you want changed.</p>
<video controls playsinline preload="metadata" src="film.mp4"></video>
<p style="margin-top:16px">This is a smaller copy for the phone (720 x 1280). The full 1080 x 1920 file is on your PC.</p></section>
<section><h2>What is new</h2><ul>
<li><b>Inkjaw:</b> he is slim, so he covers less of the picture. You see his whole body more often.</li>
<li><b>Camera:</b> new camera moves in the whole film, like in the Short you sent. Shots change about every 1.1 seconds, and most of them push in.</li>
<li><b>Same as before:</b> voice, song, sounds and captions.</li></ul></section>
<section><h2>What I think is weaker</h2><ul>{li}</ul></section>
<section><h2>All 184 clips</h2><p>One picture of each clip, with its number. Scroll sideways, or <a href="sheet.jpg">open the full sheet</a>.</p>
<div class="sheet" tabindex="0" role="region" aria-label="Sheet of all clips"><img src="sheet.jpg" loading="lazy" alt="One numbered picture from each of the 184 clips"></div></section>
</body></html>"""); print("page ok", len(W))