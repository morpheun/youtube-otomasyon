"""Bölüm 6 - 'Kaydı Teslim Ettin'. Reuses story.py / ep2 / ep3 / ep4 / ep5 helpers.
usage: python3 ep6.py OUTDIR [--frames a b ...] [--timeline]"""
import sys, os, math, json, random
_argv = sys.argv[:]
sys.argv = [sys.argv[0], '/dev/null']
import story as B
import ep2 as E2
import ep3 as E3
import ep4 as E4
import ep5 as E5
sys.argv = _argv
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

SW, SH, INK, SKIN, LIME = B.SW, B.SH, B.INK, B.SKIN, B.LIME
ease, smooth, circ, capsule, person = B.ease, B.smooth, B.circ, B.capsule, B.person
pg, kw, font = E2.pg, E3.kw, E3.font
B.KITS['suit'] = dict(kind='solid', a=(64, 66, 76), b=(46, 48, 56), sleeve=(64, 66, 76))

SCENES = [
    dict(id='office', hud=('07:40', 'CUMARTESİ'), label='BÖLÜM 6 • FEDERASYON', cam=(1.12, 1.0, 0.5, 0.42),
         pages=['KAYDI *TESLİM* ETTİN', 'MÜFETTİŞ KAYDI / *İKİ KEZ* DİNLEDİ', 'SONRA PLAKAYI / *SİSTEME* YAZDI']),
    dict(id='match', hud=('07:52', 'CUMARTESİ'), label=None, cam=(1.0, 1.08, 0.5, 0.4),
         pages=['PLAKA *11* ŞÜPHELİ / MAÇLA EŞLEŞTİ', 'MESELE SADECE / SENİN TAKIMIN / *DEĞİLDİ*']),
    dict(id='raid', hud=('23:10', 'CUMARTESİ'), label=None, cam=(1.0, 1.12, 0.5, 0.5),
         pages=['O GECE SİYAH ARABA / *DURDURULDU*', '*3 KİŞİ* / GÖZALTINA ALINDI']),
    dict(id='emre6', hud=('23:40', 'CUMARTESİ'), label=None, cam=(1.0, 1.12, 0.5, 0.36),
         pages=['“BİR SEZON / *MEN* CEZASI ALDIM', 'AMA YILLARDIR İLK KEZ / *RAHAT* UYUYACAĞIM', 'SEN BENİM İÇİN / *YETERİNCE* YAPTIN ABİ”']),
    dict(id='msg6', hud=('23:52', 'CUMARTESİ'), label=None, cam=(1.06, 1.0, 0.5, 0.45),
         pages=['TELEFONUN TİTREDİ / BU SEFER *MÜFETTİŞ*', '“DERBİ GÜNÜ ŞİKEYİ / *BİLİYOR* MUYDUN?”']),
    dict(id='memory', hud=('DERBİ', 'GÜNÜ'), label=None, cam=(1.0, 1.15, 0.5, 0.4),
         pages=['*BİLİYORDUN*', 'DERBİDEN ÖNCE / EMRE’Yİ KORİDORDA / *DUYMUŞTUN*', 'VE *SUSMUŞTUN*']),
    dict(id='coach6', hud=('23:55', 'CUMARTESİ'), label=None, cam=(1.0, 1.12, 0.5, 0.36),
         pages=['“KAPTAN, YARIN / *KÜME MAÇI* VAR!', 'SENİ *SAHADA* İSTİYORUM!”']),
    dict(id='face6', hud=('YARIN', 'KÜME MAÇI'), label=None, cam=(1.0, 1.25, 0.5, 0.36),
         pages=['HER ŞEYİ ANLATIRSAN / SEN DE *CEZA* ALIRSIN', 'YARIN SAHAYA / *ÇIKAMAZSIN*',
                'SAKLARSAN EMRE / *TEK BAŞINA* YANAR', 'VE BU SIR / *SENİNLE* KALIR']),
    dict(id='end', hud=None, label=None, cam=(1.0, 1.0, 0.5, 0.5), pages=[], dur=6.5),
]
B.SCENES = SCENES
GAP_AFTER = {('office', 0): 0.5, ('office', 2): 0.6, ('match', 0): 0.4, ('match', 1): 0.7, ('raid', 1): 0.8,
             ('emre6', 2): 0.8, ('msg6', 0): 0.3, ('msg6', 1): 1.0, ('memory', 0): 0.4, ('memory', 2): 0.8,
             ('coach6', 1): 0.7, ('face6', 1): 0.5, ('face6', 3): 0.9}
