"""Turn word timings ([start, end, word] JSON from faster-whisper) into a popCaptions WORDS file.

Usage: python tools/make_words.py web/short02_words_raw.json web/short02_words.js [colors.json]
colors.json (optional, per Short): {"yellow": [...], "red": [...]} replaces the default word sets.
Yellow = story keywords, red = scary words. A word holds on screen until the next word, or
0.35 s after it ends when the next word is more than 0.45 s away.
"""
import json, re, sys

YELLOW = set("ICE CREAM TRUCK MIDNIGHT SONG BUY COIN COINS FREE SAMPLE FREEZER MIA LEO LEO'S GUM 11:59 11:58 MUSIC BOX TOBY "
             "TUBS NAME LID MENU LIME TRUCK'S DRIVER SAM HAT YES THREE TWO RULES PRANK COSTUME 10 12 40 HOME MONEY".split())
RED = set("FLAVORS FLAVOR DISAPPEARED MOVING ARM PULLED SLAMMED GONE NOBODY HUNGRY STOP GRAY GREY DARK "
          "SLOW WIDE NEVER BAREFOOT".split())

def main(src, dst, colors=None):
    global YELLOW, RED
    if colors:
        c = json.load(open(colors)); YELLOW, RED = set(c["yellow"]), set(c["red"])
    w = json.load(open(src))
    merged = []
    for a, b, s in w:                      # "11" + ".59," -> "11:59"
        if merged and re.fullmatch(r"\.\d\d[.,]?", s):
            merged[-1] = [merged[-1][0], b, merged[-1][2] + ":" + s[1:3]]
        else:
            merged.append([a, b, s])
    out = []
    for i, (a, b, s) in enumerate(merged):
        word = re.sub(r"[^\w':?!]", "", s).upper()
        nxt = merged[i + 1][0] if i + 1 < len(merged) else None
        hold = round(b + 0.35, 3) if nxt is None or nxt - b > 0.45 else None
        key = word.rstrip("?!")
        col = "#ff3b30" if key in RED else "#ffe600" if key in YELLOW else None
        out.append([a, word, hold, col])
    with open(dst, "w") as f:
        f.write("export const WORDS = " + json.dumps(out) + ";\n")
    print(len(out), "words ->", dst)

if __name__ == "__main__":
    main(*sys.argv[1:4])
