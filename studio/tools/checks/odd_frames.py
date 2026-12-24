"""Find single pictures that do not fit between their neighbours (a character that flickers or jumps back).
Usage: python odd_frames.py VIDEO.mp4
A planned light flicker or blackout is listed too, so look at every hit. A steady jump (the pose stays
changed) is NOT found by this: compare the first and last pictures of neighbouring takes by eye."""
import subprocess
import sys

import numpy as np

W, H, FPS = 180, 320, 30


def main():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", f"scale={W}:{H}", "-pix_fmt", "gray",
                          "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(raw, "u1").reshape(-1, H, W)
    v = np.concatenate([v[:, 20:205], v[:, 235:]], 1).astype("i2")      # leave out clip numbers and captions
    d1 = [np.abs(v[i + 1] - v[i]).mean() for i in range(len(v) - 1)]
    d2 = [np.abs(v[i + 2] - v[i]).mean() for i in range(len(v) - 2)]
    hits = 0
    for i in range(1, len(v) - 1):
        jump = min(d1[i - 1], d1[i])
        if jump > 1 and d2[i - 1] < .6 * jump:
            hits += 1
            print(f"picture {i} ({i / FPS:.2f} s) does not fit: {d1[i - 1]:.1f} and {d1[i]:.1f}, neighbours differ {d2[i - 1]:.1f}")
    print(len(v), "pictures,", hits, "to look at")


if __name__ == "__main__":
    main()
