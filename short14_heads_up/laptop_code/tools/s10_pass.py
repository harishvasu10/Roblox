"""Quick check pass without recording: python -u s10_pass.py tag 1-150[,..] [amz]   (shot numbers) or  tag c43-75 m (clips).  Studio window is read directly (about 1 s a picture).
Sheets: look/<tag>_N.jpg, 24 pictures each (8 x 3), 270 x 480"""
import sys, os, re, time, ctypes, ctypes.wintypes as w
import json; ARGV = sys.argv[:]; sys.argv = [sys.argv[0], "x"]
from s10_look import cut, load, R
from studio import Studio
from filmio import play, stop, awake
from PIL import Image, ImageDraw, ImageChops, ImageStat
u, g = ctypes.windll.user32, ctypes.windll.gdi32
try: u.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
except Exception: pass
for f in (u.GetWindowDC, g.CreateCompatibleDC, g.CreateCompatibleBitmap, g.SelectObject): f.restype = ctypes.c_void_p
u.GetWindowDC.argtypes = [w.HWND]; g.CreateCompatibleDC.argtypes = [ctypes.c_void_p]; g.CreateCompatibleBitmap.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int]; g.SelectObject.argtypes = [ctypes.c_void_p] * 2
u.PrintWindow.argtypes = [w.HWND, ctypes.c_void_p, w.UINT]; g.GetDIBits.argtypes = [ctypes.c_void_p, ctypes.c_void_p, w.UINT, w.UINT, ctypes.c_void_p, ctypes.c_void_p, w.UINT]; g.DeleteObject.argtypes = [ctypes.c_void_p]; g.DeleteDC.argtypes = [ctypes.c_void_p]; u.ReleaseDC.argtypes = [w.HWND, ctypes.c_void_p]
def window(word="short10"):
    L = []
    def each(h, _):
        b = ctypes.create_unicode_buffer(300); u.GetWindowTextW(h, b, 300)
        if b.value.endswith("Roblox Studio") and word in b.value: L.append(h)
        return True
    u.EnumWindows(ctypes.WINFUNCTYPE(w.BOOL, w.HWND, w.LPARAM)(each), 0); return L[0]
def grab(h):
    r = w.RECT(); u.GetWindowRect(h, ctypes.byref(r)); W, H = r.right - r.left, r.bottom - r.top; d = u.GetWindowDC(h); m = g.CreateCompatibleDC(d); b = g.CreateCompatibleBitmap(d, W, H); g.SelectObject(m, b); u.PrintWindow(h, m, 2)
    hd = (ctypes.c_uint32 * 10)(40, W, (-H) & 0xffffffff, 1 | (32 << 16), 0, 0, 0, 0, 0, 0); buf = ctypes.create_string_buffer(W * H * 4); g.GetDIBits(m, b, 0, H, buf, hd, 0); g.DeleteObject(b); g.DeleteDC(m); u.ReleaseDC(h, d); return Image.frombuffer("RGB", (W, H), buf, "raw", "BGRX", 0, 1)
def shots():
    L = re.findall(r'^\t\{(\d+), (\d+), "([^"]+)".*?(?:, \{(\d+), (\d+)\})?\},$', open(R + "src/Shots10.luau", encoding="utf-8").read(), re.M); o = [(int(x), int(y) - 1) if x else (cut[int(a) - 1], cut[int(b)] - 1) for a, b, _, x, y in L]
    return o + [(cut[int(a) - 1], cut[int(b)] - 1) for a, b in re.findall(r"\{(\d+), (\d+), -?[\d.]+, ", open(R + "src/Auto10.luau", encoding="utf-8").read())]
