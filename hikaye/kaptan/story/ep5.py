"""Bölüm 5 - 'Ses Kaydı'. Reuses story.py / ep2 / ep3 / ep4 helpers.
usage: python3 ep5.py OUTDIR [--frames a b ...] [--timeline]"""
import sys, os, math, json, random
_argv = sys.argv[:]
sys.argv = [sys.argv[0], '/dev/null']
import story as B
import ep2 as E2
import ep3 as E3
import ep4 as E4
sys.argv = _argv
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

SW, SH, INK, SKIN, LIME = B.SW, B.SH, B.INK, B.SKIN, B.LIME
ease, smooth, circ, capsule, person = B.ease, B.smooth, B.circ, B.capsule, B.person
pg, kw, font = E2.pg, E3.kw, E3.font

SCENES = [
    dict(id='dawn', hud=('07:30', 'CUMARTESİ'), label='BÖLÜM 5 • FEDERASYON', cam=(1.12, 1.22, 0.5, 0.45),
         pages=['İTİRAF ETMEYE / *KARAR* VERDİN', 'CUMARTESİ SABAHI / FEDERASYONUN / *KAPISINDASIN*',
                'TAM İÇERİ *GİRECEKKEN*...', '“ABİ, *DUR!*”']),
    dict(id='record', hud=('07:31', 'CUMARTESİ'), label=None, cam=(1.0, 1.1, 0.5, 0.42),
         pages=['“O GECE ARABADA / TELEFONUM *KAYITTAYDI*', 'SESLERİ, PLAKAYI... / HER ŞEYİ *KAYDETTİM*”']),
    dict(id='weigh', hud=('07:31', 'CUMARTESİ'), label=None, cam=(1.0, 1.18, 0.5, 0.36),
         pages=['BU KAYITLA ADAMLARI / *YAKALATABİLİRSİN*', 'AMA KAYIT / ORTAYA ÇIKARSA / EMRE’NİN DE *SUÇU* ÇIKAR']),
    dict(id='emre5', hud=('07:31', 'CUMARTESİ'), label=None, cam=(1.0, 1.15, 0.5, 0.38),
         pages=['“ABİ, BU SEFER / BENİ *KORUMA*', 'NE KARAR VERİRSEN / *ARKANDAYIM*”', 'İLK KEZ / EMRE *SENİ* KORUYORDU']),
    dict(id='watch', hud=('07:32', 'CUMARTESİ'), label=None, cam=(1.06, 1.0, 0.5, 0.45),
         pages=['TELEFONUN *TİTREDİ*', '“FEDERASYONUN / KAPISINDASIN, *KAPTAN*”', '“SENİ *GÖRÜYORUZ*”']),
    dict(id='face5', hud=('YARIN', 'KÜME MAÇI'), label=None, cam=(1.0, 1.25, 0.5, 0.36),
         pages=['KAYDI TESLİM / EDERSEN ADAMLAR / *YAKALANIR*', 'AMA EMRE DE / *CEZA* ALIR',
                'KAYDI KOZ / OLARAK TUTARSAN / EMRE *KURTULUR*', 'AMA ARTIK ONLARLA / *PAZARLIK* EDİYORSUN']),
    dict(id='end', hud=None, label=None, cam=(1.0, 1.0, 0.5, 0.5), pages=[], dur=6.5),
]
B.SCENES = SCENES
GAP_AFTER = {('dawn', 0): 0.4, ('dawn', 2): 0.3, ('dawn', 3): 0.6, ('record', 1): 0.6, ('weigh', 1): 0.6,
             ('watch', 0): 0.3, ('emre5', 2): 0.7, ('watch', 2): 1.0, ('face5', 1): 0.4, ('face5', 3): 0.9}
