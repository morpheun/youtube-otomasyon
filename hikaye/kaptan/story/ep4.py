"""Bölüm 4 - 'Primini Verdin'. Reuses story.py / ep2 / ep3 helpers.
usage: python3 ep4.py OUTDIR [--frames a b ...] [--timeline]"""
import sys, os, math, json, random
_argv = sys.argv[:]
sys.argv = [sys.argv[0], '/dev/null']
import story as B
import ep2 as E2
import ep3 as E3
sys.argv = _argv
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

SW, SH, INK, SKIN, LIME = B.SW, B.SH, B.INK, B.SKIN, B.LIME
ease, smooth, circ, capsule, person = B.ease, B.smooth, B.circ, B.capsule, B.person
pg, kw, font = E2.pg, E3.kw, E3.font

SCENES = [
    dict(id='give', hud=('23:40', 'MAÇ GECESİ'), label='BÖLÜM 4 • OTOPARK', cam=(1.18, 1.3, 0.5, 0.47),
         pages=['*PRİMİNİ* VERDİN', 'EMRE’NİN ELLERİ / *TİTRİYORDU*', '“ABİ... BUNU SANA / NASIL *ÖDEYECEĞİM?*”',
                '“SADECE BİR DAHA / *YAPMA*” DEDİN']),
    dict(id='car', hud=('00:15', 'ERTESİ GECE'), label=None, cam=(1.1, 1.2, 0.55, 0.45),
         pages=['ERTESİ GECE EMRE / PARAYI *TESLİM* ETTİ', 'SİYAH BİR ARABANIN / CAMI *İNDİ*',
                '“BORÇ *KAPANDI*” / DEDİ BİR SES', '“AMA ARTIK / *İKİ* OYUNCUMUZ VAR”']),
    dict(id='photo', hud=('3 GÜN', 'SONRA • ANTRENMAN'), label=None, cam=(1.08, 1.0, 0.5, 0.45),
         pages=['ÜÇ GÜN SONRA / TELEFONUN *TİTREDİ*', 'BİR *FOTOĞRAF*', 'ZARFI EMRE’YE / VERİRKEN *SEN*',
                'ALTINDA TEK / BİR *CÜMLE*', '“PAZAR GÜNÜ İKİNİZ DE / *KAYBEDECEKSİNİZ*”']),
    dict(id='coach4', hud=('3 GÜN', 'SONRA • ANTRENMAN'), label='ANTRENMAN SAHASI', cam=(1.0, 1.12, 0.5, 0.4),
         pages=['“PAZAR GÜNÜ / KAZANMAZSAK / *KÜME* DÜŞÜYORUZ!”', '“KAPTAN *SENSİN!*”']),
    dict(id='trap', hud=('3 GÜN', 'SONRA • ANTRENMAN'), label=None, cam=(1.0, 1.18, 0.5, 0.36),
         pages=['EMRE’Yİ *KURTARDIĞINI* / SANDIN', 'AMA O ZARF / İKİNİZİ DE *AĞA* DÜŞÜRDÜ']),
    dict(id='face4', hud=('PAZAR', 'KÜME MAÇI'), label=None, cam=(1.0, 1.25, 0.5, 0.36),
         pages=['OYUNA GELİRSEN / FOTOĞRAF *GİZLİ* KALIR', 'AMA TAKIMIN / *KÜME* DÜŞER',
                'İTİRAF EDERSEN / TAKIM *TEMİZ* KALIR', 'AMA SEN VE EMRE / FUTBOLU *BIRAKIRSINIZ*']),
    dict(id='end', hud=None, label=None, cam=(1.0, 1.0, 0.5, 0.5), pages=[], dur=6.5),
]
B.SCENES = SCENES
GAP_AFTER = {('give', 0): 0.4, ('give', 3): 0.6, ('car', 1): 0.4, ('car', 3): 0.8, ('photo', 2): 0.4,
             ('photo', 4): 0.9, ('coach4', 1): 0.6, ('trap', 1): 0.8, ('face4', 1): 0.4, ('face4', 3): 0.9}
E2.VO.clear(); E2.END_VO = None
E2.GAP_AFTER.clear(); E2.GAP_AFTER.update(GAP_AFTER)
E2.SCENES[:] = SCENES
if os.path.exists('vo4/cues.json'):
    raw = json.load(open('vo4/cues.json'))
    E2.VO.update({(k.split('|')[0], int(k.split('|')[1])): [tuple(s) for s in v] for k, v in raw['pages'].items()})
    E2.END_VO = [tuple(s) for s in raw['end']]
