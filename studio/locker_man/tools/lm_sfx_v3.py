# blender -b --factory-startup --python-exit-code 1 -P lm_sfx_v3.py -> source/v3_sfx_mix.wav (effects only), v3_voice_only.wav (voice only), v3_voice_sfx.wav, v3_cues.txt
# The sound of review v2 with the changes of version 3: one bang for every door that is seen to shut, scream right after "One", creepy rise on the light in 34.
T_ = r"C:\Users\Admin\Downloads\roblox_studio_locker_man\tools" + "\\"
X_ = open(T_ + "lm_sfx_v2.py", encoding="utf-8").read()
V3_ = r'''
def drop_(clip, *w):
    k = [i for i, q in enumerate(NOTE) if not (q[1] == clip and any(x in q[2] for x in w))]; assert len(k) < len(NOTE), (clip, w); E[:] = [E[i] for i in k]; NOTE[:] = [NOTE[i] for i in k]
# 21: the jump and the scream follow "One" at once
drop_(21, "jumps up", "lands"); at(21, .0, whoosh(.35), -14, "jumps up"); at(21, .75, thud(), -13, "lands")
# 24: her one cup
drop_(24, "coffee splash"); at(24, .30 * D(24) + .28, mixl((0, _knock(1), .8), (.02, smp("water_bubble", 0, .35, speed=.8), 1)), -11, "the cup lands, splash")
# 34: black, then the lamp and the creature on "behind"
drop_(34, "CREEPY rise_b", "chains", "they turn, gasp"); l34 = 42.02 - CUT[33]
at(34, .02, mixl((0, click(), 1), (0, low(), .5)), -15, "every light dies"); at(34, l34, mixl((0, click(), 1), (0, low(), .8)), -9, "THE ONE LAMP comes on"); at(34, l34 - .02, creepy("rise_b", .5, 1.75, .02, .3), -5, "CREEPY rise_b, he stands behind them"); at(34, l34 + .2, chain(.5), -20, "chains")
# doors: one bang each, on the picture where the door is shut
def doors(clip, T, db, big=.9):
    for i, x in enumerate(T): at(clip, x, lslam(big), db - (i % 3), "locker door %d of %d shuts" % (i + 1, len(T)))
drop_(65, "")
drop_(70, "MAX locker", "chest slam"); at(70, .13, lslam(1), -1, "MAX locker SLAMS")
drop_(73, "CHEST SLAM", "lockers slam", "pulled in")
for x in (.13, .50, 1.10): at(73, x, cslam(), -2, "CHEST SLAM")
drop_(74, "LOCKER WAVE"); at(74, .13, cslam(), -2, "CHEST SLAM")
doors(74, [x + .10 for x in (.170, .248, .326, .404, .482, .560, .638, .690, .716, .720, .750, .780, .794, .810, .840, .870, .872, .900, .930, .950, .960, .990, 1.020, 1.028, 1.050, 1.080, 1.110, 1.140, 1.170, 1.200, 1.230, 1.260)], -8, .7)
drop_(86, "SEVEN LOCKERS"); doors(86, [.13, .22, .31, .40, .49, .58, .67], -4)
# 79: the plate tears off on "tore"; 113: the Boo is heard at 128.86 s; 129, 130: one quick breath, the jump and the landing inside the scream
drop_(79, "TEARS the five"); at(79, .44, mixl((0, lslam(), 1), (0, zap(.3), .6), (0, crack(), .5)), -4, "he TEARS the five off")
drop_(113, "HE SCREAMS"); at(113, 128.86 - CUT[112] - .02, mixl((0, growl(.7, 74), 1), (0, whoosh(.6, 200, 3000), .8), (0, smp("horror_impact", 0, 1), .8)), -4, "HE SCREAMS")
drop_(129, "BREATHES IN"); at(129, .06, breath(.58), -8, "HE BREATHES IN"); drop_(130, "lands"); at(130, .58, thud(), -12, "lands")
drop_(105, "CHEST SLAM", "LILY locker"); at(105, .13, cslam(), -1, "CHEST SLAM"); at(105, .26, lslam(), -3, "LILY locker slams")
drop_(144, "LAST SLAM"); at(144, .13, cslam(), 0, "LAST SLAM")
drop_(145, "they fall over"); at(145, .42, smp("fast_small_sweep", 0, .3), -18, "the hug"); at(145, .84, thud(), -7, "they fall over")
b_ = "\ntail = tail.replace(" + b_
'''
Q9_ = '''
def r_(a, b):
    global Q_; assert Q_.count(a) == 1, a; Q_ = Q_.replace(a, b)
r_('b_ = "\\\\ntail = tail.replace(" + b_\\n', V3_)
r_('exec(b_)', 'assert b_.count("locker_voice.wav") == 1; b_ = b_.replace("locker_voice.wav", "locker_voice_v4.wav")\\nexec(b_)\\nsave("v4_full_voice.wav", V); save("v4_full_sfx.wav", sfx)')
exec(Q_)
'''
assert X_.count("\nexec(Q_)\n") == 1 and X_.count('"lm_", "v2_"') == 1
exec(X_.replace('"lm_", "v2_"', '"lm_", "v3_"').replace("\nexec(Q_)\n", "\n" + Q9_))