E2.VO.clear(); E2.END_VO = None
E2.GAP_AFTER.clear(); E2.GAP_AFTER.update(GAP_AFTER)
E2.SCENES[:] = SCENES
if os.path.exists('vo5/cues.json'):
    raw = json.load(open('vo5/cues.json'))
    E2.VO.update({(k.split('|')[0], int(k.split('|')[1])): [tuple(s) for s in v] for k, v in raw['pages'].items()})
    E2.END_VO = [tuple(s) for s in raw['end']]
B.TL, B.TOTAL = E2.build()
B.NF = int(B.TOTAL * B.FPS)

# ------------------------------------------------------------------ backgrounds
def building():
    im = B.vgrad((SW, SH), (250, 176, 120), (120, 104, 140)).convert('RGBA'); d = ImageDraw.Draw(im)
    circ(d, 1180, 560, 120, (255, 220, 160), 0)                                   # low sun
    d.rectangle((80, 380, SW - 80, 1500), fill=(210, 206, 200), outline=INK, width=8)
    d.polygon([(40, 400), (SW / 2, 200), (SW - 40, 400)], fill=(196, 190, 186), outline=INK)
    d.rounded_rectangle((SW / 2 - 330, 440, SW / 2 + 330, 540), radius=14, fill=(30, 50, 110), outline=INK, width=6)
    d.text((SW / 2, 490), 'FEDERASYON', font=font(74), fill=(255, 255, 255), anchor='mm')
    for x in (180, 380, SW - 380, SW - 180):                                       # columns
        d.rectangle((x - 40, 560, x + 40, 1500), fill=(232, 228, 222), outline=INK, width=6)
    d.rectangle((SW / 2 - 180, 900, SW / 2 + 180, 1500), fill=(70, 90, 110), outline=INK, width=8)   # glass door
    d.line([(SW / 2, 900), (SW / 2, 1500)], fill=INK, width=6)
    for k in range(5):                                                               # steps
        d.rectangle((40 - k * 20, 1500 + k * 60, SW - 40 + k * 20, 1560 + k * 60), fill=(190 - k * 6, 186 - k * 6, 180 - k * 6), outline=INK, width=5)
    d.rectangle((0, 1800, SW, SH), fill=(120, 116, 120))
    return im

def street():
    im = B.vgrad((SW, SH), (250, 176, 120), (120, 104, 140)).convert('RGBA'); d = ImageDraw.Draw(im)
    for i, (x, w, h) in enumerate(((0, 300, 900), (320, 260, 700), (600, 340, 1000), (960, 280, 760), (1260, 220, 880))):
        d.rectangle((x, 1500 - h, x + w, 1500), fill=(110 + i * 8, 96 + i * 6, 120), outline=INK, width=6)
        for yy in range(1500 - h + 60, 1460, 110):
            for xx in range(x + 30, x + w - 40, 80): d.rectangle((xx, yy, xx + 40, yy + 60), fill=(255, 214, 150))
    d.rectangle((0, 1500, SW, SH), fill=(70, 70, 78))
    for x in range(0, SW, 260): d.rectangle((x, 1890, x + 140, 1910), fill=(240, 230, 200))
    return im

def phone_ui(im, px, py, pw, ph, title='Bilinmeyen Numara'):
    d = E3.phone_screen(im, px, py, pw, ph)
    d.rectangle((px + 26, py + 60, px + pw - 26, py + 200), fill=(30, 34, 44))
    circ(d, px + 110, py + 130, 44, (90, 96, 120), 0)
    d.text((px + 110, py + 130), '?', font=font(56), fill=(230, 230, 240), anchor='mm')
    d.text((px + 180, py + 110), title, font=font(38, 'bold'), fill=(240, 240, 245), anchor='lm')
    d.text((px + 180, py + 158), 'çevrimiçi', font=font(28, 'bold'), fill=(120, 200, 130), anchor='lm')
    return d

