"""Our own emotion face decals that all keep the round (oval) eyes of the classic Roblox Smile face.
Harish 2026-12-20 04:31 IST: "I want the round eyes one" -> every emotion keeps the same two black ovals;
only the mouth, brows and small extras (tears, sweat, blush) change. Drawn 4x and downsampled for clean edges.
Usage: python3 tools/kit/round_faces.py  -> pipeline/assets/faces_round/<key>.png (512x512 RGBA, Roblox face layout)"""
import math, os
from PIL import Image, ImageDraw

K = 4; S = 512 * K
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "faces_round")
BLACK = (14, 14, 16, 255); BLUE = (90, 170, 245, 255); PINK = (245, 140, 160, 200); TONGUE = (226, 92, 110, 255); WHITE = (255, 255, 255, 255)
EYES = ((188.0, 160.0), (324.0, 160.0)); EW, EH = 48, 52          # big round eyes like the reference (05:01 IST)
EYE_SHIFT = 22                                                     # brows were drawn for the old centres 210.5 / 298.5
ERX, ERY, EO, PR = 48, 52, 10, 19                                   # eye radii, outline width, pupil radius
BROW_DY = 22                                                       # brows sit just above the eyes (fringe covers the forehead)
W = 15                                                             # stroke width at 512


def P(x, y):
    return (x * K, y * K)


def bez(p0, p1, p2, n=60):                                         # quadratic Bezier points (512 space)
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (i / n for i in range(n + 1))]


def stroke(d, pts, w=W, col=BLACK):
    pts = [P(*p) for p in pts]
    d.line(pts, fill=col, width=int(w * K), joint="curve")
    r = w * K / 2
    for x, y in (pts[0], pts[-1]):
        d.ellipse((x - r, y - r, x + r, y + r), fill=col)


def eyes(d, scale=1.0, look=(0.0, 0.0), which=(0, 1)):
    """Round white eyes with a thick black outline and a dot pupil (Harish 05:01 IST: eyes like the reference Short).
    look = pupil offset in 512 px (eyes stay put, the pupil moves: looking up, side-eye...)."""
    rx, ry = ERX * scale, ERY * scale
    pr = PR * (0.8 if scale > 1.1 else 1.0)
    for i in which:
        cx, cy = EYES[i]
        d.ellipse((*P(cx - rx, cy - ry), *P(cx + rx, cy + ry)), fill=BLACK)
        o = EO
        d.ellipse((*P(cx - rx + o, cy - ry + o), *P(cx + rx - o, cy + ry - o)), fill=WHITE)
        px, py = cx + look[0], cy + 3 + look[1]
        d.ellipse((*P(px - pr, py - pr), *P(px + pr, py + pr)), fill=BLACK)


def smiling_eyes(d):
    """Really happy open eyes (Harish 05:36 IST: the old Happy 'looks a little terrifying'): round eyes whose lower part is
    pushed up by the cheeks into a soft curve, pupil looking slightly up, smaller and friendlier than a stare."""
    eyes(d, 0.9, (0, -6))
    for cx, cy in EYES:
        rx = ERX * 0.9 + 4
        cheek = bez((cx - rx, cy + 34), (cx, cy + 8), (cx + rx, cy + 34))
        d.polygon([P(*q) for q in cheek] + [P(cx + rx, cy + 70), P(cx - rx, cy + 70)], fill=(0, 0, 0, 0))
        stroke(d, bez((cx - rx + 8, cy + 30), (cx, cy + 10), (cx + rx - 8, cy + 30)), 10)


def happy_eyes(d):
    """Closed happy eyes (^ ^): laughing, proud, delighted."""
    for cx, cy in EYES:
        stroke(d, bez((cx - 38, cy + 14), (cx, cy - 38), (cx + 38, cy + 14)), 13)


