#!/usr/bin/env python3
"""Measure a voice script against 83 Roblox story Shorts above 10M views.
Usage: python3 check_story.py voice.txt [--type warm|scary] [--wpm 231]
It only counts things. The story itself is scored by the story-scorer agent.
"""
import argparse, re, sys

# 10% / middle / 90% of the hits, measured 2026-12-30 from YouTube captions
RANGES = {
    "warm":  {"words": (549, 613, 700), "words a sentence": (7.8, 9.1, 10.0), "% long sentences (12+)": (21, 31, 35),
              "% tiny sentences (1-3)": (10, 18, 26), "words in sentence 1": (11, 17, 21)},      # Blocko, 14
    "scary": {"words": (687, 719, 748), "words a sentence": (7.1, 8.6, 10.2), "% long sentences (12+)": (17, 24, 34),
              "% tiny sentences (1-3)": (8, 16, 23), "words in sentence 1": (8, 12, 20)},        # Baseplate, 35
    "all":   {"words": (438, 675, 736), "words a sentence": (6.6, 8.5, 10.0), "% long sentences (12+)": (11, 23, 35),
              "% tiny sentences (1-3)": (9, 17, 25), "words in sentence 1": (8, 14, 21)},        # all 83
}
CLICK = re.compile(r"that's when i|i remembered|i realized|i understood|and i knew|that's when it hit me|then i thought about", re.I)
STOP = set("the a an and or but so to of in on at it is was i my me he she they we you his her their our that this with for up as be had have not no".split())

def measure(text):
    text = re.sub(r"\s+", " ", text.replace("’", "'").replace("“", '"').replace("”", '"')).strip()
    sents = [s for s in re.split(r'(?<=[.!?])"?\s+', text) if re.search(r"\w", s)]
    n = [len(s.split()) for s in sents]
    words = sum(n)
    m = CLICK.search(text)
    toks = lambda s: [w for w in re.findall(r"[a-z']+", s.lower()) if w not in STOP]
    early = set(toks(text[: len(text) // 3]))
    return {
        "words": words,
        "words a sentence": round(words / len(sents), 1),
        "% long sentences (12+)": round(100 * sum(x >= 12 for x in n) / len(n)),
        "% tiny sentences (1-3)": round(100 * sum(x <= 3 for x in n) / len(n)),
        "words in sentence 1": n[0],
        "click": round(100 * m.start() / len(text)) if m else None,
        "last": sents[-1].strip('" '),
        "echo": sorted(set(toks(sents[-1])) & early),
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file"); ap.add_argument("--type", choices=RANGES, default="all"); ap.add_argument("--wpm", type=float, default=231)
    a = ap.parse_args()
    text = open(a.file, encoding="utf-8").read()
    if not text.strip():
        sys.exit("The file is empty.")
    r = measure(text)
    print(f"Compared with the {a.type} hits (10% / middle / 90%)")
    for k, (lo, mid, hi) in RANGES[a.type].items():
        v = r[k]
        print(f"  {k:26}{v:>7}   {lo} / {mid} / {hi}   {'ok' if lo <= v <= hi else 'LOWER than the hits' if v < lo else 'HIGHER than the hits'}")
    s = r["words"] / a.wpm * 60
    print(f"  length at {a.wpm:.0f} words a minute: {int(s // 60)}:{int(s % 60):02d}   {'ok' if 150 <= s < 180 else 'OUTSIDE our 2:30 to 3:00'}")
    print(f"  spoken click ('That's when I remembered...'): {'at %d%%' % r['click'] if r['click'] is not None else 'NOT FOUND (check by reading)'}   hits: mostly 60-80%")
    print(f"  last line: {r['last']!r}; words already heard in the first third: {', '.join(r['echo']) or 'NONE'}")

if __name__ == "__main__":
    main()