def bubble(d, x, y, lines, a, fill=(120, 30, 34), fb=None):
    if a <= 0: return y
    fb = fb or font(54, 'bold'); off = (1 - a) * 60
    w = max(d.textlength(l, font=fb) for l in lines) + 80; h = 74 * len(lines) + 44
    d.rounded_rectangle((x, y + off, x + w, y + h + off), radius=34, fill=fill)
    for i, l in enumerate(lines): d.text((x + 40, y + 30 + i * 74 + off), l, font=fb, fill=(255, 245, 245))
    return y + h + 30

# ------------------------------------------------------------------ scenes
def dawn(t, local, seg):
    im = B.cached('fed', building)
    walk = ease(local / 1.2)
    stop = local > pg(seg, 2) + 0.5
    x, y, R = SW / 2 + 40, 1060 - 60 * walk, 150
    person(im, x, y, R, kit='bjk', armband=True, expr='neutral' if local < pg(seg, 3) else 'shock',
           look=0 if local < pg(seg, 3) else -0.9, blink=B.is_blink(t, 1))
    if local > pg(seg, 3) - 0.6:     # Emre runs in from the left
        k = ease((local - pg(seg, 3) + 0.6) / 0.8)
        ex = -200 + 520 * k; hop = abs(math.sin(local * 14)) * 40 * (1 - k)
        person(im, ex, 1120 - hop, 140, kit='keeper', gloves=False, pose='hug', expr='worried', t=t)
    return im

def record(t, local, seg):
    im = E3.blurry_room((150, 110, 90), (60, 44, 40))
    person(im, 430, 820, 300, kit='keeper', gloves=False, expr='worried', legs=False, look=0.8, blink=B.is_blink(t, 2))
    px, py, pw, ph = 760, 520, 600, 1060
    d = E3.phone_screen(im, px, py, pw, ph)
    d.text((px + pw / 2, py + 130), 'Ses Kaydı', font=font(46, 'bold'), fill=(235, 235, 245), anchor='mm')
    d.text((px + pw / 2, py + 190), '23:58 • siyah araba', font=font(32, 'bold'), fill=(150, 150, 165), anchor='mm')
    sec = 4 * 60 + 12 + int(max(0, local - pg(seg, 1)) * 0)
    d.text((px + pw / 2, py + 330), f'0{sec // 60}:{sec % 60:02d}', font=font(120), fill=(255, 255, 255), anchor='mm')
    r = random.Random(int(t * 12))
    for i in range(16):
        h = 30 + (r.random() * 220 if local > 0.2 else 20)
        bx = px + 70 + i * 30
        d.rounded_rectangle((bx, py + 520 - h / 2, bx + 16, py + 520 + h / 2), radius=8, fill=(255, 80, 80) if i % 3 == 0 else (230, 230, 240))
    if int(t * 2) % 2 == 0: circ(d, px + pw / 2, py + 700, 50, (230, 40, 40), 6)
    else: circ(d, px + pw / 2, py + 700, 50, (120, 20, 20), 6)
    if local > kw(seg, 1) - 0.1:      # plate number snapshot
        d.rounded_rectangle((px + 70, py + 790, px + pw - 70, py + 870), radius=10, fill=(250, 250, 250), outline=INK, width=5)
        d.text((px + pw / 2, py + 830), '34 KPT 1903', font=font(46), fill=INK, anchor='mm')
    return im

