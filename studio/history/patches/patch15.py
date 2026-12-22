import urllib.request
b = urllib.request.urlopen(urllib.request.Request("https://www.myinstants.com/media/sounds/window-knock.mp3", headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read(); print(len(b), b[:3]); open(r"C:\Users\Admin\Downloads\roblox_studio_sample\source\sfx\mi_window_knock.mp3", "wb").write(b)
F = "sfx.py"; s = open(F, encoding="utf-8").read(); open("sfx_code_only.py", "w", encoding="utf-8").write(s)
real = '''
# ---- real recordings: Mixkit (Sound Effects Free License) + one MyInstants knock; these replace the code-made versions above
import glob
_c = {}
def smp(key, a=0, b=None, fade=.04, speed=1):
    if key not in _c:
        f = [p for p in glob.glob(R + "sfx\\\\*") if key in os.path.basename(p) and not p.endswith("json")]; assert len(f) == 1, (key, f); _c[key] = aud.Sound.file(f[0]).rechannel(1).resample(SR, 2).data()[:, 0].astype(float)
    x = _c[key][int(a * SR):int(b * SR) if b else None].copy()
    if speed != 1: x = np.interp(np.arange(0, len(x) - 1, speed), np.arange(len(x)), x)
    n = min(len(x) // 2, int(fade * SR)); x[-n:] *= np.linspace(1, 0, n); m = min(len(x) // 2, 96); x[:m] *= np.linspace(0, 1, m); return norm(x)
code_wobble, code_bloop = wobble, bloop
def fit(x, d): x = x[:int(d * SR)].copy(); n = min(len(x), int(.08 * SR)); x[-n:] *= np.linspace(1, 0, n); return x
def boom(d=1.6): return fit(smp("horror_impact") if d < 1.3 else smp("bomb_drop_impact", 1.85), max(d, 1.3))
def thud(): return smp("impact_of_a_blow", .1, .5)
def click(): return smp("quick_switch_click", 0, .25)
def static(d): x = smp("long_static_noise", .6, 9); return fit(x, d)
def dissolve(d=.8): return mixl((0, fit(smp("static_electric_glitch"), .5), 1), (.05, fit(smp("short_static_noise"), d), .7))
def pop(f=520): return smp("cartoon_bubble_pop", 0, .3, speed=(f / 520) ** .5)
def bloop(f=230, d=.2): return smp("liquid_bubble", 0, .45, speed=(f / 230) ** .5)
def wobble(d=1.0, f=95): return mixl((0, code_wobble(d, f), .55), (0, smp("water_bubble", .05, .3, speed=.7), .8), (d * .45, smp("soap_bubble", .02, .3), .5))
_h = [0]
def hic(f=430): _h[0] += 1; a, b = ((.2, .52), (.84, 1.17))[_h[0] % 2]; return smp("creature_hiccup", a, b, speed=(f / 430) ** .7)
def whoosh(d=.45, lo=300, hi=3800):
    if d <= .5: x = smp("air_woosh", .45, 1.15) if _h[0] % 2 else smp("short_wind_swoosh", .02, .5)
    else: x = smp("speeding_swoosh", .25, 1.7)
    return fit(x, max(d, .4))
def shimmer(d=.9): return smp("magic_wand_sparkle", .04, 1.4)
def crack(): return smp("sweeping_glass", .1, .6)
def shatter(): return mixl((0, smp("glass_break"), 1), (.05, smp("sweeping_glass", .1, 2.6), .5), (0, smp("horror_impact"), .6))
def rocks(d=1.4): return mixl((0, smp("rocks_debris", 0, 2.6, .5), 1), (.1, smp("stone_debris_falling", 2.3, 4.2, .4), .7))
def slide(d=1.0): return fit(mixl((0, smp("heavy_sliding_door", .15, 1.2, speed=.75), 1), (0, code_slide(d), .3)), d)
def lava(d): x = smp("bubbling_volcano_lava", 3, 3 + d, .4); return x
def zap(d=.6): return fit(mixl((0, smp("static_electric_glitch", 0, .6), .8), (.0, smp("electricity_lightning", 1.9, 4), .8)), d)
def boing(): return smp("mk_2894_boing_hit", 0, .8)
def glasspound(n, gap): return fit(mixl(*[(i * gap, _knock(i), .7 + .3 * (i % 2)) for i in range(n)]), n * gap + .2)
def drop(d=.9): return fit(smp("falling_whistle", .55, 2.2), d)
def steps(n, gap): x = smp("impact_of_a_blow", .1, .3); return mixl(*[(i * gap, x, .8 + .2 * (i % 2)) for i in range(n)])
'''
i = s.index("E = []\n"); s = s[:i] + real + s[i:]
s = s.replace("code_wobble, code_bloop = wobble, bloop", "code_wobble, code_slide = wobble, slide\nk_ = np.abs(smp('window_knock')); on_ = np.nonzero(k_ > .3)[0][0] / SR; print('knock at', on_, len(k_) / SR)\ndef _knock(i): return smp('window_knock', max(0, on_ - .005), on_ + .16, .06, speed=(1, .94, 1.05)[i % 3])", 1)
extra = '''at(11, .1, smp("vocal_kids_playing", .45, 2.2), -21); at(24, 0, smp("laughing_children_indoors", 7.0, 8.7), -13); at(23, .7, smp("cartoon_giggle", .1, .6), -20); at(43, 0, smp("big_crowd_laughing", .25, 1.6), -9); at(43, .15, smp("mk_424_crowd_laugh", .3, 1.4), -14); at(44, 0, smp("achievement_bell", 0, .9), -19)
at(4, 0, smp("mk_448", 2, 3.2), -26); at(39, 0, smp("mk_448", 8, 9.36), -27); at(57, 0, smp("mk_448", 14, 15.26), -25); at(107, .1, smp("huge_crowd_cheering", .8, 2.7, .3), -13); at(113, 0, smp("huge_crowd_cheering", 3, 5.2, .5), -21)
at(73, .35, smp("suspense_swell", 2.2, 5.2, .6), -17); at(82, 0, smp("terror_transition", 7.2, 9.7, .4), -19); at(60, 0, smp("dark_cinematic_room", 20, 26.5, .6), -24)
'''
s = s.replace("mix = np.zeros(N)\n", extra + "mix = np.zeros(N)\n", 1)
open(F, "w", encoding="utf-8").write(s)