def brows(d, left, right, w=11):                                   # each brow: ((x0,y0),(x1,y1)) in 512 space
    for b in (left, right):
        sh = -EYE_SHIFT if b[0][0] < 256 else EYE_SHIFT
        (x0, y0), (x1, y1) = (b[0][0] + sh, b[0][1] + BROW_DY + 2), (b[1][0] + sh, b[1][1] + BROW_DY + 2)
        # where a brow comes down over an eye, cut the eye off above the brow line (classic cartoon angry / sad look)
        d.polygon([P(x0 - 6, y0 - 4), P(x1 + 6, y1 - 4), P(x1 + 6, 0), P(x0 - 6, 0)], fill=(0, 0, 0, 0))
        stroke(d, [(x0, y0), (x1, y1)], w)


def tear(d, x, y, h=34):
    d.polygon([P(x, y), P(x - 10, y + h * 0.6), P(x + 10, y + h * 0.6)], fill=BLUE)
    d.ellipse((*P(x - 10.5, y + h * 0.6 - 10), *P(x + 10.5, y + h * 0.6 + 11)), fill=BLUE)


def filled(d, pts, col=BLACK):
    d.polygon([P(*p) for p in pts], fill=col)


SMILE = bez((162, 313), (255, 445), (349, 313))


def face(key):
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    happy_eyes(d) if key == "laughing" else (smiling_eyes(d) if key == "happy" else eyes(d))
    if key == "happy":                                            # warm open smile, soft raised brows
        top = [(176, 312), (336, 312)]; arc = bez((336, 312), (256, 412), (176, 312))
        filled(d, top + arc); filled(d, bez((220, 348), (256, 334), (292, 348)) + bez((292, 348), (256, 372), (220, 348)), TONGUE)
    elif key == "big_smile":                                      # open D mouth
        top = [(170, 310), (342, 310)]; arc = bez((342, 310), (256, 430), (170, 310))
        filled(d, top + arc); filled(d, bez((214, 345), (256, 330), (298, 345)) + bez((298, 345), (256, 382), (214, 345)), TONGUE)
    elif key == "laughing":                                       # wide open mouth, tongue, happy brows
        arc = bez((350, 300), (256, 450), (162, 300)); filled(d, [(162, 300), (350, 300)] + arc)
        filled(d, bez((205, 355), (256, 330), (307, 355)) + bez((307, 355), (256, 392), (205, 355)), TONGUE)
        brows(d, ((190, 92), (230, 84)), ((282, 84), (322, 92)))
    elif key == "grin":                                           # toothy grin: white teeth inside a black outline
        top = bez((168, 318), (256, 300), (344, 318)); bot = bez((344, 318), (256, 420), (168, 318))
        filled(d, top + bot, WHITE); stroke(d, top + bot[1:], 12); stroke(d, [(192, 338), (320, 338)], 8)
    elif key == "smirk":
        stroke(d, bez((200, 345), (280, 372), (338, 318)))
    elif key == "confident":
        stroke(d, bez((190, 330), (270, 392), (336, 322)))
        brows(d, ((188, 98), (230, 92)), ((280, 82), (322, 74)))
    elif key == "determined":                                     # brows angled in, firm flat mouth
        brows(d, ((186, 88), (232, 106)), ((280, 106), (326, 88)), 13)
        stroke(d, bez((205, 350), (256, 340), (307, 350)))
    elif key == "calm":
        stroke(d, bez((208, 334), (256, 372), (304, 334)))
    elif key == "thinking":                                       # one brow up, mouth pushed to one side
        brows(d, ((190, 100), (230, 100)), ((280, 80), (322, 90)))
        stroke(d, bez((236, 350), (276, 340), (316, 356)))
    elif key == "unsure":                                         # wavy mouth
        stroke(d, bez((196, 352), (226, 330), (256, 350)) + bez((256, 350), (286, 370), (316, 348))[1:])
    elif key == "worried":                                        # brows up in the middle, small frown
        brows(d, ((188, 100), (230, 86)), ((282, 86), (324, 100)))
        stroke(d, bez((212, 362), (256, 336), (300, 362)))
    elif key == "scared":                                         # raised brows, small open mouth, sweat drop
        brows(d, ((188, 92), (230, 78)), ((282, 78), (324, 92)))
        d.ellipse((*P(234, 336), *P(278, 392)), fill=BLACK)
        tear(d, 372, 96, 44)
    elif key == "surprised":                                      # high brows, round O mouth
        brows(d, ((190, 86), (230, 78)), ((282, 78), (322, 86)))
        d.ellipse((*P(228, 330), *P(284, 400)), outline=BLACK, width=13 * K)
    elif key == "sad":
        brows(d, ((188, 104), (230, 92)), ((282, 92), (324, 104)))
        stroke(d, bez((186, 382), (256, 312), (326, 382)))
    elif key == "crying":
        brows(d, ((188, 104), (230, 92)), ((282, 92), (324, 104)))
        stroke(d, bez((196, 382), (256, 322), (316, 382)))
        for cx, cy in EYES:
            tear(d, cx, cy + EH + 4, 64)
    elif key == "angry":                                          # V brows, frown
        brows(d, ((184, 84), (234, 110)), ((278, 110), (328, 84)), 14)
        stroke(d, bez((200, 376), (256, 336), (312, 376)))
    elif key == "yelling":                                        # V brows, wide open frown mouth
        brows(d, ((184, 84), (234, 110)), ((278, 110), (328, 84)), 14)
        filled(d, bez((180, 400), (256, 300), (332, 400)) + [(332, 400), (180, 400)])
    elif key == "embarrassed":                                    # pink blush, small wobbly smile
        for cx, cy in EYES:
            d.ellipse((*P(cx - 40 + (cx - 254) * 0.9, cy + 58), *P(cx + 4 + (cx - 254) * 0.9, cy + 84)), fill=PINK)
        stroke(d, bez((216, 342), (236, 360), (256, 344)) + bez((256, 344), (276, 362), (296, 342))[1:], 12)
    return im.resize((512, 512), Image.LANCZOS)



