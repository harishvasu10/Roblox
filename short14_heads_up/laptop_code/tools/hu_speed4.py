"""python hu_speed4.py : at which moment does a capture take its picture, and can several run at once? A plate in front of the camera shows the number of the frame as a colour."""
import sys, json, time, base64, io; sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test
from studio import Studio
from filmio import awake
from PIL import Image
guard.start("hu_speed", minutes=2, mingb=1.0, minpc=6); eh_test.calm(45); s = Studio(); c = s.c
def num(b):
    im = Image.open(io.BytesIO(b)).convert("RGB"); r, g, _ = im.getpixel((im.width // 2, im.height // 2)); return round(r / 32) * 8 + round(g / 32), im.size
try:
    awake()
    for t in c.req("tools/list", {}, 20)["result"]["tools"]:
        if t["name"] == "screen_capture": print(t.get("description", "")[:700], json.dumps(t["inputSchema"])[:900])
    print(s.luau('''local c=workspace.CurrentCamera local g=Instance.new("ScreenGui") g.Name="HUcount" g.IgnoreGuiInset=true local f=Instance.new("Frame") f.Size=UDim2.fromScale(.3,.3) f.Position=UDim2.fromScale(.35,.35) f.BorderSizePixel=0 f.Parent=g g.Parent=game:GetService("CoreGui") shared.cn=0 shared.ch=game:GetService("RunService").RenderStepped:Connect(function() shared.cn+=1 local n=shared.cn%64 f.BackgroundColor3=Color3.fromRGB((n//8)*32,(n%8)*32,0) end) return "on"'''))
    def cn(): return int(s.luau("return shared.cn").strip().strip('"'))
    def go(k, gap):
        ids = {}; t0 = time.time(); n0 = cn(); got = []
        for j in range(k):
            c.i += 1; ids[c.i] = (j, time.time() - t0, 0); c.send({"jsonrpc": "2.0", "id": c.i, "method": "tools/call", "params": {"name": "screen_capture", "arguments": {"capture_id": f"HU_{j}", "datamodel_type": "Edit", "studio_id": s.id}}}); time.sleep(gap)
        end = time.time() + 30
        while len(got) < k and time.time() < end:
            try: m = c.q.get(timeout=1)
            except Exception: continue
            if m.get("id") in ids:
                b = [x for x in m.get("result", {}).get("content", []) if "data" in x]; got.append((ids[m["id"]][0], round(ids[m["id"]][1], 2), round(time.time() - t0, 2), num(base64.b64decode(b[0]["data"])) if b else str(m)[:200]))
        n1 = cn(); print(f"{k} at once, gap {gap}: counter {n0} -> {n1} ({n0 % 64} -> {n1 % 64}) in {time.time() - t0:.1f} s; (number, asked, came, counter shown mod 64, size):", got, flush=True)
    go(1, 0); go(1, 0); go(4, .25); go(4, 0)
finally:
    try: print(s.luau('if shared.ch then shared.ch:Disconnect() end local g=game:GetService("CoreGui"):FindFirstChild("HUcount") if g then g:Destroy() end shared.ch=nil return "off"'))
    except Exception as e: print(e)
    s.close()
guard.report()
