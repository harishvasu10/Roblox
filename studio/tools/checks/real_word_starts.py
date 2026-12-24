"""Find words whose planned start is later than the sound really starts.
Word timing tools are often 0.2 to 0.6 s late after a pause, worst on shouted words (Slam!, Boo!, AAAH!).
Usage: python real_word_starts.py VOICE.wav WORDS.json [CLIPS.json]
  WORDS.json = [[start, end, "word"], ...] in seconds
  CLIPS.json = list (or {"clips": list}) of {"n", "startFrame", "endFrame"} at 30 fps, optional
A line may be only a breath: listen or look at the sound wave before moving a clip."""
import json
import subprocess
import sys

import numpy as np

RATE, STEP, QUIET_DB, LATE = 16000, 160, -34, 0.12


def quiet_parts(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(RATE), "-ac", "1", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, "f4")
    a = a[:len(a) // STEP * STEP].reshape(-1, STEP)
    loud = 20 * np.log10(np.sqrt((a ** 2).mean(1)) + 1e-6) > QUIET_DB
    parts, i = [], 0
    while i < len(loud):
        j = i
        while j < len(loud) and not loud[j]:
            j += 1
        if j - i >= 4:
            parts.append((i / 100, j / 100))
        i = max(j, i + 1)
    return parts


def main():
    quiet = quiet_parts(sys.argv[1])
    words = json.load(open(sys.argv[2], encoding="utf-8"))
    clips = json.load(open(sys.argv[3], encoding="utf-8")) if len(sys.argv) > 3 else []
    clips = clips["clips"] if isinstance(clips, dict) else clips
    for k, (start, _, word) in enumerate(words):
        before = words[k - 1][1] if k else 0
        if start - before < LATE:
            continue
        near = [q for q in quiet if before - .15 <= q[1] <= start + .1]
        if not near:
            continue
        real = next((q[1] for q in near if q[1] - q[0] >= .08), near[0][1])
        if start - real > LATE:
            frame = start * 30 + 1
            n = next((c["n"] for c in clips if c["startFrame"] <= frame < c["endFrame"]), "-")
            print(f"clip {n}: '{word}' planned {start:.2f} s, sound starts {real:.2f} s, {start - real:.2f} s late")


if __name__ == "__main__":
    main()