# ---- special expression sheet helpers (Harish 04:36 IST, from studying how a hit Short matches faces to script lines) ----
def eyes_at(d, dx=0.0, dy=0.0, scale=1.0, which=(0, 1)):
    """Eyes stay in place; the pupils look by (dx, dy)."""
    eyes(d, scale, (dx * 0.8, dy * 0.8), which)


def lids(d, drop=0.42, tilt=0.0, w=10, dx=0.0):
    """Half-lidded round eyes (smug / sly / bored / deadpan): cut the top of each oval flat and draw the lid line."""
    for i, (cx, cy) in enumerate(EYES):
        cx += dx
        y = cy - EH + 2 * EH * drop
        t = tilt if i == 0 else -tilt
        y0, y1 = y + t, y - t
        d.polygon([P(cx - EW - 4, y0), P(cx + EW + 4, y1), P(cx + EW + 4, 0), P(cx - EW - 4, 0)], fill=(0, 0, 0, 0))
        stroke(d, [(cx - EW - 6, y0), (cx + EW + 6, y1)], w)


def shut(d, which=(0, 1), curve=6):
    """Eyes closed on purpose (script: 'I closed my eyes'): a soft downward line where the oval was."""
    for i in which:
        cx, cy = EYES[i]
        stroke(d, bez((cx - 38, cy + 4), (cx, cy + 4 + curve * 1.6), (cx + 38, cy + 4)), 13)


def squeeze(d):
    """Eyes squeezed tight (strain, bracing, 'shut my eyes as tight as they would go'): > <"""
    (lx, ly), (rx, ry) = EYES
    stroke(d, [(lx - 24, ly - 22), (lx + 20, ly + 2), (lx - 24, ly + 26)], 12)
    stroke(d, [(rx + 24, ry - 22), (rx - 20, ry + 2), (rx + 24, ry + 26)], 12)


def sweat(d, x=372, y=104):
    tear(d, x, y, 50)


def talk_mouth(d, w=34, h=30, cy=346):
    """Open talking mouth (on-camera speech: swap with 'happy' on every other word for lip flap)."""
    filled(d, bez((256 - w, cy - h * 0.3), (256, cy - h * 0.55), (256 + w, cy - h * 0.3)) + bez((256 + w, cy - h * 0.3), (256, cy + h * 1.25), (256 - w, cy - h * 0.3)))