E2.VO.clear(); E2.END_VO = None
E2.GAP_AFTER.clear(); E2.GAP_AFTER.update(GAP_AFTER)
E2.SCENES[:] = SCENES
if os.path.exists('vo6/cues.json'):
    raw = json.load(open('vo6/cues.json'))
    E2.VO.update({(k.split('|')[0], int(k.split('|')[1])): [tuple(s) for s in v] for k, v in raw['pages'].items()})
    E2.END_VO = [tuple(s) for s in raw['end']]
B.TL, B.TOTAL = E2.build()
B.NF = int(B.TOTAL * B.FPS)

building, phone_ui, bubble = E5.building, E5.phone_ui, E5.bubble

# ------------------------------------------------------------------ backgrounds
def office():
    im = B.vgrad((SW, SH), (196, 200, 206), (150, 154, 162)).convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle((760, 200, 1340, 760), fill=(250, 200, 140), outline=INK, width=10)            # window, morning
    d.line([(1050, 200), (1050, 760)], fill=INK, width=8); d.line([(760, 480), (1340, 480)], fill=INK, width=8)
    d.rectangle((120, 260, 520, 560), fill=(236, 232, 220), outline=INK, width=8)               # wall board
    d.text((320, 330), 'FEDERASYON', font=font(46), fill=(30, 50, 110), anchor='mm')
    d.text((320, 400), 'DİSİPLİN KURULU', font=font(34, 'bold'), fill=(60, 60, 70), anchor='mm')
    for k in range(3): d.line([(170, 460 + k * 30), (470, 460 + k * 30)], fill=(170, 170, 170), width=8)
    d.rectangle((0, 2140, SW, SH), fill=(110, 96, 86))
    return im

def desk(im):
    d = ImageDraw.Draw(im)
    d.rectangle((-20, 1480, SW + 20, 1580), fill=(150, 104, 70), outline=INK, width=10)
    d.rectangle((40, 1580, SW - 40, 2140), fill=(120, 82, 54), outline=INK, width=10)
    return d

def glasses(d, x, y, R):
    for s in (-1, 1): circ(d, x + s * 0.3 * R, y - 0.02 * R, 0.22 * R, None, max(4, int(R * 0.04)))
    d.line([(x - 0.08 * R, y - 0.04 * R), (x + 0.08 * R, y - 0.04 * R)], fill=INK, width=max(4, int(R * 0.04)))

def inspector(im, x, y, R, expr='neutral', t=0.0, pose='down'):
    person(im, x, y, R, kit='suit', expr=expr, pose=pose, hair=(170, 170, 176), legs=False, t=t, blink=B.is_blink(t, 4))
    d = ImageDraw.Draw(im)
    d.polygon([(x, y + 1.3 * R), (x - 0.12 * R, y + 1.6 * R), (x, y + 2.6 * R), (x + 0.12 * R, y + 1.6 * R)], fill=(170, 30, 40), outline=INK)
    glasses(d, x, y, R)

def wave(d, x, y, n, w, t, col=(255, 80, 80), amp=90):
    r = random.Random(int(t * 12))
    for i in range(n):
        h = 16 + r.random() * amp
        d.rounded_rectangle((x + i * w, y - h / 2, x + i * w + w * 0.55, y + h / 2), radius=6, fill=col if i % 3 == 0 else (230, 230, 240))

# ------------------------------------------------------------------ scenes
def office_sc(t, local, seg):
    im = B.cached('office', office).copy()
    inspector(im, 980, 1000, 270, expr='neutral' if local < pg(seg, 2) else 'worried', t=t)
    person(im, 330, 1080, 250, kit='bjk', armband=True, expr='worried', legs=False, look=0.9, blink=B.is_blink(t, 1))
    d = desk(im)
    # phone on the desk, playing the recording
    px, py = 540, 1280
    d.rounded_rectangle((px, py, px + 300, py + 200), radius=24, fill=(20, 20, 26), outline=INK, width=8)
    wave(d, px + 30, py + 100, 9, 28, t, amp=110)
    if local > kw(seg, 1) - 0.2:          # "x2" replay badge
        a = ease((local - kw(seg, 1) + 0.2) / 0.3)
        circ(d, px + 300, py, 60 * a + 1, (230, 50, 50), 6)
        if a > 0.6: d.text((px + 300, py), '×2', font=font(54), fill=(255, 255, 255), anchor='mm')
    # laptop
    lx = 1000
    on = local > pg(seg, 2)
    d.polygon([(lx - 60, 1480), (lx + 340, 1480), (lx + 300, 1280), (lx - 20, 1280)], fill=(60, 70, 90) if not on else (90, 170, 255), outline=INK)
    if on:
        g = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((lx - 200, 1120, lx + 480, 1620), fill=(120, 190, 255, 90))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(50)))
    return im