B.TL, B.TOTAL = E2.build()
B.NF = int(B.TOTAL * B.FPS)

# ------------------------------------------------------------------ helpers
def night(c0=(14, 18, 34), c1=(30, 32, 44)):
    im = B.vgrad((SW, SH), c0, c1).convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle((0, 1700, SW, SH), fill=(38, 40, 48))                       # asphalt
    for x in range(-100, SW, 300): d.polygon([(x, 1700), (x + 20, 1700), (x - 60, SH), (x - 80, SH)], fill=(200, 200, 190))
    return im

def lamp(im, x, y0=380):
    d = ImageDraw.Draw(im)
    d.rectangle((x - 14, y0, x + 14, 1720), fill=(50, 52, 60), outline=INK, width=6)
    d.line([(x, y0), (x + 140, y0 - 40)], fill=(50, 52, 60), width=22)
    cone = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
    ImageDraw.Draw(cone).polygon([(x + 140, y0 - 20), (x - 300, 1760), (x + 580, 1760)], fill=(255, 220, 140, 46))
    im.alpha_composite(cone.filter(ImageFilter.GaussianBlur(30)))
    circ(d, x + 150, y0 - 30, 34, (255, 236, 180), 6)

def envelope(d, x, y, s=1.0, rot=0):
    w, h = 150 * s, 96 * s
    d.rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill=(246, 240, 226), outline=INK, width=6)
    d.line([(x - w / 2, y - h / 2), (x, y + h * 0.05), (x + w / 2, y - h / 2)], fill=INK, width=6)

def car_body(im, x, y, w=1100, lit=True):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - w / 2, y - 120, x + w / 2, y + 230), radius=90, fill=(16, 16, 20), outline=(70, 72, 84), width=8)
    d.rounded_rectangle((x - w * 0.3, y - 330, x + w * 0.28, y - 90), radius=110, fill=(16, 16, 20), outline=(70, 72, 84), width=8)
    for cx in (x - w * 0.32, x + w * 0.32):
        circ(d, cx, y + 230, 105, (24, 24, 28), 10); circ(d, cx, y + 230, 46, (90, 92, 100), 6)
    if lit:
        g = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((x + w / 2 - 120, y - 40, x + w / 2 + 260, y + 120), fill=(255, 244, 200, 160))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(28)))

# ------------------------------------------------------------------ scenes
def give(t, local, seg):
    im = night(); lamp(im, 1180)
    d = ImageDraw.Draw(im)
    # parked car far left in the dark, someone inside
    car_body(im, 120, 1520, w=700, lit=False)
    xa, xb, y, R = 430, 1010, 960, 150
    reach = ease((local - 0.3) / 0.6)
    took = local > pg(seg, 1) - 0.3
    trem = 6 * math.sin(t * 40) if pg(seg, 1) <= local < pg(seg, 3) else 0
    person(im, xa, y, R, kit='bjk', expr='neutral' if local < pg(seg, 3) else 'worried',
           pose='point' if not took else 'down', armband=True, blink=B.is_blink(t, 1))
    hug = took and local < pg(seg, 2)
    person(im, xb + trem, y, R, kit='keeper', gloves=False, pose='hug' if not took else 'down',
           expr='sad' if local > pg(seg, 1) else 'worried', t=0, blink=B.is_blink(t, 2))
    d = ImageDraw.Draw(im)
    if not took:
        ex = xa + 2.3 * R - 30 + (xb - 1.75 * R - (xa + 2.3 * R) + 30) * reach * 0.0
        envelope(d, xa + 2.3 * R, y + 1.2 * R - 10)
    else:
        envelope(d, xb + trem, y + 2.3 * R, 0.9)
    if local > pg(seg, 2) - 0.2:   # tears
        for j in range(2):
            ph = (local * 0.8 + j * 0.5) % 1
            for s in (-1, 1):
                tx, ty = xb + s * 0.32 * R, y + 0.1 * R + ph * 0.8 * R
                d.ellipse((tx - 8, ty - 13, tx + 8, ty + 13), fill=(150, 200, 255), outline=INK, width=3)
    # a flash from the dark car: someone took a photo
    fl = local - (seg['t1'] - seg['t0'] - 0.9)
    if 0 < fl < 0.5:
        g = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
        r = 60 + 500 * fl
        ImageDraw.Draw(g).ellipse((230 - r, 1330 - r, 230 + r, 1330 + r), fill=(255, 255, 255, int(220 * (1 - fl / 0.5))))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(20)))
        im = E3.flash(im, 0.35 * (1 - fl / 0.5))
    return im

