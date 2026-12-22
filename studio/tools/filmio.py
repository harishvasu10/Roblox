"""Shared by render.py and fast.py: puts the film into Studio, starts Play, cuts and clip lookup."""
import json, time
CUT = json.load(open("../source/cuts.json")); N = len(CUT) - 1; END = int(round(CUT[-1] * 30))
def clip(f): t = f / 30; return max(k for k in range(N) if t >= CUT[k] - 1e-4)
def load(s):
    import os; SLT = open("../src/senslight.luau", encoding="utf-8").read() if os.environ.get("SENS") else "return {apply=function() end, follow=function() end}"  # SensLight: the test light only when SENS=1, else the film keeps its own light
    A, B = (open(f"../src/{n}.luau", encoding="utf-8").read() for n in ("film", "film2"))
    r = s.luau('local RS=game:GetService("ReplicatedStorage") for _,n in {"Film","Film2","SensLight"} do local o=RS:FindFirstChild(n) if o then o:Destroy() end end local function m(n,c) local x=Instance.new("ModuleScript") x.Name=n x.Source=c x.Parent=RS end m("SensLight",[==[' + SLT + ']==]) m("Film",[==[' + A + ']==]) m("Film2",[==[' + B + ']==]) game.Players.CharacterAutoLoads=false local a,e=loadstring and loadstring("return 1") return "film in"')
    print(r[:300])
def play(s):
    awake()
    print(s.text(s.tool("start_stop_play", {"is_start": True}))[:80]); time.sleep(8)
    r = s.luau('''
pcall(function() game:GetService("StarterGui"):SetCoreGuiEnabled(Enum.CoreGuiType.All,false) end)
local pg=game.Players.LocalPlayer:WaitForChild("PlayerGui") for _,g in pg:GetChildren() do if g:IsA("ScreenGui") then g.Enabled=false end end
pcall(function() game:GetService("TextChatService").ChatWindowConfiguration.Enabled=false game:GetService("TextChatService").ChatInputBarConfiguration.Enabled=false end)
local ok,F=pcall(require,game.ReplicatedStorage.Film) if not ok then return "FILM ERROR "..tostring(F) end shared.F=F return "ready"''', "Client"); print(r[:600]); return "ready" in r
def stop(s): print(s.text(s.tool("start_stop_play", {"is_start": False}))[:80])

def awake():
    """Studio draws nothing while its window is minimised: bring it back behind the other windows, without taking the focus."""
    import ctypes, ctypes.wintypes as w
    u = ctypes.windll.user32; found = []
    u.SetWindowPos.argtypes = [w.HWND, w.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, w.UINT]
    def each(h, _):
        b = ctypes.create_unicode_buffer(300); u.GetWindowTextW(h, b, 300)
        if b.value.endswith("Roblox Studio") and u.IsIconic(h): found.append(h)
        return True
    u.EnumWindows(ctypes.WINFUNCTYPE(w.BOOL, w.HWND, w.LPARAM)(each), 0)
    for h in found: u.ShowWindow(h, 4); u.SetWindowPos(h, 1, 0, 0, 0, 0, 0x13); print("Studio was minimised, brought back behind the other windows", flush=True); time.sleep(3)
    return bool(found)
