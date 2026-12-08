import sys
sys.argv = [sys.argv[0], '/dev/null']
import story as st
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
SW, SH = st.SW, st.SH
door = st.bg_door(2.0)
im = Image.new('RGBA', (SW, SH), (60, 45, 35, 255))
im.alpha_composite(door, (60, 420))
# brighter phone glow in the silhouette's hand
gl = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((920, 1280, 1060, 1420), fill=(120, 200, 255, 220))
im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(25)))
# dark gradient behind the title
g = np.zeros((SH, SW), np.uint8); g[:1000] = (np.linspace(235, 0, 1000)[:, None]).astype(np.uint8)
im.alpha_composite(Image.merge('RGBA', [Image.new('L', (SW, SH), 0)] * 3 + [Image.fromarray(g)]))
st.person(im, 400, 1950, 340, kit='bjk', expr='shock', armband=True, legs=False, look=0.9)
d = ImageDraw.Draw(im)
def big(txt, y, size, fill, squash=0.86):
    f = ImageFont.truetype(st.FONT_BLACK, size)
    l, t, r, b = f.getbbox(txt, stroke_width=16)
    w, h = r - l + 40, b - t + 40
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.text((20 - l + 8, 20 - t + 12), txt, font=f, fill=(0, 0, 0, 170), stroke_width=16, stroke_fill=(0, 0, 0, 170))
    ld.text((20 - l, 20 - t), txt, font=f, fill=fill, stroke_width=16, stroke_fill=(12, 12, 14))
    lay = lay.resize((int(w * squash), h), Image.LANCZOS)
    if lay.width > SW - 80: lay = lay.resize((SW - 80, int(h * (SW - 80) / lay.width)), Image.LANCZOS)
    im.alpha_composite(lay, ((SW - lay.width) // 2, y))
big('MAÇ', 330, 290, (255, 255, 255))
big('SATILIYOR', 620, 240, st.LIME)
# clock badge
f = ImageFont.truetype(st.FONT_BLACK, 110)
d.ellipse((60, 92, 92, 124), fill=(235, 50, 50))
d.text((110, 60), '20:50', font=f, fill=(255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0))
d.text((116, 200), 'DERBİYE 10 DK', font=ImageFont.truetype(st.FONT_BOLD, 40), fill=(230, 230, 230), stroke_width=3, stroke_fill=(0, 0, 0))
out = im.convert('RGB').resize((1080, 1920), Image.LANCZOS)
out.save('../pub/kapak_bolum1_1080x1920.jpg', quality=95)
# 4:5 grid preview (what the Instagram profile grid shows)
out.crop((0, 240, 1080, 1680)).resize((540, 720)).save('../pub/grid_onizleme.jpg', quality=90)
print('ok')