def car(t, local, seg):
    im = night((10, 12, 24), (24, 26, 36)); lamp(im, 160)
    car_body(im, 640, 1260)
    d = ImageDraw.Draw(im)
    win = ease((local - kw(seg, 1) + 0.4) / 0.8)
    wx0, wy0, wx1, wy1 = 640 - 300, 960, 640 + 280, 1150
    d.rounded_rectangle((wx0, wy0, wx1, wy1), radius=40, fill=(8, 8, 10))
    d.rounded_rectangle((wx0, wy0 + (wy1 - wy0) * win, wx1, wy1), radius=30, fill=(44, 50, 66))      # glass going down
    for k in range(2): d.line([(wx0 + 60 + k * 120, wy0 + (wy1 - wy0) * win + 10), (wx0 + 140 + k * 120, wy1 - 10)], fill=(80, 90, 110), width=6)
    # Emre walks in from the right, holding the envelope out
    walk = ease((local - 0.1) / 1.2)
    ex = SW + 260 - 600 * walk
    hand_out = local > pg(seg, 1) + 0.6
    person(im, ex, 820, 150, kit='keeper', gloves=False, expr='worried' if local < pg(seg, 3) else 'shock',
           pose='point' if False else 'down', t=t, look=-0.8)
    d = ImageDraw.Draw(im)
    # gloved hand comes out of the window and takes the envelope
    grab = ease((local - pg(seg, 2) + 0.1) / 0.5) if win > 0.8 else 0
    hx = wx1 - 40 + 120 * grab
    if grab > 0:
        capsule(d, (wx1 - 160, 1060), (hx, 1060), 50, (20, 20, 22), 6)
        circ(d, hx, 1060, 44, (20, 20, 22), 6)
    env_x = (ex - 160) if grab < 1 else hx + 10
    env_x = ex - 160 + (hx + 10 - (ex - 160)) * grab
    if not (grab >= 1 and local > pg(seg, 3) + 0.4):
        envelope(d, env_x, 1060 if grab else 1300 - 240 * ease((local - pg(seg, 1)) / 0.6), 0.85)
    # cigarette-free menace: two eyes glint inside the car on the last line
    if local > pg(seg, 3):
        for s in (-1, 1): circ(d, 560 + s * 40, 1030, 10, (255, 230, 120), 0)
    return im

def photo(t, local, seg):
    im = E3.blurry_room((30, 52, 34), (14, 24, 16))   # training ground greens
    d = ImageDraw.Draw(im)
    capsule(d, (SW / 2 - 560, SH + 120), (SW / 2 - 330, 1700), 300, (240, 240, 240), 8)
    for k in range(3): d.line([(SW / 2 - 560 + k * 60 - 60, SH), (SW / 2 - 380 + k * 60 - 60, 1750)], fill=INK, width=40)
    px, py, pw, ph = SW / 2 - 400, 340, 800, 1520
    d = E3.phone_screen(im, px, py, pw, ph)
    d.rectangle((px + 26, py + 60, px + pw - 26, py + 200), fill=(30, 34, 44))
    circ(d, px + 110, py + 130, 44, (90, 96, 120), 0)
    d.text((px + 110, py + 130), '?', font=font(56), fill=(230, 230, 240), anchor='mm')
    d.text((px + 180, py + 110), 'Bilinmeyen Numara', font=font(38, 'bold'), fill=(240, 240, 245), anchor='lm')
    d.text((px + 180, py + 158), 'çevrimiçi', font=font(28, 'bold'), fill=(120, 200, 130), anchor='lm')
    y = py + 250
    a = ease((local - kw(seg, 1) + 0.15) / 0.3)
    if a > 0:
        off = (1 - a) * 60
        bx0, by0 = px + 50, y + off
        d.rounded_rectangle((bx0, by0, bx0 + 640, by0 + 470), radius=30, fill=(46, 50, 62))
        ph_ = Image.new('RGB', (600, 430), (22, 24, 34)); pd = ImageDraw.Draw(ph_)
        pd.polygon([(420, 0), (600, 0), (600, 430), (260, 430)], fill=(70, 62, 44))     # lamp light
        pd.rectangle((0, 330, 600, 430), fill=(40, 40, 46))
        # two figures handing over an envelope
        circ(pd, 210, 160, 34, (210, 210, 210), 3); pd.rectangle((172, 196, 248, 330), fill=(230, 230, 230))
        for k in range(4): pd.rectangle((178 + k * 18, 196, 186 + k * 18, 330), fill=(30, 30, 30))
        circ(pd, 400, 160, 34, (210, 210, 210), 3); pd.rectangle((362, 196, 438, 330), fill=(46, 160, 92))
        pd.rectangle((280, 236, 330, 268), fill=(250, 245, 230), outline=(20, 20, 20), width=3)
        if local > kw(seg, 2) - 0.1:
            pd.ellipse((120, 90, 300, 350), outline=(230, 40, 40), width=8)
        ph_ = ph_.filter(ImageFilter.GaussianBlur(1.6))
        n = np.random.default_rng(4).normal(0, 16, (430, 600, 1)).astype(np.int16)
        ph_ = Image.fromarray(np.clip(np.asarray(ph_).astype(np.int16) + n, 0, 255).astype(np.uint8))
        im.paste(ph_, (int(bx0 + 20), int(by0 + 20)))
        d = ImageDraw.Draw(im)
        d.text((bx0 + 620, by0 + 450), '23:41', font=font(24, 'bold'), fill=(200, 200, 210), anchor='rd')
        y += 500
    b = ease((local - kw(seg, 4) + 0.6) / 0.3)
    if b > 0:
        off = (1 - b) * 60; fb = font(54, 'bold')
        lines = ['Pazar günü', 'ikiniz de', 'kaybedeceksiniz.']
        w = max(d.textlength(l, font=fb) for l in lines) + 80; h = 74 * len(lines) + 44
        d.rounded_rectangle((px + 50, y + off, px + 50 + w, y + h + off), radius=34, fill=(120, 30, 34))
        for i, l in enumerate(lines): d.text((px + 90, y + 30 + i * 74 + off), l, font=fb, fill=(255, 245, 245))
    elif local > pg(seg, 3) - 0.2:
        for k in range(3):
            circ(d, px + 110 + k * 46, y + 50 - 12 * max(0, math.sin(t * 8 - k)), 14, (150, 150, 160), 0)
    if 0 < local - kw(seg, 0) + 0.15 < 0.8:
        im = im.transform(im.size, Image.AFFINE, (1, 0, 12 * math.sin(local * 100), 0, 1, 0))
    return im

