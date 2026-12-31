# sounds of shots 17 to 80, run by eh_sound.py (uses its functions)
def steps(n, d, k=.4, fade_=0): return mix(*[(i * d, step(k), max(.05, 1 - fade_ * i)) for i in range(n)])
def tiny(n, d): return mix(*[(i * d, claw(), .8 + .2 * (i % 2)) for i in range(n)])
def zipper(d=.45): t = T_(d); return fade(norm(filt(nz(d)[:len(t)], 1500, 7000) * (.3 + .7 * (np.sin(2 * np.pi * 62 * t) > 0))), .02, .05)
def lidmetal(): return mix((0, tin(), 1), (.03, S_("clink_2"), .5), (.10, tin(), .4))
def snore(d=1.0): return filt(deepcreak(d, 60), 40, 500)
def rattle(d=.5): return mix(*[(x, S_("clink_1", 0, .2), rng.uniform(.3, 1)) for x in np.sort(rng.uniform(0, d - .1, 9))])
def quiet(d): return low(wind(d), 200)
# air of the places
for a, b, f, db, n in ((1039, 1210, wind, -31, "alley: evening wind"), (1210, 1257, crickets, -27, "crickets"), (1257, 1399, crickets, -25, "night garden"), (1399, 1428, birds, -32, "kitchen morning"), (1428, 1459, lambda d: kids(0, d), -27, "party"), (1459, 1541, birds, -30, "birds"), (1541, 1814, birds, -27, "park: birds"), (1767, 1814, wind, -30, "wind comes up"), (1814, 2045, wind, -30, "square: evening wind"), (2045, 2174, crickets, -31, "crickets outside"), (2174, 2241, quiet, -27, "dark room, no crickets"), (2241, 2438, quiet, -29, "closet"), (2438, 2564, birds, -30, "morning birds"), (2564, 2598, quiet, -30, "stairs"), (2598, 2714, birds, -26, "front yard: birds"), (2714, 2801, birds, -34, "hallway"), (2801, 2946, birds, -28, "street: birds"), (2946, 2972, lambda d: crowd(0, d), -29, "market"), (2972, 3137, wind, -31, "evening street"), (3137, 3201, wind, -29, "wind dies"), (3201, 3603, wind, -27, "night wind"), (3603, 3649, quiet, -22, "inside the long hall"), (3649, 3739, wind, -27, "night wind"), (3756, 4087, quiet, -31, "still night"), (4087, 4160, crickets, -30, "crickets again"), (4160, 4274, wind, -31, "evening wind"), (4274, 4404, crickets, -30, "still night"), (4404, 4645, quiet, -30, "warm hall"), (4645, 4756, birds, -26, "sunrise birds"), (4756, 4851, birds, -30, "square: birds")): BED(a, b, f, db, n)
# 17, 18 Max and the can
T(1039, .0, mix(*[(i * .18, tin(), .9) for i in range(4)]), -15, "can on two feet"); K(1039, .90, tin(), -11, "the can sits down"); K(1039, 1.02, lidmetal(), -13, "the lid lifts, he looks out")
T(1133, .08, lidmetal(), -11, "claw lifts the lid"); T(1133, .2, deepcreak(.8), -16, "he bends down"); T(1133, 1.10, mix((0, deepcreak(.5), 1), (0, wood(95, .4, 9), .6)), -14, "the ramp"); K(1133, 1.93, GULPW, -5.5, "DOORS SLAM, GULP"); T(1133, 2.08, mix((0, tin(), 1), (.16, tin(), .7), (.34, tin(), .5), (.55, tin(), .3)), -14, "the can rolls"); T(1133, 2.1, mix(*[(i * .07, S_("clink_1", 0, .1), 1 - i * .15) for i in range(6)]), -22, "his glasses spin")
# 19 to 21 night, the henhouse on the hill
T(1210, .10, whoosh(.45, 500, 5000), -18, "curtain"); [K(1257, .23 + i * .24, claw(), -19, "a little light goes on") for i in range(5)]; T(1257, 1.7, steps(4, .2, .2), -26, "steps on boards, far away"); T(1350, .05, straw(.35), -20, "blanket up"); T(1350, 1.2, whoosh(.3, 300, 3000), -19, "blanket down")
# 22 to 24 toaster, balloon, leaf, chicken
K(1399, .33, mix((0, tin(), .8), (0, S_("pop"), 1)), -11, "TOASTER"); T(1399, .42, S_("breath"), -18, "he jumps")
T(1428, .1, filt(creak(.6, 210), 200, 1600), -19, "balloon rubs, dry"); T(1428, .0, steps(4, .26, .4), -20, "steps on grass"); T(1428, 1.05, steps(6, .15, .5), -18, "he runs"); T(1428, 1.2, leaves(.7), -19, "one leaf")
T(1496, .1, kids(0, 1.4), -17, "kids cluck and laugh"); T(1496, .3, S_("~laughing_children", .5, 1.2), -19, "laughter")
# 25, 26 the bush and the egg
T(1541, .0, steps(4, .15, .6), -16, "he runs"); T(1541, .62, whoosh(.35), -14, "he jumps"); K(1541, .88, mix((0, straw(.5), 1), (0, leaves(.5), .8)), -9, "INTO THE BUSH"); T(1541, 1.1, leaves(.35), -18, "leaves settle")
K(1585, .34, mix((0, thud(), .8), (.02, wood(260, .15, 30), .6)), -11, "he sits on something hard"); T(1585, 1.27, straw(.4), -17, "he takes it out"); K(1585, 1.44, wood(240, .12, 34), -16, "a dull egg")
# 27 gray and warm, 28 into the jacket
T(1647, .1, low(filt(np.sin(2 * np.pi * 98 * T_(.8)) * np.hanning(len(T_(.8))), 60, 400), 300), -19, "low warm hum")
T(1673, .55, tiny(2, .1), -22, "a fingertip on the shell"); K(1673, 1.40, knock(), -16, "something moves inside"); T(1673, 1.85, straw(.25), -20, "under the jacket"); T(1673, 2.12, zipper(.36), -11, "ZIPPER"); K(1673, 2.72, thud(), -17, "pat"); K(1673, 2.96, thud(), -19, "pat")
# 29 it stands up, 30 the red egg
T(1767, .10, leaves(.35), -15, "out of the bush"); T(1767, .55, mix((0, deepcreak(.8), 1), (.1, shingles(.6), .5)), -10, "IT STANDS UP"); T(1767, .8, tiny(5, .05), -16, "lids open")
T(1814, .3, deepcreak(1.0), -17, "he leans over"); T(1814, 1.72, whoosh(.6, 120, 900), -17, "the claw comes down"); K(1814, 2.42, mix((0, claw(), 1), (0, wood(820, .06, 60), .7)), -8, "TICK", .02); T(1814, 3.05, whoosh(.4, 120, 900), -20, "the claw goes back"); T(1814, 3.1, S_("breath"), -18, "relief")
# 31 it smells the jacket, 32 it walks on
K(1922, .22, wood(120, .3, 14), -11, "it stops"); T(1922, .5, deepcreak(.8), -13, "it bends down"); K(1922, .72, foot(), -11, "foot down"); T(1922, 1.35, SNIFF, -7.5, "THE LONG SNIFF")
T(1995, .75, deepcreak(.6), -14, "it turns away"); K(1995, 1.45, foot(), -8, "HEAVY FOOT"); T(1995, 1.22, S_("breath"), -16, "he breathes again")
# 33 to 35 the bedroom
K(2045, 1.95, KN, -8, "KNOCK KNOCK", .10); T(2045, 1.98, mix((0, wood(200, .12, 30), 1), (.24, wood(190, .12, 30), .8)), -17, "the chair moves")
T(2132, .0, steps(4, .13, .5), -16, "he runs to the window"); T(2132, .62, whoosh(.25), -17, "up"); K(2132, .92, KN, -15, "it shakes")
T(2174, .55, fade(filt(creak(.9, 640), 900, 4200), .05, .1), -13, "claw slowly down the glass"); K(2174, .50, tiny(1, .1), -15, "claw on glass"); T(2174, 1.46, mix((0, deepcreak(.45, 70), 1), (0, wood(80, .4, 9), .7)), -8, "THE EYE OPENS"); T(2174, 1.5, S_("breath"), -17, "he gasps")
# 36 to 38 the closet
T(2241, .0, steps(3, .12, .6), -17, "he dives in"); T(2241, .2, whoosh(.3, 400, 4000), -18, "coats"); K(2241, .95, wood(170, .25, 20), -10, "CLOSET DOOR"); T(2241, .3, rattle(.6), -19, "hangers"); K(2241, 1.38, thud(), -15, "he sits down")
K(2297, .33, KN, -9, "KNOCK KNOCK", .10); K(2297, .70, thud(), -16, "he presses down")
[T(2328, .1 + i * .7, rattle(.6), -18 - i, "hangers rattle") for i in range(5)]; T(2328, 1.9, crickets(1.6), -29, "the night goes by"); T(2328, 2.5, whoosh(.5, 300, 2400), -19, "a sweater slides off")
# 39 to 41 morning
T(2438, .12, whoosh(.7, 500, 5500), -13, "curtains open"); T(2438, .15, mix(*[(i * .07, S_("clink_2", 0, .1), .7) for i in range(9)]), -20, "curtain rings"); K(2438, 2.2, S_("clink_1", 0, .3), -21, "cup"); T(2523, .5, deepcreak(.6), -21, "wood, outside"); T(2564, .05, steps(2, .16, .5), -18, "on the stairs"); K(2564, .5, S_("splash", 0, .2), -21, "foam drips")
# 42, 43 the yard
T(2598, .0, mix(*[(i * .17, filt(nz(.09), 2500, 9000) * np.hanning(int(.09 * SR)), 1) for i in range(13)]), -23, "sprinkler"); T(2598, 1.1, straw(.35), -19, "toe pulled in"); K(2668, .62, lid(2), -10, "one lid opens"); K(2668, 1.2, lid(1), -11, "and shuts"); T(2668, .74, mix(*[(i * .07, whoosh(.08, 400, 2500), 1 - i * .08) for i in range(9)]), -18, "the bird flies off")
# 44 hallway
T(2714, 1.15, zipper(.4), -13, "zipper"); T(2714, 1.62, straw(.2), -20, "bag"); T(2714, 2.15, hinge(.35), -14, "front door")
# 45, 46 it follows
T(2801, .0, steps(4, .29, .5), -17, "his steps"); [K(2801, t, foot(), -17, "far steps") for t in (.52, 1.02)]; K(2801, 1.33, wood(140, .25, 18), -13, "it sits still"); T(2801, 1.95, deepcreak(.35), -14, "up on its toes")
K(2872, .20, mix((0, thud(), 1), (.02, wood(120, .4, 12), 1)), -8, "RIGHT BEHIND HIM"); T(2872, .3, S_("breath"), -16, "he jumps")
# 47 to 49 school, bus, Mom
T(2899, .15, deepcreak(.4), -15, "up behind the roof"); [K(2899, .30 + i * .05, lid(i), -16, "lids") for i in range(5)]; T(2923, .0, whoosh(.75, 60, 700), -11, "the bus drives off"); K(2923, .55, wood(200, .15, 30), -16, "it sits there"); T(2946, .14, hinge(.5), -10, "THE DOOR BEHIND HER"); T(2946, .3, mix(*[(i * .04, wood(230 + 20 * i, .12, 30), 1) for i in range(6)]), -14, "wooden teeth")
# 50 to 52 Brock, eighty-eight eggs
T(2972, .0, steps(3, .16, 1.0), -13, "Brock steps in"); T(2972, 1.45, straw(.35), -17, "basket"); K(2972, 1.85, eggclack(), -17, "eggs in the basket")
[K(3054, .3 + i * .12, eggclack(), -18, "one egg each") for i in range(3)]; T(3054, 1.55, mix((0, rolling(1.1, 34), 1), (.3, rolling(.9, 26), .9)), -9, "MANY EGGS"); T(3054, 1.6, deepcreak(.7, 130), -18, "the basket creaks"); [K(3054, t, eggclack(), -15, "egg on the stones") for t in (2.1, 2.28, 2.45)]
K(3137, .42, eggclack(), -13, "one more egg"); T(3137, 1.0, whoosh(.9, 60, 500), -17, "the light goes")
# 53 the lamps
[K(3201, t, mix((0, S_("~light_switch_tap", 0, .2), 1), (0, tin(), .35)), g, "LAMP OUT") for t, g in ((.12, -15), (.36, -13), (.60, -11), (.84, -9.5), (1.40, -8))]; T(3201, 1.02, mix(*[(x, tiny(1, .1), 1) for x in (0, .09, .22)]), -18, "it flickers")
# 54 the giant foot
[K(3255, t, foot(), g, "THE GROUND SHAKES") for t, g in ((.10, -10), (.62, -7), (1.12, -6))]; T(3255, .14, rolling(.5, 7), -15, "eggs hop"); T(3255, .66, S_("splash", 0, .4), -13, "puddle"); T(3255, .9, mix((0, deepcreak(1.2), 1), (.2, shingles(.9), .5)), -12, "it stands over him"); [K(3255, 1.3 + i * .06, lid(i), -13, "lids") for i in range(5)]
# 55, 56 sniff, crunch, sniff, crunch
T(3324, .05, SNIFF[:int(.95 * SR)], -8.5, "SNIFF"); K(3324, 1.08, shell(), -6.5, "CRUNCH", .03); T(3324, 1.35, mix((0, eggclack(), 1), (.12, eggclack(), .5)), -15, "shell falls"); T(3324, 1.6, deepcreak(.5, 74), -16, "creak")
T(3390, .0, sniff(.7), -8, "SNIFF, faster"); K(3390, .87, shell(), -5.5, "CRUNCH, harder", .03); T(3390, 1.1, mix((0, eggclack(), 1), (.10, eggclack(), .6), (.2, eggclack(), .3)), -14, "shell falls")
# 57, 58 my jacket, "You"
T(3439, .15, SNIFF, -8.5, "SNIFF"); K(3439, 1.15, knock(), -8, "KNOCK", .08); [K(3486, .13 + i * .012, lid(i), -9, "all lids at once") for i in range(5)]; T(3486, .3, whoosh(.5, 200, 2200), -16, "straw blows"); T(3486, 1.15, whoosh(.7, 200, 2200), -14, "straw blows")
# 59 Mom, 60 the door
T(3550, .0, steps(5, .10, .6), -13, "Mom runs in"); K(3550, .45, thud(), -14, "she takes his hand")
T(3582, .03, hinge(.6), -8, "THE DOORS"); K(3582, .26, mix((0, slam(1.2), 1), (0, wood(100, .5, 10), .7)), -7.5, "they fly open"); T(3582, .6, low(wind(1.6), 500), -10, "air out of the long hall"); T(3582, .9, snore(1.2), -17, "deep wood")
# 61 he shakes, 62 crack
T(3649, .5, rolling(2.4, 46), -14, "eggs rattle on the stones"); T(3649, .8, mix(*[(i * .055, wood(1000 + 40 * (i % 3), .04, 90), .7) for i in range(38)]), -21, "teeth chatter")
K(3739, .10, mix((0, shell(), 1), (0, claw(), .7)), -5.5, "CRACK", .03)
# 64 the tiny roof, 65 the birdhouse
T(3802, .15, zipper(.45), -13, "the zipper, by itself"); K(3802, .86, mix((0, wood(520, .12, 34), 1), (0, S_("pop"), .25)), -10, "small wood pop"); K(3802, 2.02, lid(5), -14, "tiny lid"); K(3802, 2.20, lid(6), -14, "tiny lid")
T(3893, .15, mix((0, wood(480, .1, 40), 1), (.12, wood(520, .1, 40), .9)), -16, "two legs unfold"); K(3893, .96, tiny(2, .05), -13, "it lands"); T(3893, 1.05, mix(*[(i * .05, wood(560 + 60 * (i % 2), .06, 50), .8) for i in range(10)]), -15, "it shakes itself"); T(3893, 1.12, eggclack(), -14, "shell flies off"); K(3893, 2.40, mix((0, wood(400, .2, 24), 1), (.06, eggclack(), .5)), -11, "it falls over")
# 66 knock, knock, 67 light
TK = filt(wood(330, .16, 32), 120, 2600); K(3969, 1.22, mix((0, TK, 1), (.30, TK, .9)), -7, "KNOCK KNOCK, tiny and clear", .10)
T(4027, .4, deepcreak(.5, 80), -17, "one box glows"); T(4027, 1.38, mix(*[(i * .03, lid(i % 5), .8) for i in range(9)], (0, wood(88, .9, 5), .7)), -9, "ALL LIDS OPEN, warm wood"); T(4027, 1.42, low(filt(np.sin(2 * np.pi * 131 * T_(.6)) + .6 * np.sin(2 * np.pi * 196 * T_(.6)), 60, 800) * np.hanning(len(T_(.6))), 600), -17, "warm hum")
# 68 its baby
T(4087, .15, deepcreak(.8, 78), -14, "it kneels down"); K(4087, .85, foot(), -14, "knees"); T(4087, .55, hinge(.45), -16, "doors open"); T(4087, 1.10, tiny(13, .062), -13, "tiny feet run up the wood"); T(4087, 1.95, hinge(.4), -16, "doors close round it"); K(4087, 2.34, wood(150, .3, 16), -14, "softly shut")
# 69, 70 Monday and Tuesday again
T(4160, .1, rolling(.8, 5), -20, "it turns the egg"); T(4160, 1.0, deepcreak(.9, 74), -13, "a sad low creak"); T(4214, .15, tin(), -13, "the can turned over"); K(4214, .5, tin(), -16, "nothing in it"); T(4214, .85, tiny(3, .11), -15, "one careful claw")
# 71, 72
T(4274, .28, steps(2, .2, .6), -14, "one step forward"); T(4274, 1.72, deepcreak(.6, 84), -14, "it looks away"); T(4348, .25, hinge(1.4), -12, "the doors open slowly"); T(4348, .6, low(wind(1.2), 500), -18, "warm air")
# 73 to 76 the nests
T(4404, .3, crowd(0, 2.0), -23, "children murmur"); T(4404, .1, steps(5, .45, .35), -19, "his steps on wood"); T(4404, .8, straw(.7), -19, "straw"); T(4483, .3, straw(.5), -19, "straw"); K(4483, 1.32, S_("breath", 0, .2), -13, "she spits out a feather")
T(4549, .0, whoosh(.75, 300, 3500), -11, "down the slide"); K(4549, .76, mix((0, straw(.5), 1), (0, thud(), .8)), -9, "INTO THE STRAW"); T(4549, .05, kids(0, 1.1), -22, "children laugh")
T(4586, .1, whoosh(.45, 100, 900), -15, "it comes down"); K(4586, .52, mix((0, straw(.7), 1), (0, thud(), .8)), -9, "THE BELLY SITS DOWN"); T(4586, .7, crowd(0, .6), -19, "children groan"); T(4586, .95, straw(.55), -12, "wiggle")
# 77 it leaves
[K(4645, .35 + i * .9, foot(), -10 - 1.5 * i, "heavy steps away") for i in range(3)]; T(4645, .1, tiny(15, .1), -16, "tiny fast steps"); K(4645, 1.66, wood(430, .16, 28), -14, "one fall"); T(4645, 2.2, tiny(10, .1), -18, "up again")
# 78 to 80 the last word
T(4815, .4, S_("breath", 0, .4), -20, "one cough"); T(4815, 1.95, whoosh(.5, 300, 2500), -20, "all turn away"); T(4891, .05, leaves(.4), -22, "one leaf"); T(4891, .70, steps(5, .09, .7), -14, "running feet"); T(4891, .72, S_("~laughing_children", 0, .5), -15, "warm laughter")
