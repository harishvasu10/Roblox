import json, time, sys
sys.stdout.reconfigure(encoding="utf-8")
from mcp import Client, exe
import subprocess
print(subprocess.run([exe(), "--help"], capture_output=True, text=True, timeout=15, stdin=subprocess.DEVNULL))
c = Client()
for i in range(5):
    print(json.dumps(c.req("tools/list", {}))[:600]); time.sleep(4)
print("queued", [json.dumps(c.q.get())[:300] for _ in range(c.q.qsize())])
print("stderr", "".join(c.err)[-2500:])
c.close()