def pitch():
    im = B.vgrad((SW, SH), (120, 170, 210), (170, 205, 225)).convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle((0, 1100, SW, SH), fill=(52, 140, 66))
    for k in range(6):
        if k % 2: d.rectangle((0, 1100 + k * 260, SW, 1100 + (k + 1) * 260), fill=(60, 152, 74))
    d.rectangle((420, 900, 1020, 1110), outline=(250, 250, 250), width=14)
    for x in (140, 420, 1060, 1300):
        d.polygon([(x, 1400), (x - 40, 1490), (x + 40, 1490)], fill=(250, 130, 30), outline=INK)
    return im.filter(ImageFilter.GaussianBlur(5)).convert('RGBA')

def coach4(t, local, seg):
    im = B.cached('pitch', pitch)
    person(im, SW / 2, 820, 380, kit='coach', expr='angry', pose='point' if local > pg(seg, 1) else 'down',
           hair=(180, 180, 185), hair_style='bald', legs=False, t=t, blink=B.is_blink(t, 6))
    return im

def trap(t, local, seg):
    im = B.cached('pitch', pitch).filter(ImageFilter.GaussianBlur(10)).convert('RGBA')
    person(im, SW / 2, 900, 430, kit='bjk', expr='shock' if local > pg(seg, 1) else 'worried', armband=True,
           legs=False, blink=B.is_blink(t, 1))
    k = ease((local - kw(seg, 1) + 0.1) / 0.6)
    if k > 0:   # a net drops over you
        net = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); nd = ImageDraw.Draw(net)
        top = -SH + (SH + 200) * k
        for x in range(-SH, SW + SH, 90):
            nd.line([(x, top), (x + SH, top + SH)], fill=(235, 235, 235, 230), width=9)
            nd.line([(x + SH, top), (x, top + SH)], fill=(235, 235, 235, 230), width=9)
        im.alpha_composite(net)
        im.alpha_composite(Image.new('RGBA', (SW, SH), (0, 0, 0, int(70 * k))))
    return im

