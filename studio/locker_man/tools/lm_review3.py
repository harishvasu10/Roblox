"""python lm_review3.py <framesdir> [test i,i]: review video of version 3 (numbers, captions, v3 sound), phone copy in parts, sheet. Same as lm_review.py with quicker settings."""
import sys
SRC = open("lm_review.py", encoding="utf-8").read()
def r(a, b, n=1):
    global SRC; assert SRC.count(a) == n, (a, SRC.count(a)); SRC = SRC.replace(a, b)
r("lm_voice_sfx.wav", "v3_voice_sfx.wav"); r('"-preset", "medium", "-crf", "17", "-threads", "4"', '"-preset", "veryfast", "-crf", "16", "-threads", "8"'); r("ThreadPoolExecutor(3)", "ThreadPoolExecutor(6)")
r('"-preset", "medium", "-b:v", "1090k"', '"-preset", "fast", "-b:v", "1090k"'); r('"p2", "-threads", "4"', '"p2", "-threads", "8"')
sys.argv = [sys.argv[0], sys.argv[1], "v3"] + sys.argv[2:]; exec(SRC)
