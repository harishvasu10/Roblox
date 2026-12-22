# blender -b -P final_bl.py : checks bubble_boy_final_captions.mp4 and makes a small copy under 20 MB for the chat
import bpy, os, math, numpy as np, aud, sys
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; F = R + "bubble_boy_final_captions.mp4"; s = bpy.context.scene; r = s.render; r.fps = 30; r.resolution_percentage = 100; s.view_settings.view_transform = "Standard"; st = s.sequence_editor_create().strips
m = st.new_movie("m", F, 1, 1); a = st.new_sound("a", F, 2, 1); print("CHK size", m.elements[0].orig_width, m.elements[0].orig_height, "frames", m.frame_final_duration, "fps", m.fps, "MB", round(os.path.getsize(F) / 1e6, 1))
x = aud.Sound.file(F).rechannel(1).resample(8000, 1).data()[:, 0]; y = aud.Sound.file(R + r"source\voice_sfx.wav").rechannel(1).resample(8000, 1).data()[:, 0]; print("CHK audio s", len(x) / 8000, len(y) / 8000, "peak", x.max())
for t in (5, 60, 125): p, q = x[t * 8000:t * 8000 + 24000], y[t * 8000:t * 8000 + 24000]; c = np.fft.irfft(np.fft.rfft(p, 65536) * np.conj(np.fft.rfft(q, 65536))); k = int(c.argmax()); k = k - 65536 if k > 32768 else k; print("CHK offset at", t, "s:", round(k / 8, 1), "ms", "match", round(float(c.max() / np.sqrt((p ** 2).sum() * (q ** 2).sum())), 3))
os.makedirs(R + "final_look", exist_ok=True); im = r.image_settings; r.resolution_x, r.resolution_y = 270, 480; k = .25; m.transform.scale_x = m.transform.scale_y = k; im.file_format = "JPEG"; r.use_file_extension = False
for n in np.linspace(20, 4060, 40).astype(int): s.frame_set(int(n) + 1); r.filepath = R + f"final_look\\{n:04d}.jpg"; bpy.ops.render.render(write_still=True)
s.frame_start, s.frame_end = 1, 4073; r.resolution_x, r.resolution_y = 720, 1280; m.transform.scale_x = m.transform.scale_y = 2 / 3
if hasattr(im, "media_type"): im.media_type = "VIDEO"
im.file_format = "FFMPEG"; f = r.ffmpeg; f.format, f.codec, f.ffmpeg_preset, f.constant_rate_factor = "MPEG4", "H264", "GOOD", "NONE"; f.audio_codec, f.audio_bitrate = "AAC", 96; f.gopsize = 120; f.video_bitrate, f.maxrate, f.minrate, f.buffersize = 990, 2600, 0, 5000
r.filepath = R + "bubble_boy_final_phone.mp4"; bpy.ops.render.render(animation=True); print("CHK small MB", os.path.getsize(r.filepath) / 1e6)
