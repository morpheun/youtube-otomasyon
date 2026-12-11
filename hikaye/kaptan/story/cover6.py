import sys
sys.argv = [sys.argv[0], '/dev/null']
import ep6
B = ep6.B
from PIL import Image, ImageDraw, ImageFont
import numpy as np
SW, SH = B.SW, B.SH
seg = next(s for s in B.TL if s['sc']['id'] == 'msg6')
m = ep6.msg6(60.0, seg['t1'] - seg['t0'] - 0.2, seg)
im = Image.new('RGBA', (SW, SH), (14, 16, 22, 255))
im.alpha_composite(m.resize((int(SW * 0.84), int(SH * 0.84)), Image.LANCZOS), (int(SW * 0.27), 650))
g = np.zeros((SH, SW), np.uint8); g[:1000] = np.linspace(240, 0, 1000)[:, None].astype(np.uint8)
im.alpha_composite(Image.merge('RGBA', [Image.new('L', (SW, SH), 0)] * 3 + [Image.fromarray(g)]))
B.person(im, 380, 1900, 360, kit='bjk', expr='shock', armband=True, legs=False, look=0.9)
def big(txt, y, size, fill):
    f = ImageFont.truetype(B.FONT_BLACK, size); l, t, r, b = f.getbbox(txt, stroke_width=16)
    w, h = r - l + 40, b - t + 40
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.text((28 - l, 32 - t), txt, font=f, fill=(0, 0, 0, 170), stroke_width=16, stroke_fill=(0, 0, 0, 170))
    ld.text((20 - l, 20 - t), txt, font=f, fill=fill, stroke_width=16, stroke_fill=(12, 12, 14))
    lay = lay.resize((int(w * 0.86), h), Image.LANCZOS)
    if lay.width > SW - 80: lay = lay.resize((SW - 80, int(h * (SW - 80) / lay.width)), Image.LANCZOS)
    im.alpha_composite(lay, ((SW - lay.width) // 2, y))
big('BİLİYOR', 320, 250, (255, 255, 255))
big('MUYDUN?', 590, 270, B.LIME)
d = ImageDraw.Draw(im)
d.rounded_rectangle((60, 70, 420, 170), radius=24, fill=(230, 50, 50))
d.text((240, 120), 'BÖLÜM 6', font=ImageFont.truetype(B.FONT_BLACK, 64), fill=(255, 255, 255), anchor='mm')
d.text((SW - 70, 120), 'YARIN MAÇ', font=ImageFont.truetype(B.FONT_BLACK, 110), fill=(255, 210, 60), anchor='rm', stroke_width=6, stroke_fill=(0, 0, 0))
out = im.convert('RGB').resize((1080, 1920), Image.LANCZOS)
out.save('../pub/kapak_bolum6_1080x1920.jpg', quality=95)
out.crop((0, 240, 1080, 1680)).resize((540, 720)).save('../pub/grid6.jpg', quality=90)
