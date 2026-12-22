s = open("filmio.py", encoding="utf-8").read()
if "def awake" not in s:
    s += '''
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
'''
    s = s.replace("def play(s):\n", "def play(s):\n    awake()\n", 1); open("filmio.py", "w", encoding="utf-8", newline="\n").write(s)
f = open("fast.py", encoding="utf-8").read(); i = f.index("for n, g in enumerate(G):"); j = f.index('print(s.text(s.tool("start_stop_play"')
if "blank" not in f:
    b = f[i:j].split("\n"); head = b[:2]; body = [l for l in b[2:] if l]
    # the Luau text lines inside the f-string must stay as they are, extra spaces there are harmless
    new = head + ["    for go in range(6):", "        awake(); t1 = time.time()"] + ["    " + l for l in body[:-1]] + ['        mb = os.path.getsize(json.loads(v)["artifacts"]["video"]) / 1e6; bad = awake() or mb / (time.time() - t1) < .12',
          '        print("part", n, g[0], g[-1], r, json.loads(v)["status"], round(mb, 1), "MB", "BLANK, again" if bad else "good", round(time.time() - T0), "s", flush=True)', "        if not bad: break", '    else: print("STOPPED: part", n, "stays blank"); break', ""]
    f = f[:i] + "\n".join(new) + f[j:]; open("fast.py", "w", encoding="utf-8", newline="\n").write(f)
import ast; ast.parse(f); print(f[f.index("for n, g in enum"):])
