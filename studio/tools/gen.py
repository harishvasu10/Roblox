import sys, json
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
s = Studio()
J = [("Realistic mature oak tree with a thick brown trunk and full leafy green canopy, natural photo-real leaves", {"x": 22, "y": 28, "z": 22}, "none"),
     ("Realistic modern silver-blue four door sedan car, glossy paint, detailed wheels and windows", {"x": 7, "y": 6, "z": 17}, "none"),
     ("Realistic round green garden shrub with dense small leaves", {"x": 6, "y": 5, "z": 6}, "none"),
     ("Realistic black iron vintage street lamp post", {"x": 3, "y": 17, "z": 3}, "none")]
for p, sz, seg in J:
    print(s.text(s.tool("generate_mesh", {"textPrompt": p, "size": sz, "segmentation": seg, "maxTriangles": 15000, "async": True}))[:600])
s.close()
