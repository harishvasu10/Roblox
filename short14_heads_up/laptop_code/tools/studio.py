"""Helper on top of mcp.py.  python studio.py luau file.luau [Edit|Client|Server]
                             python studio.py shot out.png [x y z  lx ly lz]
                             python studio.py tool name args.json"""
import json, sys, base64, time, os
from mcp import Client

PLACE = os.environ.get("HU_PLACE", "heads_up_classroom_0730.rbxlx")   # our Short 14 place

class Studio:
    def __init__(self):
        self.c = Client()
        for _ in range(15):
            r = self.c.call("list_roblox_studios", {})
            try:
                s = [x for x in json.loads(r["result"]["content"][0]["text"])["studios"] if x["name"] == PLACE]
                if s: self.id = s[0]["id"]; self.info = s[0]; return
            except Exception: pass
            time.sleep(1)
        raise SystemExit("sample place not connected: " + json.dumps(r)[:500])
    def tool(self, name, args=None, timeout=900):
        a = dict(args or {}); a["studio_id"] = self.id
        return self.c.call(name, a, timeout)
    def text(self, r):
        if "error" in r: return "ERROR " + json.dumps(r["error"])
        return "\n".join(k.get("text", "<" + k["type"] + ">") for k in r["result"].get("content", []))
    def luau(self, code, dm="Edit", timeout=300):
        return self.text(self.tool("execute_luau", {"code": code, "datamodel_type": dm, "timeout": timeout}))
    def shot(self, out, pos=None, look=None, dm="Edit"):
        a = {"capture_id": "ScreenCapture_1", "datamodel_type": dm}
        if pos: a["camera_position"] = pos; a["look_at_position"] = look
        r = self.tool("screen_capture", a)
        for k in r.get("result", {}).get("content", []):
            if "data" in k: open(out, "wb").write(base64.b64decode(k["data"])); return k["mimeType"]
        return self.text(r)
    def close(self): self.c.close()

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    s = Studio(); a = sys.argv
    try:
        if a[1] == "luau": print(s.luau(open(a[2], encoding="utf-8").read(), a[3] if len(a) > 3 else "Edit"))
        elif a[1] == "shot":
            v = [float(x) for x in a[3:9]]; print(s.shot(a[2], v[:3] or None, v[3:] or None))
        elif a[1] == "tool": print(s.text(s.tool(a[2], json.load(open(a[3], encoding="utf-8")) if len(a) > 3 else {})))
    finally: s.close()
