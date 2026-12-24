"""python song_join.py <folder with song_part_N.bin>: joins the song, checks sha256, -> ../source/locker_man_song.flac"""
import sys, hashlib
b = b"".join(open(f"{sys.argv[1]}/song_part_{i}.bin", "rb").read() for i in range(3)); h = hashlib.sha256(b).hexdigest(); print(len(b), h)
assert h == "3ed1bf0320e49bee0994127c9aaaa040c4cda1251e31a6870d8e3361d65cd6bb"; assert b[:4] == b"fLaC"; open("../source/locker_man_song.flac", "wb").write(b); print("song OK")
