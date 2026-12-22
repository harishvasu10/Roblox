"""python make_kit.py -> ../studio_kit.zip (code, notes) and ../studio_kit_assets.zip (our pictures and meshes). No videos, frames or licensed sounds."""
import os, re, zipfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy")
SKIP = {"node_modules", "__pycache__", "public", "sfx", "v3_before_corrections", "out", "build"}
OK = (".py", ".luau", ".json", ".md", ".mjs", ".js", ".ts", ".tsx", ".css"); BAD = re.compile(r"(?i)(sk_[a-z0-9]{16}|sk-[a-z0-9-]{16}|ghp_\w{16}|xi-api|bearer\s+\w{12}|(api[_-]?key|secret|password|token)\s*[=:]\s*[\"'][^\"']{8}|[\w.]+@(gmail|outlook|yahoo))")
hits, n = [], 0
with zipfile.ZipFile(R + "/studio_kit.zip", "w", zipfile.ZIP_DEFLATED) as z:
    z.write(R + "/STUDIO_WORKFLOW.md", "studio_kit/STUDIO_WORKFLOW.md")
    for d in ("src", "tools", "source", "captions_kit", "lighting_lab"):
        for p, ds, fs in os.walk(os.path.join(R, d)):
            ds[:] = [x for x in ds if x not in SKIP]
            for f in fs:
                if not f.lower().endswith(OK): continue
                q = os.path.join(p, f); t = open(q, encoding="utf-8", errors="replace").read(); m = [] if f == "make_kit.py" else BAD.findall(t)
                if m: hits.append((os.path.relpath(q, R), [str(x)[:60] for x in m[:3]])); continue
                z.writestr("studio_kit/" + os.path.relpath(q, R).replace("\\", "/"), re.sub(r"(?i)\bharish\w*", "the owner", t)); n += 1
print("code files", n, "left out because of a match:", hits)
F = sorted((os.path.getsize(os.path.join(p, f)), os.path.join(p, f)) for p, _, fs in os.walk(A) for f in fs)[::-1]; part = [[], [], []]; size = [0, 0, 0]
for s, f in F: k = size.index(min(size)); part[k].append(f); size[k] += s      # shared folder takes 20 MB a file
for k in range(3):
    o = f"{R}/studio_kit_assets_{k + 1}.zip"
    with zipfile.ZipFile(o, "w", zipfile.ZIP_DEFLATED) as z: [z.write(f, "studio_kit/assets/bubbleboy/" + os.path.relpath(f, A).replace("\\", "/")) for f in part[k]]
    print(os.path.basename(o), len(part[k]), round(os.path.getsize(o) / 1e6, 1), "MB")