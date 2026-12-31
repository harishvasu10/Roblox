import json
K = r"SHORT14_FOLDER\kit_v2b" + "\\"
E = json.load(open(K + "sens_emotions.json", encoding="utf-8")); S = json.load(open(K + "winner_pays_camera_v2_frames.json", encoding="utf-8")); S = S if isinstance(S, list) else S["shots"]
E = E.get("emotions", E.get("feelings", E)); print(type(E).__name__, str(list(E.items())[0] if isinstance(E, dict) else E[0])[:500]); print({k: S[0][k] for k in S[0] if k not in ("words", "why")})
rows = E if isinstance(E, list) else [dict(v, name=k) for k, v in E.items() if isinstance(v, dict)]
T = {}
for r in rows:
    n = r.get("name") or r.get("emotion") or r.get("feeling"); T[n] = r
c = {"first": 0, "also": 0, "against": [], "other": []}
for i, s in enumerate(S, 1):
    e = s.get("emotion") or s.get("feeling"); r = T.get(e, {}); L = {k: v for k, v in r.items() if isinstance(v, list)}
    hit = next((k for k, v in L.items() if s["move"] in v), None); c.setdefault("by_" + str(hit), []).append((i, e, s["move"]))
for k, v in c.items():
    if k.startswith("by_"): print(k, len(v), v if len(v) < 14 else "")
