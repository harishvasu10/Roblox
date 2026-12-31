"""Tiny stdio client for Roblox Studio's own MCP server (StudioMCP.exe).
usage: python mcp.py list
       python mcp.py call <tool> <args.json | -> [out_dir]
"""
import subprocess, sys, json, os, glob, threading, queue, base64, time

def exe():
    c = glob.glob(os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "*", "StudioMCP.exe"))
    if not c:
        raise SystemExit("StudioMCP.exe not found")
    return max(c, key=os.path.getmtime)

class Client:
    def __init__(self):
        self.p = subprocess.Popen([exe()], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE, text=True, encoding="utf-8", bufsize=1)
        self.q = queue.Queue(); self.err = []; self.i = 0
        threading.Thread(target=self._rd, daemon=True).start()
        threading.Thread(target=lambda: [self.err.append(l) for l in self.p.stderr], daemon=True).start()
        self.info = self.req("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                             "clientInfo": {"name": "local-client", "version": "1"}}, 30)
        self.send({"jsonrpc": "2.0", "method": "notifications/initialized"})
    def _rd(self):
        for l in self.p.stdout:
            try: self.q.put(json.loads(l))
            except Exception: self.err.append(l)
    def send(self, m):
        self.p.stdin.write(json.dumps(m) + "\n"); self.p.stdin.flush()
    def req(self, method, params, timeout=300):
        self.i += 1; me = self.i
        self.send({"jsonrpc": "2.0", "id": me, "method": method, "params": params})
        end = time.time() + timeout
        while time.time() < end:
            try: m = self.q.get(timeout=1)
            except queue.Empty: continue
            if m.get("id") == me and ("result" in m or "error" in m): return m
        raise TimeoutError(method + " timed out; stderr: " + "".join(self.err)[-1500:])
    def call(self, tool, args, timeout=300):
        return self.req("tools/call", {"name": tool, "arguments": args}, timeout)
    def close(self):
        try: self.p.stdin.close(); self.p.wait(5)
        except Exception: self.p.kill()

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    c = Client()
    try:
        if sys.argv[1] == "list":
            print(json.dumps(c.info)[:3000]); time.sleep(3)
            for t in c.req("tools/list", {})["result"]["tools"]:
                print("##", t["name"], "-", t.get("description", "")[:900]); print("   ", json.dumps(t["inputSchema"])[:1500])
        else:
            time.sleep(2)
            a = {} if len(sys.argv) < 4 or sys.argv[3] == "-" else json.load(open(sys.argv[3], encoding="utf-8-sig"))
            r = c.call(sys.argv[2], a)
            out = sys.argv[4] if len(sys.argv) > 4 else "."
            if "error" in r: print("ERROR", r["error"])
            for n, k in enumerate(r.get("result", {}).get("content", [])):
                if k["type"] == "text": print(k["text"])
                elif "data" in k:
                    f = os.path.join(out, f"{sys.argv[2]}_{int(time.time())}_{n}.{k['mimeType'].split('/')[-1]}")
                    open(f, "wb").write(base64.b64decode(k["data"])); print("saved", f)
    finally:
        c.close()
