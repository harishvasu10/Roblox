import json, sys, base64
sys.stdout.reconfigure(encoding="utf-8")
from mcp import Client
import time
c = Client(); time.sleep(2)
tools = {t["name"]: t for t in c.req("tools/list", {})["result"]["tools"]}
for n in ["execute_luau", "video_capture", "insert_asset", "search_asset", "generate_scene", "generate_material", "get_best_practices"]:
    print("##", n, tools[n]["description"][:2500]); print(json.dumps(tools[n]["inputSchema"])[:1800])
sid = json.loads(c.call("list_roblox_studios", {})["result"]["content"][0]["text"])["studios"][0]["id"]
def show(r):
    for k in r.get("result", {}).get("content", []):
        print(k.get("text", k["type"])[:7000])
    if "error" in r: print(r)
print("=== skills"); show(c.call("list_roblox_skills", {"studio_id": sid}))
print("=== best"); show(c.call("get_best_practices", {"studio_id": sid}))
c.close()