ROWS = ['MAÇ 03 • KULÜP A', 'MAÇ 07 • KULÜP B', 'MAÇ 12 • KULÜP A', 'MAÇ 15 • KULÜP C', 'MAÇ 18 • KULÜP B',
        'MAÇ 21 • KULÜP C', 'MAÇ 24 • KULÜP A', 'MAÇ 26 • KULÜP B', 'MAÇ 29 • KULÜP C', 'MAÇ 31 • KULÜP A', 'DERBİ • SİZİN MAÇ']
def match_sc(t, local, seg):
    im = Image.new('RGBA', (SW, SH), (12, 18, 34, 255)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((70, 260, SW - 70, 1350), radius=30, fill=(20, 30, 54), outline=(70, 110, 180), width=6)
    d.text((130, 320), 'PLAKA SORGU', font=font(50), fill=(150, 190, 255), anchor='lm')
    d.rounded_rectangle((130, 380, SW - 130, 480), radius=14, fill=(250, 250, 250), outline=INK, width=5)
    typed = '34 KPT 1903'[:max(0, min(11, int(local * 14)))]
    d.text((170, 430), typed + ('|' if int(t * 3) % 2 == 0 else ''), font=font(56), fill=INK, anchor='lm')
    n = int(max(0, local - 0.7) * 5.5)
    for i in range(min(n, len(ROWS))):
        y = 530 + i * 70
        last = i == len(ROWS) - 1
        d.rounded_rectangle((130, y, SW - 130, y + 58), radius=10, fill=(120, 30, 40) if last else (34, 46, 76))
        d.text((160, y + 29), ROWS[i], font=font(38, 'bold'), fill=(240, 240, 245), anchor='lm')
        d.rounded_rectangle((SW - 400, y + 9, SW - 150, y + 49), radius=8, fill=(230, 60, 60))
        d.text((SW - 275, y + 29), 'ŞÜPHELİ', font=font(30), fill=(255, 255, 255), anchor='mm')
    if local > pg(seg, 1):
        a = ease((local - pg(seg, 1)) / 0.3)
        im.alpha_composite(Image.new('RGBA', (SW, SH), (0, 0, 0, int(130 * a))))
        d = ImageDraw.Draw(im)
        d.text((SW / 2, 900), '3 KULÜP', font=font(150 + 90 * a), fill=(255, 255, 255), anchor='mm', stroke_width=14, stroke_fill=(30, 50, 110))
    return im

def raid_sc(t, local, seg):
    im = B.cached('night', E4.night).copy()
    ImageDraw.Draw(im).rectangle((0, 1380, SW, SH), fill=(38, 40, 48))
    E4.lamp(im, 240)
    E4.car_body(im, 800, 1180, lit=False)
    on = int(t * 4) % 2 == 0
    g = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse((-500, 200, 600, 1800), fill=(40, 90, 255, 150) if on else (40, 90, 255, 40))
    gd.ellipse((SW - 600, 200, SW + 500, 1800), fill=(255, 40, 50, 40) if on else (255, 40, 50, 150))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(90)))
    d = ImageDraw.Draw(im)
    if local > pg(seg, 1) - 0.2:   # three silhouettes beside the car
        for k in range(3):
            a = ease((local - pg(seg, 1) + 0.2 - k * 0.25) / 0.3)
            if a <= 0: continue
            x = 200 + k * 140; y = 1180
            circ(d, x, y - 220, 60, (10, 10, 14), 0)
            d.rounded_rectangle((x - 70, y - 160, x + 70, y + 160), radius=40, fill=(10, 10, 14))
    return im

