"""Downloads the chosen sounds: Mixkit (Sound Effects Free License) and a few MyInstants candidates -> source/sfx/"""
import re, urllib.request, urllib.parse, os, html, json, wave
D = r"C:\Users\Admin\Downloads\roblox_studio_sample\source\sfx"; os.makedirs(D, exist_ok=True)
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read()
W = {"boom": ["Big cinematic impact", "Movie trailer epic impact", "Golem stomp c", "Deep heartbeat impact"], "click": ["Quick switch click", "Mechanical tool click", "On or off light switch tap", "Plastic bubble click"], "static": ["Short static noise", "Long static noise", "Static electric glitch", "Glitch static", "Short impact static"],
     "whoosh": ["Fast whoosh transition", "Air woosh", "Cinematic whoosh fast transition", "Arrow whoosh"], "swoosh": ["Short wind swoosh", "Fast small sweep transition", "Speeding swoosh"], "laugh": ["Big crowd laughing", "Crowd laugh", "Laughing children indoors", "Cartoon giggle"], "win": ["Huge crowd cheering victory", "Achievement bell"], "children": ["Vocal kids playing and screaming", "Loud children crowd outdoors"],
     "glass": ["Glass break with hammer thud", "Sweeping glass debris"], "lava": ["Bubbling volcano lava", "Volcano lava bubble"], "magic": ["Magic wand sparkle", "Fairy magic sparkle", "Magic notification ring"], "cartoon": ["Metallic boing hit", "Boing hit sound", "Cartoon falling whistle"], "rock": ["Explosion with rocks debris", "Stone debris falling", "Stones and rocks falling"],
     "electricity": ["Electricity lightning blast", "Heavy electric shockwave impact", "Electric buzz glitch", "Electronics power up"], "hiccup": ["Little cartoon creature hiccup"], "bubble": ["Cartoon bubble pop", "Water bubble", "Liquid bubble", "Soap bubble sound", "Game balloon or bubble pop"], "door": ["Heavy sliding door"], "impact": ["Big cinematic impact", "Movie trailer epic impact", "Golem stomp c", "Quick zoom impact", "Impact of a blow", "Bomb drop impact"],
     "horror": ["Terror transition", "Horror impact"], "suspense": ["Cinematic suspense swell", "Dark cinematic room tone"], "tv": ["Game show buzz in"], "pop": ["Long pop", "Hard pop click"]}
got = {}
for q, names in W.items():
    h = get(f"https://mixkit.co/free-sound-effects/{q}/").decode("utf8", "replace")
    # one title, then its own file link: cut the page at each title / link and pair the ones inside one card
    cards = re.split(r'(?=<div[^>]*class="[^"]*item-grid__item)', h)
    for c in cards:
        t = re.search(r'item-grid-card__title"[^>]*>\s*(.*?)\s*</h2>', c, re.S); u = set(re.findall(r"active_storage/sfx/(\d+)/", c))
        if t and len(u) == 1 and html.unescape(t[1]) in names and html.unescape(t[1]) not in got: got[html.unescape(t[1])] = u.pop()
for t, i in got.items():
    p = f"{D}\\mk_{i}_{re.sub('[^a-z0-9]+', '_', t.lower())}.wav"
    if not os.path.exists(p):
        try: b = get(f"https://assets.mixkit.co/active_storage/sfx/{i}/{i}.wav")
        except Exception as e: print("not offered", t, i, e); continue
        assert b[:4] == b"RIFF", t; open(p, "wb").write(b)
print("mixkit", len(got), "missing", sorted({n for v in W.values() for n in v} - set(got)))
for q in ("hiccup", "knocking on glass", "glass knock", "window knock"):
    h = get("https://www.myinstants.com/en/search/?name=" + urllib.parse.quote(q)).decode("utf8", "replace"); print("MI", q, [(a, html.unescape(b)) for a, b in re.findall(r"play\('([^']+\.mp3)'.*?class=\"instant-link[^>]*>([^<]*)<", h, re.S)][:14])
json.dump(got, open(D + "\\mixkit_ids.json", "w"), indent=1)
