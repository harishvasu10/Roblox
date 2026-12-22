"""window views, painting and family photo out of stills/950.1 960.0 970.0 980.0"""
import os
from PIL import Image, ImageFilter, ImageEnhance
O = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy"); S = "C:/Users/Admin/Downloads/roblox_studio_sample/stills/"
def g(n, w, h, cy=.5): im = Image.open(S + n + ".jpg"); W, H = im.size; hh = int(W * h / w); y = int((H - hh) * cy); return im.crop((0, y, W, y + hh))
g("960.0", 8, 7).filter(ImageFilter.GaussianBlur(3)).resize((1024, 896)).save(O + "/view_day.png"); g("970.0", 8, 7.6).filter(ImageFilter.GaussianBlur(2.5)).resize((1024, 973)).save(O + "/view_night.png")
p = g("980.0", 5.4, 4.2).resize((512, 398)).filter(ImageFilter.ModeFilter(9)).filter(ImageFilter.ModeFilter(5)); p = ImageEnhance.Color(p).enhance(1.25).resize((1024, 796), Image.BICUBIC).filter(ImageFilter.SHARPEN)
n = Image.effect_noise(p.size, 40).filter(ImageFilter.GaussianBlur(1.5)); p = Image.blend(p, Image.merge("RGB", [n] * 3), .1); p.save(O + "/paint1.png"); g("950.1", 3.2, 2.6).resize((1024, 832)).save(O + "/photo.png")
o = Image.new("RGB", (2048, 1000)); [o.paste(Image.open(O + "/" + f).convert("RGB").resize((512, 440)), (i * 512, 0)) for i, f in enumerate(("view_day.png", "view_night.png", "paint1.png", "photo.png"))]; o.crop((0, 0, 2048, 440)).save(S + "views.jpg")
