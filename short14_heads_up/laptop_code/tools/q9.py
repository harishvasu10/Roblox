import os, shutil, time
R = "SHORT14_FOLDER/"
b = R + "backup_2812/src_before_filming_2912"
if not os.path.exists(b): shutil.copytree(R + "src", b)
n = sorted(int(f[:5]) for f in os.listdir(R + "film/review") if f.endswith(".jpg")); g = []
for f in n:
    if g and f == g[-1][1] + 1: g[-1][1] = f
    else: g.append([f, f])
print("already filmed:", g)
open(R + "PROGRESS.md", "a", encoding="utf-8").write(f"""
## {time.strftime('%d.%m. %H:%M')} IST - road A everywhere, light per scene, filming starts
- the owner picked road A (smooth slabs); pages: roads, five times of day (d91fdc2f-2e12-464e-80fc-960f5beb6c5f).
- fix16 to fix24 applied: road A, contact shadows, matte ground, lower leaves, clock hands show the time (PL.TIME), low sun with long shadows (gold, sunset), beige-rose slabs at sunset, soft lamps.
- the owner: opening (shots 1-3) at NIGHT; after sunset, before night = 'late' (violet, clock 7:15, first lamps): shots 18, 30, 31, 32, 52, 70. Sunset stays: 8, 10, 11, 15, 16, 69. Shot 53 fades from pink to night while the lamps go out.
- eh_jump.py + eh_jump2.py: jump finder without filming, whole film: only planned cuts left (1459, 3603). Repaired: shot 45 (creature stands up), shot 36 (hero sits down).
- Checked: joints still in two moving tests, captions white and red readable.
- Now: python eh_run.py review 1 80 520 ; shots 7 and 9 were already whole. Doubts: clip 57 says 'at sunset' but now plays just after sunset (the owner's wish).
""")
