"""prints the picture number shown for every clip on the still page (60 % of the clip, some by hand)"""
import json
R = "SHORT14_FOLDER/"
d = json.load(open(R + "kit/egg_hunt_full_clips.json", encoding="utf-8")); d = d if isinstance(d, list) else d.get("clips") or list(d.values())[0]
H = {31: 1015, 37: 1185, 83: 2775, 100: 3342, 109: 3625, 133: 4512}
L = [H.get(c["n"], int(c["startFrame"] + .6 * (c["endFrame"] - c["startFrame"]))) for c in d]
if __name__ == "__main__": print(",".join(map(str, L)))