def teeth(d, w=58, h=34, cy=350, smile=0.0):
    """Gritted teeth: white box, black outline, one middle line + tooth gaps."""
    top = bez((256 - w, cy - h / 2), (256, cy - h / 2 - smile * 0.4), (256 + w, cy - h / 2))
    bot = bez((256 + w, cy + h / 2 - smile), (256, cy + h / 2 + smile), (256 - w, cy + h / 2 - smile))
    filled(d, top + bot, WHITE); stroke(d, top + bot + [top[0]], 10)
    stroke(d, [(256 - w + 6, cy), (256 + w - 6, cy)], 7)
    for k in (-2, -1, 0, 1, 2):
        x = 256 + k * w * 0.38
        stroke(d, [(x, cy - h / 2 + 4), (x, cy + h / 2 - 4)], 6)


def special(key):
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if key == "talking":                                   # telling the story on camera
        eyes(d); talk_mouth(d, 46, 46, 340)
    elif key == "proud_grin":                              # pleased with his own trick ('so I turned on the shower')
        happy_eyes(d); brows(d, ((190, 96), (230, 90)), ((282, 90), (322, 96)), 10)
        top = [(166, 312), (346, 312)]; filled(d, top + bez((346, 312), (256, 430), (166, 312)), WHITE)
        stroke(d, top + bez((346, 312), (256, 430), (166, 312))[1:] + [top[0]], 12)
    elif key == "scheming":                                # half-lid sly smirk ('I went to search the bathroom')
        eyes(d); lids(d, 0.45, 4); stroke(d, bez((206, 350), (290, 378), (334, 322)))
    elif key == "innocent":                                # acting innocent ('just laundry, I said out loud')
        eyes_at(d, dx=12, dy=-6); stroke(d, [(232, 352), (280, 352)], 12)
    elif key == "fake_thinking":                           # pretending to think ('maybe she's on the garage roof')
        eyes_at(d, dx=14, dy=-14); brows(d, ((192, 102), (232, 100)), ((282, 80), (322, 88)), 10)
        stroke(d, bez((226, 356), (262, 346), (300, 360)))
    elif key == "bored":                                   # dull, unimpressed, slow search
        eyes(d); lids(d, 0.55); stroke(d, [(222, 352), (292, 352)], 12)
    elif key == "startled":                                # sudden voice / noise ('her voice came up through the floor')
        eyes_at(d, scale=1.18); brows(d, ((188, 84), (230, 76)), ((282, 76), (324, 84)), 10)
        d.ellipse((*P(236, 334), *P(276, 382)), fill=BLACK)
    elif key == "nervous_grin":                            # caught, trying to smile it off ('so could anybody on my back')
        eyes_at(d, scale=1.12); teeth(d, 62, 34, 352, smile=10); sweat(d)
    elif key == "panic_yell":                              # 'Don't say it!'
        eyes_at(d, scale=1.2); brows(d, ((186, 84), (230, 72)), ((282, 72), (326, 84)), 11)
        filled(d, bez((196, 326), (256, 312), (316, 326)) + bez((316, 326), (256, 450), (196, 326)))
    elif key == "straining":                               # lifting something heavy ('it weighed about 40 pounds')
        squeeze(d); teeth(d, 60, 30, 356); sweat(d, 376, 100)
    elif key == "annoyed":                                 # arms-crossed, unimpressed (the other character's reaction)
        eyes(d); lids(d, 0.46, -6, 12)
        stroke(d, bez((214, 364), (256, 350), (298, 364)))
    elif key == "furious":                                 # 'you're the worst seeker in the world!'
        eyes(d); brows(d, ((182, 82), (234, 112)), ((278, 112), (330, 82)), 14)
        teeth(d, 66, 44, 356)
    elif key == "speechless":                              # stunned silent ('nothing came out of her mouth')
        eyes_at(d, scale=1.25); brows(d, ((188, 80), (230, 72)), ((282, 72), (324, 80)), 10)
        d.ellipse((*P(238, 340), *P(274, 386)), outline=BLACK, width=11 * K)
    elif key == "eyes_shut":                               # 'I covered / closed my eyes'
        shut(d); stroke(d, bez((222, 344), (256, 364), (290, 344)))
    elif key == "eyes_shut_tight":                         # 'I shut my eyes as tight as they would go'
        squeeze(d); stroke(d, [(226, 352), (286, 352)], 12)
    elif key == "eyes_shut_smile":                         # eyes closed but cheeky ('must be the wind')
        happy_eyes(d); stroke(d, bez((206, 340), (276, 384), (330, 326)))
    elif key == "one_eye_open":                            # 'I opened one eye'
        shut(d, which=(0,)); eyes_at(d, which=(1,)); stroke(d, bez((226, 352), (262, 344), (296, 356)))
    elif key == "looking_up":                              # 'I kept my eyes on the ceiling' / 'looked up'
        eyes_at(d, dy=-18); brows(d, ((190, 82), (230, 76)), ((282, 76), (322, 82)), 10)
        d.ellipse((*P(238, 338), *P(274, 378)), fill=BLACK)
    elif key == "side_eye":                                # suspicious glance sideways
        eyes_at(d, dx=-16); lids(d, 0.40); stroke(d, bez((220, 356), (256, 348), (292, 352)))
    elif key == "dizzy":                                   # hit the gate with his face
        shut(d, curve=-4); stroke(d, bez((216, 352), (236, 336), (256, 352)) + bez((256, 352), (276, 368), (296, 352))[1:], 12)
        tear(d, 372, 104, 40)
    else:
        return face(key)
    return im.resize((512, 512), Image.LANCZOS)


