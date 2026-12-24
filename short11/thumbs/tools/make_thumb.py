"""Add the channel's thumbnail title to a 9:16 picture and save it at 2160x3840.

Usage: make_thumb.py IN OUT ANTON_TTF "WHITE LINE" "YELLOW LINE" [top] [size]
  top  = y of the first line as a fraction of the height (default 0.07)
  size = max height of the yellow line as a fraction of the height (default 0.125)
Pass "" as the white line for a single yellow line.
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

W, H = 2160, 3840


def fit(font_path, text, max_w, max_h):
    size = 100
    box = ImageFont.truetype(font_path, size).getbbox(text)
    size = int(size * min(max_w / (box[2] - box[0]), max_h / (box[3] - box[1])))
    return ImageFont.truetype(font_path, size)


def main():
    src, out, font_path, white, yellow = sys.argv[1:6]
    top = float(sys.argv[6]) if len(sys.argv) > 6 else 0.07
    big = float(sys.argv[7]) if len(sys.argv) > 7 else 0.125

    im = Image.open(src).convert("RGB")
    scale = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H))
    im = ImageEnhance.Color(im).enhance(1.12)
    im = im.filter(ImageFilter.UnsharpMask(4, 45, 2))

    lines = []
    cursor = int(top * H)
    for text, colour, height in ((white, "#FFFFFF", big * 0.62), (yellow, "#FFD91A", big)):
        if not text:
            continue
        font = fit(font_path, text, W * 0.84, H * height)
        box = font.getbbox(text)
        lines.append((text, colour, font, ((W - box[2] - box[0]) // 2, cursor - box[1])))
        cursor += box[3] - box[1] + int(0.018 * H)

    # Soft dark shadow only behind the letters, made at quarter size.
    shadow = Image.new("L", (W, H), 0)
    draw = ImageDraw.Draw(shadow)
    for text, _, font, (tx, ty) in lines:
        draw.text((tx, ty + 18), text, 230, font, stroke_width=int(font.size * 0.05), stroke_fill=230)
    small = shadow.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(6))
    im.paste((0, 0, 0), mask=small.resize((W, H)))

    draw = ImageDraw.Draw(im)
    for text, colour, font, pos in lines:
        draw.text(pos, text, colour, font, stroke_width=int(font.size * 0.045), stroke_fill="black")
    im.save(out, quality=93, subsampling=0)


if __name__ == "__main__":
    main()
