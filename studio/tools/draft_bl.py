import bpy, sys, os, json, math, shutil, numpy as np
A = sys.argv[sys.argv.index("--") + 1:]; R = r"C:\Users\Admin\Downloads\roblox_studio_sample"; O = R + r"\frames_draft"
s = bpy.context.scene; r = s.render; s.view_settings.view_transform = "Standard"; r.resolution_percentage = 100; im = r.image_settings; st = s.sequence_editor_create().strips
if A[0] == "pick":
    J = json.load(open(f"{R}\\fast_draft_{A[1]}.json", encoding="utf-8")); m = st.new_movie("m", J["artifacts"]["video"], 1, 1); W, H = m.elements[0].orig_width, m.elements[0].orig_height; N = m.frame_final_duration
    r.resolution_x, r.resolution_y = 1280, 2 * round(640 * H / W); m.transform.scale_x = m.transform.scale_y = 1280 / W; h = r.resolution_y
    tmp = os.path.join(os.environ["TEMP"], "bbdraft_" + A[1]); os.makedirs(tmp, exist_ok=True); [os.remove(os.path.join(tmp, f)) for f in os.listdir(tmp)]
    im.file_format = "JPEG"; im.quality = 92; s.frame_start, s.frame_end, s.frame_step = 1, N, 2; r.filepath = tmp + "\\c"; bpy.ops.render.render(animation=True); got = set()
    for f in sorted(os.listdir(tmp)):
        p = os.path.join(tmp, f); I = bpy.data.images.load(p); a = np.empty(1280 * h * 4, "f4"); I.pixels.foreach_get(a); bpy.data.images.remove(I); a = a.reshape(h, 1280, 4)[2:7, :, 0].mean(0)
        c = [a[int(1280 * (.2 + j * .03 + .008)):int(1280 * (.2 + j * .03 + .022))].mean() for j in range(15)]
        n = sum(1 << (j - 1) for j in range(1, 13) if c[j] > .5)
        if c[0] > .6 and c[14] < .4 and (bin(n).count("1") % 2 == 1) == (c[13] > .5) and n < 4073: shutil.copy(p, f"{O}\\{n:04d}.jpg"); got.add(n)
        os.remove(p)
    print("OK part", A[1], "video frames", N, "pictures", len(got), min(got), max(got))
else:
    F = {int(f[:4]): f for f in os.listdir(O)}; N = 4073; CUT = json.load(open(R + r"\source\cuts.json")); K = sorted(F)
    def clip(n): return max(k for k in range(122) if n / 30 >= CUT[k] - 1e-4)
    C = {n: clip(n) for n in range(N)}; L = [F[min(K, key=lambda k: (C[k] != C[n], abs(k - n)))] for n in range(N)]
    w, h = bpy.data.images.load(O + "\\" + L[0]).size; r.resolution_x, r.resolution_y, r.fps = 540, 960, 30; s.frame_start, s.frame_end = 1, N
    i = st.new_image("v", O + "\\" + L[0], 1, 1); [i.elements.append(f) for f in L[1:]]; i.frame_final_duration = N; i.transform.scale_x = i.transform.scale_y = 960 / (w * .97); i.transform.rotation = math.radians(90)
    a = st.new_sound("a", R + r"\source\voice_sfx.wav", 2, 1); a.frame_final_end = N + 1
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"; f = r.ffmpeg; f.format, f.codec, f.constant_rate_factor, f.ffmpeg_preset = "MPEG4", "H264", "NONE", "GOOD"; f.video_bitrate, f.maxrate, f.minrate, f.buffersize = 950, 2500, 0, 5000; f.gopsize = 90; f.audio_codec, f.audio_bitrate = "AAC", 96
    r.filepath = R + r"\bubble_boy_draft.mp4"; r.use_file_extension = False; bpy.ops.render.render(animation=True); print("OK draft", len(F), "own pictures of", N, "| clips without any", sorted(set(C.values()) - {C[k] for k in K}), os.path.getsize(r.filepath))