# (key, label, script cue) - grouped the way the reference uses them
SPECIAL = [
    ("happy", "Happy", "default, calm narration"), ("talking", "Talking", "he says a line on camera"),
    ("big_smile", "Big Smile", "good news, excited"), ("proud_grin", "Proud Grin", "his plan works"),
    ("scheming", "Scheming", "he has a secret plan"), ("innocent", "Acting Innocent", "pretending nothing's wrong"),
    ("fake_thinking", "Fake Thinking", "says a fake idea out loud"), ("bored", "Bored", "slow, pointless task"),
    ("startled", "Startled", "a sudden voice or noise"), ("nervous_grin", "Nervous Grin", "almost caught"),
    ("worried", "Worried", "something could go wrong"), ("scared", "Scared", "danger is close"),
    ("surprised", "Surprised", "an unexpected reveal"), ("panic_yell", "Panic Yell", "'Don't say it!'"),
    ("straining", "Straining", "lifting / pushing hard"), ("speechless", "Speechless", "stunned, no words"),
    ("sad", "Sad", "loss, bad news"), ("crying", "Crying", "deep sadness"),
    ("annoyed", "Annoyed", "unimpressed reaction"), ("angry", "Angry", "someone wrongs him"),
    ("furious", "Furious", "shouting in anger"), ("embarrassed", "Embarrassed", "caught being silly"),
    ("eyes_shut", "Eyes Shut", "'I closed my eyes'"), ("eyes_shut_tight", "Eyes Shut Tight", "'as tight as they'd go'"),
    ("eyes_shut_smile", "Eyes Shut, Cheeky", "eyes closed, teasing"), ("one_eye_open", "One Eye Open", "'I opened one eye'"),
    ("looking_up", "Looking Up", "'I looked up'"), ("side_eye", "Side-Eye", "suspicious glance"),
    ("dizzy", "Dizzy / Ouch", "bumps into something"), ("laughing", "Laughing", "something funny"),
]


EMOTIONS_ROUND = [("happy", "Happy"), ("big_smile", "Big Smile"), ("laughing", "Laughing"), ("grin", "Grin"), ("smirk", "Smirk"),
                  ("confident", "Confident"), ("determined", "Determined"), ("calm", "Calm"), ("thinking", "Thinking"),
                  ("unsure", "Unsure"), ("worried", "Worried"), ("scared", "Scared"), ("surprised", "Surprised"), ("sad", "Sad"),
                  ("crying", "Crying"), ("angry", "Angry"), ("yelling", "Yelling"), ("embarrassed", "Embarrassed")]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, _ in EMOTIONS_ROUND:
        face(k).save(os.path.join(OUT, f"{k}.png"))
    for k, _, _ in SPECIAL:
        special(k).save(os.path.join(OUT, f"{k}.png"))
    print(os.path.abspath(OUT))