def emre6(t, local, seg):
    im = E3.blurry_room((70, 70, 96), (26, 26, 40))
    relief = local > pg(seg, 1)
    if relief:
        g = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((-300, 200, SW + 300, 1900), fill=(255, 210, 140, 60))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(90)))
    x, y, R = SW / 2, 540, 330
    person(im, x, y, R, kit='keeper', gloves=False, pose='paper', expr='smile' if relief else 'sad', legs=False, blink=B.is_blink(t, 3))
    d = ImageDraw.Draw(im)
    px, py = x, y + 2.3 * R
    d.rectangle((px - 0.55 * R, py - 0.55 * R, px + 0.55 * R, py + 0.5 * R), fill=(250, 250, 245), outline=INK, width=8)
    d.text((px, py - 0.36 * R), 'KARAR', font=font(0.15 * R), fill=INK, anchor='mm')
    d.text((px, py - 0.08 * R), '1 SEZON', font=font(0.17 * R), fill=(200, 30, 40), anchor='mm')
    d.text((px, py + 0.14 * R), 'MEN', font=font(0.17 * R), fill=(200, 30, 40), anchor='mm')
    for s in (-1, 1): B.hand(d, (px + s * 0.48 * R, py + 0.25 * R), R)
    return im

def msg6(t, local, seg):
    im = E3.blurry_room((70, 70, 96), (26, 26, 40)); d = ImageDraw.Draw(im)
    capsule(d, (SW / 2 - 560, SH + 120), (SW / 2 - 330, 1700), 300, (240, 240, 240), 8)
    for k in range(3): d.line([(SW / 2 - 560 + k * 60 - 60, SH), (SW / 2 - 380 + k * 60 - 60, 1750)], fill=INK, width=40)
    px, py, pw, ph = SW / 2 - 400, 340, 800, 1520
    d = phone_ui(im, px, py, pw, ph, title='Müfettiş')
    y = py + 260
    bubble(d, px + 50, y, ['Kaptan, bir', 'sorum daha var.'], ease((local - 0.4) / 0.3), fill=(30, 70, 140))
    bubble(d, px + 50, y + 230, ['Derbi günü', 'şikeyi biliyor', 'muydun?'], ease((local - kw(seg, 1) + 0.6) / 0.3), fill=(30, 70, 140))
    if 0.7 < local < pg(seg, 1) - 0.1:
        for k in range(3): circ(d, px + 110 + k * 46, y + 280 - 12 * max(0, math.sin(t * 8 - k)), 14, (150, 150, 160), 0)
    if 0 < local - kw(seg, 0) + 0.15 < 0.8 and local < pg(seg, 1):
        im = im.transform(im.size, Image.AFFINE, (1, 0, 12 * math.sin(local * 100), 0, 1, 0))
    return im

def memory(t, local, seg):
    im = B.cached('corr', B.bg_corridor).convert('RGBA').copy()
    person(im, 380, 1000, 160, kit='keeper', gloves=False, pose='phone', expr='worried', t=t)
    person(im, 1080, 820, 260, kit='bjk', expr='shock' if local < pg(seg, 2) else 'sad', look=-0.9, legs=False, blink=B.is_blink(t, 1))
    a = np.asarray(im.convert('L')).astype(float)
    sep = np.stack([a * 1.0, a * 0.86, a * 0.66], 2).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(sep).convert('RGBA')
    v = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
    ImageDraw.Draw(v).ellipse((-200, 100, SW + 200, SH - 300), fill=(0, 0, 0, 0))
    vig = np.zeros((SH, SW), np.uint8)
    yy, xx = np.mgrid[0:SH, 0:SW]
    r = np.sqrt(((xx - SW / 2) / (SW * 0.7)) ** 2 + ((yy - SH * 0.42) / (SH * 0.6)) ** 2)
    k = 0.55 + 0.3 * smooth((local - pg(seg, 2)) / 0.6)
    vig = (np.clip(r - 0.5, 0, 1) * 2 * 255 * k).clip(0, 255).astype(np.uint8)
    im.alpha_composite(Image.merge('RGBA', [Image.new('L', (SW, SH), 0)] * 3 + [Image.fromarray(vig)]))
    return im

def coach6(t, local, seg):
    im = E3.blurry_room((40, 70, 50), (16, 26, 20))
    person(im, SW / 2, 800, 380, kit='coach', expr='angry', pose='phone' if local < pg(seg, 1) else 'point',
           hair=(180, 180, 185), hair_style='bald', legs=False, t=t, blink=B.is_blink(t, 6))
    return im

