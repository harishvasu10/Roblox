import json, os
m = [i for i in range(5093) if not os.path.exists(f"../frames_v1/{i:04d}.jpg")]; G = []
for i in m:
    a, b = max(0, i - 10), min(5093, i + 9)
    if G and a <= G[-1][1] + 6 and b - G[-1][0] <= 90: G[-1][1] = b
    else: G.append([a if not G else max(a, G[-1][1]) if i - G[-1][1] > 3 else a, b])
json.dump(G, open("../reel.json", "w")); print(len(G), "pieces", sum(b - a for a, b in G), "frames", G)
