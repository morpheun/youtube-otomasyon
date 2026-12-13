import sys
sys.argv = [sys.argv[0], '/dev/null']
import ep8
B = ep8.B
from PIL import Image, ImageDraw, ImageFont
import numpy as np
SW, SH = B.SW, B.SH
im = Image.new('RGBA', (SW, SH), (14, 16, 22, 255))
FW = SW - 80
fr = ep8.cctv_frame(FW, int(FW * 0.75), 0.1)
im.alpha_composite(fr, (40, 820))
d = ImageDraw.Draw(im)
d.rectangle((34, 814, SW - 34, 826 + fr.height), outline=(230, 40, 40), width=12)
g = np.zeros((SH, SW), np.uint8); g[:1000] = np.linspace(240, 0, 1000)[:, None].astype(np.uint8)
im.alpha_composite(Image.merge('RGBA', [Image.new('L', (SW, SH), 0)] * 3 + [Image.fromarray(g)]))
B.person(im, SW // 2, 2110, 165, kit='keeper', gloves=False, expr='worried', legs=False, look=-0.6)
def big(txt, y, size, fill):
    f = ImageFont.truetype(B.FONT_BLACK, size); l, t, r, b = f.getbbox(txt, stroke_width=16)
    w, h = r - l + 40, b - t + 40
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.text((28 - l, 32 - t), txt, font=f, fill=(0, 0, 0, 170), stroke_width=16, stroke_fill=(0, 0, 0, 170))
    ld.text((20 - l, 20 - t), txt, font=f, fill=fill, stroke_width=16, stroke_fill=(12, 12, 14))
    lay = lay.resize((int(w * 0.86), h), Image.LANCZOS)
    if lay.width > SW - 80: lay = lay.resize((SW - 80, int(h * (SW - 80) / lay.width)), Image.LANCZOS)
    im.alpha_composite(lay, ((SW - lay.width) // 2, y))
big('ÖMÜR BOYU', 300, 230, (255, 255, 255))
big('MEN?', 560, 280, B.LIME)
d = ImageDraw.Draw(im)
d.rounded_rectangle((60, 70, 420, 170), radius=24, fill=(230, 50, 50))
d.text((240, 120), 'BÖLÜM 8', font=ImageFont.truetype(B.FONT_BLACK, 64), fill=(255, 255, 255), anchor='mm')
d.text((SW - 70, 120), '19:42', font=ImageFont.truetype(B.FONT_BLACK, 110), fill=(255, 210, 60), anchor='rm', stroke_width=6, stroke_fill=(0, 0, 0))
out = im.convert('RGB').resize((1080, 1920), Image.LANCZOS)
out.save('../pub/kapak_bolum8_1080x1920.jpg', quality=95)
out.crop((0, 240, 1080, 1680)).resize((540, 720)).save('../pub/grid8.jpg', quality=90)
