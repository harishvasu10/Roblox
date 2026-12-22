import bpy, os, json
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; F = R + "bubble_boy_full_captions.mp4"; S = json.load(open(R + "source/starts.json")); s = bpy.context.scene; r = s.render; r.fps = 30; r.resolution_percentage = 100; s.view_settings.view_transform = "Standard"; st = s.sequence_editor_create().strips
m = st.new_movie("m", F, 1, 1); st.new_sound("a", F, 2, 1); r.resolution_x, r.resolution_y = 720, 1280; m.transform.scale_x = m.transform.scale_y = 2 / 3
for i in range(122): L = st.new_image(f"L{i}", R + f"labels\\{i+1:03d}.png", 3, S[i] + 1); L.frame_final_duration = S[i + 1] - S[i]; L.blend_type = "ALPHA_OVER"
im = r.image_settings; r.use_file_extension = False; im.file_format = "JPEG"; os.makedirs(R + "review_look", exist_ok=True)
for k in (0, 1, 40, 60, 100, 121):
    for n in (S[k], S[k + 1] - 1): s.frame_set(n + 1); r.filepath = R + f"review_look\\{k+1:03d}_{n:04d}.jpg"; bpy.ops.render.render(write_still=True)
s.frame_start, s.frame_end = 1, 4073
if hasattr(im, "media_type"): im.media_type = "VIDEO"
im.file_format = "FFMPEG"; f = r.ffmpeg; f.format, f.codec, f.ffmpeg_preset, f.constant_rate_factor = "MPEG4", "H264", "GOOD", "NONE"; f.audio_codec, f.audio_bitrate = "AAC", 96; f.gopsize = 60; f.video_bitrate, f.maxrate, f.minrate, f.buffersize = 970, 2600, 0, 5000
r.filepath = R + "bubble_boy_review_reel.mp4"; bpy.ops.render.render(animation=True); print("CHK MB", os.path.getsize(r.filepath) / 1e6)