def weigh(t, local, seg):
    im = B.cached('fed', building).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    good = local < pg(seg, 1)
    im.alpha_composite(Image.new('RGBA', (SW, SH), (60, 110, 230, 70) if good else (180, 30, 40, 80)))
    person(im, SW / 2, 900, 430, kit='bjk', expr='neutral' if good else 'worried', armband=True, legs=False, blink=B.is_blink(t, 1))
    d = ImageDraw.Draw(im)
    if good:   # handcuffs icon floats in
        a = ease((local - kw(seg, 0) + 0.2) / 0.4)
        if a > 0:
            cx, cy = 1180, 420 - 40 * (1 - a)
            for s in (-1, 1): circ(d, cx + s * 70, cy, 56, (210, 214, 224), 12)
            d.line([(cx - 20, cy), (cx + 20, cy)], fill=(210, 214, 224), width=14)
    else:      # Emre's small sad portrait
        a = ease((local - kw(seg, 1) + 0.2) / 0.4)
        if a > 0:
            lay = Image.new('RGBA', (360, 360), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            ld.ellipse((0, 0, 360, 360), fill=(60, 80, 70), outline=INK, width=8)
            B.head(ld, 180, 170, 110, 'sad')
            ld.rectangle((90, 300, 270, 360), fill=(46, 160, 92))
            m = Image.new('L', (360, 360), 0); ImageDraw.Draw(m).ellipse((4, 4, 356, 356), fill=255)
            lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay.split()[3]), np.asarray(m))))
            im.alpha_composite(lay, (900, int(300 + 40 * (1 - a))))
    return im

def emre5(t, local, seg):
    im = B.cached('fed', building).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    x, y, R = SW / 2, 900, 400
    person(im, x, y, R, kit='keeper', gloves=False, expr='sad' if local < pg(seg, 1) else 'neutral', legs=False, blink=B.is_blink(t, 3))
    d = ImageDraw.Draw(im)
    if local < pg(seg, 2):
        for j in range(2):
            ph = (local * 0.7 + j * 0.5) % 1.0
            for s in (-1, 1):
                tx, ty = x + s * 0.32 * R, y + 0.12 * R + ph * 0.8 * R
                d.ellipse((tx - 14, ty - 22, tx + 14, ty + 22), fill=(150, 200, 255), outline=INK, width=4)
    else:   # warm light: he has your back
        g = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((-300, 200, SW + 300, 1900), fill=(255, 210, 140, 40))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(90)))
    return im

def watch(t, local, seg):
    if local < pg(seg, 2):
        im = E3.blurry_room((150, 110, 90), (60, 44, 40)); d = ImageDraw.Draw(im)
        capsule(d, (SW / 2 - 560, SH + 120), (SW / 2 - 330, 1700), 300, (240, 240, 240), 8)
        for k in range(3): d.line([(SW / 2 - 560 + k * 60 - 60, SH), (SW / 2 - 380 + k * 60 - 60, 1750)], fill=INK, width=40)
        px, py, pw, ph = SW / 2 - 400, 340, 800, 1520
        d = phone_ui(im, px, py, pw, ph)
        y = py + 260
        bubble(d, px + 50, y, ['Federasyonun', 'kapısındasın,', 'kaptan.'], ease((local - kw(seg, 1) + 0.6) / 0.3))
        if local < pg(seg, 1) - 0.1:
            for k in range(3): circ(d, px + 110 + k * 46, y + 50 - 12 * max(0, math.sin(t * 8 - k)), 14, (150, 150, 160), 0)
        if 0 < local - kw(seg, 0) + 0.15 < 0.8:
            im = im.transform(im.size, Image.AFFINE, (1, 0, 12 * math.sin(local * 100), 0, 1, 0))
        return im
    im = B.cached('street', street)
    E4.car_body(im, 760, 1560, lit=False)
    d = ImageDraw.Draw(im)
    l = local - pg(seg, 2)
    on = l > 0.3 and int((l - 0.3) * 4) % 2 == 0 and l < 2.3
    if on:
        g = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        for cx in (1240, 1330): gd.ellipse((cx - 140, 1390, cx + 140, 1590), fill=(255, 248, 210, 230))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(30))); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(6)))
    for s in (-1, 1): circ(d, 640 + s * 40, 1320, 10, (255, 230, 120), 0)
    return im