def face4(t, local, seg):
    im = B.cached('pitch', pitch).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    sell = local < pg(seg, 2)
    im.alpha_composite(Image.new('RGBA', (SW, SH), (150, 20, 30, 110) if sell else (200, 220, 255, 70)))
    person(im, SW / 2, 900, 430, kit='bjk', expr='worried', armband=True, legs=False, blink=B.is_blink(t, 1))
    d = ImageDraw.Draw(im); yy = 620 + (t * 120) % 300
    d.polygon([(SW / 2 + 330, yy - 40), (SW / 2 + 305, yy + 20), (SW / 2 + 355, yy + 20)], fill=(180, 220, 255))
    circ(d, SW / 2 + 330, yy + 22, 27, (180, 220, 255), 4)
    side = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); sd = ImageDraw.Draw(side)
    if sell: sd.ellipse((-500, 300, 400, 1700), fill=(230, 30, 40, 90))
    else: sd.ellipse((SW - 400, 300, SW + 500, 1700), fill=(255, 255, 255, 110))
    im.alpha_composite(side.filter(ImageFilter.GaussianBlur(80)))
    return im

def end_card4(t):
    im = B.bg_stadium(t).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
    im.alpha_composite(Image.new('RGBA', (SW, SH), (8, 8, 12, 190)))
    d = ImageDraw.Draw(im)
    f = font(118); k = ease(t / 0.4)
    d.text((SW / 2, 470 - 60 * (1 - k)), 'SEN OLSAN', font=f, fill=(255, 255, 255), anchor='mm')
    d.text((SW / 2, 600 - 60 * (1 - k)), 'NE YAPARDIN?', font=f, fill=LIME, anchor='mm')
    for i, (cx, col, title, sub) in enumerate(((SW / 2 - 330, (230, 50, 60), ['OYUNA', 'GEL'], 'maçı kaybet'),
                                               (SW / 2 + 330, (90, 180, 255), ['İTİRAF', 'ET'], 'fotoğrafı sen götür'))):
        kk = ease((t - 0.3 - i * 0.2) / 0.4)
        if kk <= 0: continue
        pulse = 1 + 0.03 * math.sin(t * 5 + i * 3)
        w2, h2 = 280 * kk * pulse, 340 * kk * pulse; cy = 1250
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), radius=40, fill=(24, 24, 30), outline=col, width=12)
        if kk > 0.6:
            if i == 0:
                envelope(d, cx, cy - 185, 1.3)
            else:   # photo frame
                d.rounded_rectangle((cx - 120, cy - 280, cx + 120, cy - 100), radius=14, fill=(240, 240, 240), outline=INK, width=6)
                d.rectangle((cx - 96, cy - 256, cx + 96, cy - 124), fill=(40, 44, 60))
                circ(d, cx - 30, cy - 200, 20, (220, 220, 220), 0); circ(d, cx + 30, cy - 200, 20, (220, 220, 220), 0)
            ft = font(92)
            d.text((cx, cy + 10), title[0], font=ft, fill=col, anchor='mm')
            d.text((cx, cy + 110), title[1], font=ft, fill=col, anchor='mm')
            d.text((cx, cy + 230), sub, font=font(42, 'bold'), fill=(235, 235, 235), anchor='mm')
    kv = ease((t - 0.7) / 0.3)
    if kv > 0:
        circ(d, SW / 2, 1250, 80 * kv, (245, 245, 245), 8)
        d.text((SW / 2, 1250), 'VS', font=font(70 * kv + 1), fill=INK, anchor='mm')
    if ease((t - 1.1) / 0.4) > 0:
        d.text((SW / 2, 1790), 'YORUMLARA YAZ', font=font(86), fill=(255, 255, 255), anchor='mm')
        d.text((SW / 2, 1895), 'en çok seçilen cevapla 5. bölüm gelecek', font=font(46, 'bold'), fill=(200, 200, 205), anchor='mm')
    return im

def draw_scene(seg, t, local):
    sid = seg['sc']['id']
    return {'give': give, 'car': car, 'photo': photo, 'coach4': coach4, 'trap': trap, 'face4': face4}[sid](t, local, seg) \
        if sid != 'end' else end_card4(local)
B.draw_scene = draw_scene

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    if '--timeline' in sys.argv:
        for s in B.TL: print(s['sc']['id'], round(s['t0'], 2), round(s['t1'], 2), [(round(p['t0'], 2), round(p['t1'], 2)) for p in s['pages']])
        print('TOTAL', round(B.TOTAL, 2), 'frames', B.NF); sys.exit()
    frames = [int(a) for a in sys.argv[sys.argv.index('--frames') + 1:]] if '--frames' in sys.argv else list(range(B.NF))
    from multiprocessing import Pool
    with Pool(4) as pool:
        for _ in pool.imap_unordered(B._work, [(n, out) for n in frames], chunksize=8): pass
    print('rendered', len(frames))