def face6(t, local, seg):
    im = B.cached('fed', building).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    tell = local < pg(seg, 2)
    im.alpha_composite(Image.new('RGBA', (SW, SH), (60, 110, 230, 80) if tell else (90, 40, 120, 90)))
    person(im, SW / 2, 900, 430, kit='bjk', expr='worried', armband=True, legs=False, blink=B.is_blink(t, 1))
    d = ImageDraw.Draw(im); yy = 620 + (t * 120) % 300
    d.polygon([(SW / 2 + 330, yy - 40), (SW / 2 + 305, yy + 20), (SW / 2 + 355, yy + 20)], fill=(180, 220, 255))
    circ(d, SW / 2 + 330, yy + 22, 27, (180, 220, 255), 4)
    side = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); sd = ImageDraw.Draw(side)
    if tell: sd.ellipse((-500, 300, 400, 1700), fill=(80, 140, 255, 100))
    else: sd.ellipse((SW - 400, 300, SW + 500, 1700), fill=(180, 90, 255, 100))
    im.alpha_composite(side.filter(ImageFilter.GaussianBlur(80)))
    return im

def end_card6(t):
    im = B.bg_stadium(t).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
    im.alpha_composite(Image.new('RGBA', (SW, SH), (8, 8, 12, 190)))
    d = ImageDraw.Draw(im)
    f = font(118); k = ease(t / 0.4)
    d.text((SW / 2, 470 - 60 * (1 - k)), 'SEN OLSAN', font=f, fill=(255, 255, 255), anchor='mm')
    d.text((SW / 2, 600 - 60 * (1 - k)), 'NE YAPARDIN?', font=f, fill=LIME, anchor='mm')
    for i, (cx, col, title, sub) in enumerate(((SW / 2 - 330, (90, 180, 255), ['HER ŞEYİ', 'ANLAT'], 'sen de ceza al'),
                                               (SW / 2 + 330, (190, 130, 255), ['SIRRI', 'SAKLA'], 'sahada kal'))):
        kk = ease((t - 0.3 - i * 0.2) / 0.4)
        if kk <= 0: continue
        pulse = 1 + 0.03 * math.sin(t * 5 + i * 3)
        w2, h2 = 280 * kk * pulse, 340 * kk * pulse; cy = 1250
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), radius=40, fill=(24, 24, 30), outline=col, width=12)
        if kk > 0.6:
            if i == 0:   # speech bubble
                d.rounded_rectangle((cx - 130, cy - 270, cx + 130, cy - 120), radius=40, fill=col, outline=INK, width=6)
                d.polygon([(cx - 60, cy - 125), (cx - 100, cy - 80), (cx - 20, cy - 125)], fill=col)
                for j in range(3): circ(d, cx - 60 + j * 60, cy - 195, 16, (24, 24, 30), 0)
            else:        # padlock
                d.arc((cx - 70, cy - 300, cx + 70, cy - 160), 180, 360, fill=col, width=22)
                d.rounded_rectangle((cx - 110, cy - 230, cx + 110, cy - 100), radius=20, fill=col, outline=INK, width=6)
                circ(d, cx, cy - 170, 18, (24, 24, 30), 0)
            ft = font(88)
            d.text((cx, cy + 10), title[0], font=ft, fill=col, anchor='mm')
            d.text((cx, cy + 110), title[1], font=ft, fill=col, anchor='mm')
            d.text((cx, cy + 230), sub, font=font(42, 'bold'), fill=(235, 235, 235), anchor='mm')
    kv = ease((t - 0.7) / 0.3)
    if kv > 0:
        circ(d, SW / 2, 1250, 80 * kv, (245, 245, 245), 8)
        d.text((SW / 2, 1250), 'VS', font=font(70 * kv + 1), fill=INK, anchor='mm')
    if ease((t - 1.1) / 0.4) > 0:
        d.text((SW / 2, 1790), 'YORUMLARA YAZ', font=font(86), fill=(255, 255, 255), anchor='mm')
        d.text((SW / 2, 1895), 'en çok seçilen cevapla 7. bölüm gelecek', font=font(46, 'bold'), fill=(200, 200, 205), anchor='mm')
    return im

def draw_scene(seg, t, local):
    sid = seg['sc']['id']
    if sid == 'end': return end_card6(local)
    return {'office': office_sc, 'match': match_sc, 'raid': raid_sc, 'emre6': emre6, 'msg6': msg6,
            'memory': memory, 'coach6': coach6, 'face6': face6}[sid](t, local, seg)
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