if __name__ == "__main__":
    tag, what, wh = ARGV[1], ARGV[2], ARGV[3] if len(ARGV) > 3 else "m"; S = shots(); F = []; print("shots", len(S))
    if what == "raw": grab(window()).save(R + "look/raw.jpg"); sys.exit()
    if what == "strong": F = [(f"{f[0]}{q} {k}", k) for f in sorted(json.load(open(R + "source/film/strong.json"))) if not os.environ.get("ONLY") or str(f[0]) in os.environ["ONLY"].split(",") for q, k in (("a", f[2]), ("m", (f[2] + f[3]) // 2), ("z", f[3]))]
    if what == "rows":   # rows of the new look: python -u s10_pass.py tag rows 1-60 [m|az|amz]
        CL = re.findall(r'^\t\{(\d+), (\d+), "(\w+)", (?:"(\w+)"|(\w+)).*?$', open(R + "src/LookRows.luau", encoding="utf-8").read(), re.M); LN = [l for l in open(R + "src/LookRows.luau", encoding="utf-8") if re.match(r'^\t\{\d+, \d+, "', l)]; assert len(CL) == len(LN), (len(CL), len(LN))
        ZL = list(zip(CL, LN)); md = ARGV[4] if len(ARGV) > 4 else "m"
        for (c1, c2, _, _, _), l in [ZL[i] for p in wh.split(",") for i in range(int(p.split("-")[0]) - 1, min(len(ZL), int(p.split("-")[-1])))]:
            m = re.search(r"\bf = \{(\d+), (\d+)\}", l); x, y = (int(m[1]), int(m[2]) - 1) if m else (cut[int(c1) - 1], cut[int(c2)] - 1); d = {"a": x, "m": (x + y) // 2, "z": y}
            for q in md: F.append((f"{c1}{q} {d[q]}", d[q]))
    if what == "frames": F = [(k, int(k)) for k in ARGV[3].split(",")]
    for p in what.split(",") if what not in ("strong", "frames", "rows") else ():
        c = p[0] == "c"; a, *b = p.lstrip("c").split("-")
        for n in range(int(a), int(b[0] if b else a) + 1):
            x, y = (cut[n - 1], cut[n] - 1) if c else S[n - 1]
            for q in wh: F.append((f"{'c' if c else ''}{n}{q if len(wh) > 1 else ''} {({'a': x, 'm': (x + y) // 2, 'z': y}[q])}", {"a": x, "m": (x + y) // 2, "z": y}[q]))
    s = Studio(); load(s); P = []; last = None; pl = None
    try:
        if not play(s): print("\n".join(l for l in s.text(s.tool("get_console_output", {})).splitlines() if "403" not in l)[-2500:]); raise SystemExit("did not load")
        s.luau('game:GetService("RunService"):BindToRenderStep("Film",3000,function() local F=shared.F if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end end)', "Client"); T0 = time.time(); h = window(); awake()
        NUM = []
        if os.environ.get("NUM"): s.luau(open(R + "tools/s10_num.luau", encoding="utf-8").read(), "Client")
        for t, f in F:
            c = next(k for k in range(184) if cut[k] <= f < cut[k + 1]) + 1; place = 0 if c <= 10 or 32 <= c <= 179 else 1 if c <= 15 else 2 if c <= 21 else 3 if c <= 31 else 4; z = 3.5 if place != pl else .75; pl = place
            r = s.luau(f'local ok,e=xpcall(shared.F.at,debug.traceback,{f}/30) task.wait({z}) return ok and (shared.NUM and "ok "..shared.NUM() or "ok") or e', "Client")
            if r != "ok": print(t, r[:600], flush=True); NUM.append((f, r))
            for go in range(5):
                im = grab(h); th = im.resize((96, 54))
                if last is None or max(ImageStat.Stat(ImageChops.difference(th, last)).mean) > .1: break
                awake(); time.sleep(.5)
            last = th; P.append((t, im))
        print("taken", len(P), round(time.time() - T0), "s", P[0][1].size, flush=True)
    finally: stop(s); s.close()
    x0, y0, x1, y1 = map(int, os.environ["VIEW"].split(",")) if os.environ.get("VIEW") else (0, 0, *P[0][1].size)
    for k in range(0, len(P), 24):
        b = P[k:k + 24]; sh = Image.new("RGB", (270 * 8, 480 * ((len(b) + 7) // 8)))
        for i, (t, im) in enumerate(b):
            im = im.crop((x0, y0, x1, y1)).rotate(90, expand=True); SV = os.environ.get('SAVE'); SV and im.save(SV + '/' + t.replace(' ', '_') + '.jpg', quality=92); im = im.resize((268, 478), Image.LANCZOS); d = ImageDraw.Draw(im); d.rectangle((0, 0, 62, 13), fill=(0, 0, 0)); d.text((2, 1), t, fill=(255, 255, 255)); d.line((0, 333, 8, 333), fill=(0, 255, 0)); sh.paste(im, (i % 8 * 270, i // 8 * 480))
        sh.save(R + f"look/{tag}_{k // 24 + 1}.jpg", quality=88); print("sheet", f"{tag}_{k // 24 + 1}.jpg", flush=True)
