"""python lm_mux4k.py: ../t_4k.mp4 (whole film, picture only) -> ../locker_man_final_4k_nomusic.mp4 and ../locker_man_final_4k_music.mp4 (picture stream copied unchanged), and the separate voice and effects files."""
import subprocess, os, shutil, wave, re
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; F = R + "captions_kit/node_modules/@remotion/compositor-win32-x64-msvc/"
def probe(p, *a): return subprocess.run([F + "ffprobe.exe", "-v", "error", *a, p], capture_output=True, text=True, cwd=F).stdout
def sizes(p): return re.findall(r"\d+", probe(p, "-select_streams", "v", "-show_entries", "packet=size", "-of", "csv=p=0"))
S = sizes(R + "t_4k.mp4"); print("pictures", len(S)); assert len(S) == 5032
for out, wav in (("locker_man_final_4k_music.mp4", "v3_voice_sfx_song.wav"), ("locker_man_final_4k_nomusic.mp4", "v3_voice_sfx.wav")):
    subprocess.run([F + "ffmpeg.exe", "-y", "-v", "error", "-i", R + "t_4k.mp4", "-i", R + "source/" + wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", R + out], check=True, cwd=F)
    print(out, round(os.path.getsize(R + out) / 1e6, 1), "MB, every picture the same as in the master:", sizes(R + out) == S); print(probe(R + out, "-show_entries", "stream=codec_name,width,height,nb_frames,r_frame_rate,bit_rate,color_space,duration,channels", "-of", "compact"))
shutil.copy(R + "source/v3_voice_only.wav", R + "locker_man_voice_only.wav"); shutil.copy(R + "source/v3_sfx_mix.wav", R + "locker_man_effects_only.wav")
for n in ("locker_man_voice_only.wav", "locker_man_effects_only.wav", "locker_man_music_only.wav"): w = wave.open(R + n); print(n, round(w.getnframes() / w.getframerate(), 3), "s")
