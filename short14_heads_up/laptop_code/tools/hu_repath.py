"""Changes the folder in every copied tool and source from short13 (and short13/intro_ABC) to short14. Only touches files under roblox_studio_short14."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
assert os.path.basename(ROOT) == "roblox_studio_short14", ROOT
n = m = 0
for sub in ("tools", "src", "captions_kit"):
    for d, _, fs in os.walk(os.path.join(ROOT, sub)):
        for f in fs:
            if not f.endswith((".py", ".luau", ".mjs", ".json", ".js", ".txt")) or f == "hu_repath.py": continue
            p = os.path.join(d, f); raw = open(p, "rb").read()
            new = re.sub(rb"roblox_studio_short13(?:[\\/]{1,2}intro_ABC)?", b"roblox_studio_short14", raw)
            new = new.replace(b"short13.rbxlx", b"short14.rbxlx")
            if new != raw:
                open(p, "wb").write(new); n += 1
            for i, l in enumerate(new.split(b"\n"), 1):
                if re.search(rb"short13|intro_ABC|roblox_studio_short1[0-2]|roblox_studio_sample", l):
                    m += 1; print(f"left {sub}/{f}:{i}: {l.strip()[:150].decode('utf-8','replace')}")
print("files changed", n, "| lines that still name an older folder", m)