def face5(t, local, seg):
    im = B.cached('fed', building).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    hand = local < pg(seg, 2)
    im.alpha_composite(Image.new('RGBA', (SW, SH), (60, 110, 230, 80) if hand else (200, 150, 30, 90)))
    person(im, SW / 2, 900, 430, kit='bjk', expr='worried', armband=True, legs=False, blink=B.is_blink(t, 1))
    d = ImageDraw.Draw(im); yy = 620 + (t * 120) % 300
    d.polygon([(SW / 2 + 330, yy - 40), (SW / 2 + 305, yy + 20), (SW / 2 + 355, yy + 20)], fill=(180, 220, 255))
    circ(d, SW / 2 + 330, yy + 22, 27, (180, 220, 255), 4)
    side = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); sd = ImageDraw.Draw(side)
    if hand: sd.ellipse((-500, 300, 400, 1700), fill=(80, 140, 255, 100))
    else: sd.ellipse((SW - 400, 300, SW + 500, 1700), fill=(255, 200, 40, 100))
    im.alpha_composite(side.filter(ImageFilter.GaussianBlur(80)))
    return im

def end_card5(t):
    im = B.bg_stadium(t).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
    im.alpha_composite(Image.new('RGBA', (SW, SH), (8, 8, 12, 190)))
    d = ImageDraw.Draw(im)
    f = font(118); k = ease(t / 0.4)
    d.text((SW / 2, 470 - 60 * (1 - k)), 'SEN OLSAN', font=f, fill=(255, 255, 255), anchor='mm')
    d.text((SW / 2, 600 - 60 * (1 - k)), 'NE YAPARDIN?', font=f, fill=LIME, anchor='mm')
    for i, (cx, col, title, sub) in enumerate(((SW / 2 - 330, (90, 180, 255), ['TESLİM', 'ET'], 'kaydı federasyona ver'),
                                               (SW / 2 + 330, (245, 200, 40), ['KOZ', 'YAP'], 'sakla, pazarlık et'))):
        kk = ease((t - 0.3 - i * 0.2) / 0.4)
        if kk <= 0: continue
        pulse = 1 + 0.03 * math.sin(t * 5 + i * 3)
        w2, h2 = 280 * kk * pulse, 340 * kk * pulse; cy = 1250
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), radius=40, fill=(24, 24, 30), outline=col, width=12)
        if kk > 0.6:
            if i == 0:   # folder
                d.rectangle((cx - 130, cy - 250, cx + 130, cy - 110), fill=(240, 200, 120), outline=INK, width=6)
                d.rectangle((cx - 130, cy - 280, cx - 40, cy - 250), fill=(240, 200, 120), outline=INK, width=6)
            else:        # waveform
                for j in range(9):
                    h = [40, 90, 60, 130, 80, 120, 50, 100, 40][j]
                    d.rounded_rectangle((cx - 130 + j * 30, cy - 185 - h / 2, cx - 114 + j * 30, cy - 185 + h / 2), radius=8, fill=col)
            ft = font(92)
            d.text((cx, cy + 10), title[0], font=ft, fill=col, anchor='mm')
            d.text((cx, cy + 110), title[1], font=ft, fill=col, anchor='mm')
            d.text((cx, cy + 230), sub, font=font(40, 'bold'), fill=(235, 235, 235), anchor='mm')
    kv = ease((t - 0.7) / 0.3)
    if kv > 0:
        circ(d, SW / 2, 1250, 80 * kv, (245, 245, 245), 8)
        d.text((SW / 2, 1250), 'VS', font=font(70 * kv + 1), fill=INK, anchor='mm')
    if ease((t - 1.1) / 0.4) > 0:
        d.text((SW / 2, 1790), 'YORUMLARA YAZ', font=font(86), fill=(255, 255, 255), anchor='mm')
        d.text((SW / 2, 1895), 'en çok seçilen cevapla 6. bölüm gelecek', font=font(46, 'bold'), fill=(200, 200, 205), anchor='mm')
    return im

def draw_scene(seg, t, local):
    sid = seg['sc']['id']
    if sid == 'end': return end_card5(local)
    return {'dawn': dawn, 'record': record, 'weigh': weigh, 'emre5': emre5, 'watch': watch, 'face5': face5}[sid](t, local, seg)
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
