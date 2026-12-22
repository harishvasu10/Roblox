# blender -b --factory-startup --python-exit-code 1 -P audio_track.py     -> source/audio_track.mp4: tiny black picture + the music mix as AAC 320, same length as the film
import bpy
R = r"C:\Users\Admin\Downloads\roblox_studio_sample\source" + "\\"; s = bpy.context.scene; r = s.render; r.fps = 30; r.resolution_x = r.resolution_y = 64; r.resolution_percentage = 100; s.frame_start, s.frame_end = 1, 4073
st = s.sequence_editor_create().strips; c = st.new_effect("c", "COLOR", 1, 1, length=4073); a = st.new_sound("a", R + "voice_sfx_music.wav", 2, 1); im = r.image_settings
if hasattr(im, "media_type"): im.media_type = "VIDEO"
im.file_format = "FFMPEG"; f = r.ffmpeg; f.format, f.codec, f.ffmpeg_preset, f.audio_codec, f.audio_bitrate, f.audio_channels = "MPEG4", "H264", "REALTIME", "AAC", 320, "STEREO"
r.filepath = R + "audio_track.mp4"; r.use_file_extension = False; bpy.ops.render.render(animation=True); print("DONE track")
