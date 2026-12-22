import bpy
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; s = bpy.context.scene; r = s.render; r.resolution_x, r.resolution_y = 1080, 1920; r.resolution_percentage = 100; s.view_settings.view_transform = "Standard"
m = s.sequence_editor_create().strips.new_movie("m", R + "bubble_boy_final_4k_music.mp4", 1, 1); m.transform.scale_x = m.transform.scale_y = .5; s.frame_end = 4073; r.image_settings.file_format = "JPEG"
for f in (10, 1990, 2200, 2340, 3300, 4070): s.frame_set(f); r.filepath = R + f"final_look/k_{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
