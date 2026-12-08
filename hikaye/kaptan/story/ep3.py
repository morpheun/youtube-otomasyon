"""Bölüm 3 - 'Suçu Üstlendin'. Reuses story.py's kit (and ep2's helpers).
usage: python3 ep3.py OUTDIR [--frames a b ...] [--timeline]"""
import sys, os, math, json, random
_argv = sys.argv[:]
sys.argv = [sys.argv[0], '/dev/null']
import story as B
import ep2 as E2
sys.argv = _argv
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

SW, SH, INK, SKIN, LIME = B.SW, B.SH, B.INK, B.SKIN, B.LIME
ease, smooth, circ, capsule, person = B.ease, B.smooth, B.circ, B.capsule, B.person
pg = E2.pg

SCENES = [
    dict(id='coach3', hud=('0-2', 'DEVRE ARASI'), label='BÖLÜM 3 • SOYUNMA ODASI', cam=(1.0, 1.1, 0.5, 0.42),
         pages=['“KİMSE *KONUŞMUYOR* MU?', 'BU GOLLER / *NASIL* OLDU?”', 'HERKES YERE *BAKIYORDU*', 'SEN *AYAĞA* KALKTIN']),
    dict(id='blame', hud=('0-2', 'DEVRE ARASI'), label=None, cam=(1.0, 1.18, 0.5, 0.36),
         pages=['“SUÇ *BENDE* HOCAM', 'SAVUNMAYI BEN / *DAĞITTIM*” DEDİN']),
    dict(id='emre3', hud=('0-2', 'DEVRE ARASI'), label=None, cam=(1.0, 1.14, 0.5, 0.42),
         pages=['EMRE SANA *BAKTI*', 'GÖZLERİ *DOLUYDU*', '“ABİ... / *NEDEN* YAPTIN BUNU?”',
                'CEVAP *VERMEDİN*', 'SADECE OMZUNA *VURDUN*']),
    dict(id='half2', hud=('0-2', "2. YARI • 46'"), label='2. YARI', cam=(1.12, 1.0, 0.5, 0.5),
         pages=['*İKİNCİ* YARI', 'EMRE ARTIK / BAŞKA BİR *KALECİ*']),
    dict(id='save_a', hud=('0-2', "2. YARI • 52'"), label=None, cam=(1.0, 1.08, 0.5, 0.5),
         pages=['ELLİ İKİNCİ DAKİKADA / *KURTARDI*']),
    dict(id='save_b', hud=('0-2', "2. YARI • 67'"), label=None, cam=(1.0, 1.08, 0.5, 0.5),
         pages=['ALTMIŞ YEDİDE / YİNE *KURTARDI*']),
    dict(id='header', hud=('0-2', "2. YARI • 74'"), label=None, cam=(1.0, 1.1, 0.5, 0.45),
         pages=['YETMİŞ DÖRTTE / KAFAYI *SEN* VURDUN', 'FARK *BİRE* İNDİ']),
    dict(id='equal', hud=('1-2', "2. YARI • 88'"), label=None, cam=(1.0, 1.08, 0.5, 0.45),
         pages=['SEKSEN SEKİZDE / EMRE’NİN *UZUN* TOPU...', 'VE SENİN GOLÜN / *EŞİTLİK!*']),
    dict(id='penalty', hud=('2-2', "2. YARI • 90+3'"), label=None, cam=(1.0, 1.16, 0.5, 0.48),
         pages=['DOKSAN ÜÇÜNCÜ *DAKİKA*', 'PENALTI... / *ONLARA*', 'EMRE KÖŞEYE *UZANDI*...', 'VE *KURTARDI!*']),
    dict(id='party', hud=('2-2', 'MAÇ SONU'), label='SOYUNMA ODASI', cam=(1.0, 1.08, 0.5, 0.45),
         pages=['SOYUNMA ODASINDA / HERKES *ŞARKI* SÖYLERKEN']),
    dict(id='emremsg', hud=('2-2', 'MAÇ SONU'), label=None, cam=(1.08, 1.0, 0.5, 0.45),
         pages=['EMRE’NİN TELEFONUNA / BİR *MESAJ* DÜŞTÜ']),
    dict(id='emreface', hud=('2-2', 'MAÇ SONU'), label=None, cam=(1.0, 1.15, 0.5, 0.38),
         pages=['“ABİ, O PARA ANNEMİN / *AMELİYATINA* GİTTİ', 'BENDE TEK *KURUŞ* YOK”']),
    dict(id='bank', hud=('2-2', 'MAÇ SONU'), label=None, cam=(1.0, 1.06, 0.5, 0.5),
         pages=['TAM O AN SENİN / TELEFONUN *TİTREDİ*', 'DERBİ PRİMİN *YATMIŞTI*', '*TUTAR*...', 'EMRE’NİN BORCUYLA / BİREBİR *AYNI*']),
    dict(id='face3', hud=('2-2', 'MAÇ SONU'), label=None, cam=(1.0, 1.25, 0.5, 0.36),
         pages=['PRİMİNİ VERİRSEN / EMRE *KURTULUR*', 'AMA O ADAMLAR / ARTIK SENİ DE *TANIR*',
                'POLİSE GİDERSEN / HER ŞEY *BİTER*', 'AMA EMRE DE *YANAR*']),
    dict(id='end', hud=None, label=None, cam=(1.0, 1.0, 0.5, 0.5), pages=[], dur=6.5),
]
B.SCENES = SCENES

GAP_AFTER = {('coach3', 3): 0.4, ('emre3', 1): 0.3, ('emre3', 4): 0.5, ('save_a', 0): 0.5, ('save_b', 0): 0.5,
             ('header', 0): 0.7, ('equal', 1): 0.9, ('penalty', 1): 0.6, ('penalty', 3): 1.1,
             ('emremsg', 0): 0.9, ('bank', 2): 0.4, ('bank', 3): 0.6, ('face3', 1): 0.4, ('face3', 3): 0.9}
E2.VO.clear(); E2.END_VO = None
E2.GAP_AFTER.clear(); E2.GAP_AFTER.update(GAP_AFTER)
E2.SCENES[:] = SCENES
if os.path.exists('vo3/cues.json'):
    raw = json.load(open('vo3/cues.json'))
    E2.VO.update({(k.split('|')[0], int(k.split('|')[1])): [tuple(s) for s in v] for k, v in raw['pages'].items()})
    E2.END_VO = [tuple(s) for s in raw['end']]

B.TL, B.TOTAL = E2.build()
B.NF = int(B.TOTAL * B.FPS)

# ------------------------------------------------------------------ helpers
def kw(seg, i):
    """local time of page i's first keyword (falls back to its last word)"""
    if i >= len(seg['pages']): return 99
    p = seg['pages'][i]; idx = 0; hit = None
    for line in p['lines']:
        for w, key in line:
            if key and hit is None: hit = idx
            idx += 1
    return p['wt'][hit if hit is not None else -1] - seg['t0']

def font(sz, w='black'):
    return ImageFont.truetype({'black': B.FONT_BLACK, 'bold': B.FONT_BOLD}[w], int(sz))

def flash(im, a, col=(255, 255, 255)):
    if a <= 0: return im
    im.alpha_composite(Image.new('RGBA', im.size, col + (int(255 * min(1, a) * 0.75),)))
    return im

def big_text(im, txt, y, g, size=260, col=(255, 255, 255), stroke=(200, 30, 40)):
    a = int(255 * (1 - smooth((g - 1.3) / 0.5)))
    if g < 0 or a <= 0: return
    lay = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((SW / 2, y), txt, font=font(size + 60 * ease(g / 0.3)), fill=col + (a,), anchor='mm',
                             stroke_width=14, stroke_fill=stroke + (a,))
    im.alpha_composite(lay)

def ball(d, bx, by, r):
    circ(d, bx, by, r, (250, 250, 250), 6)
    d.polygon([(bx - r * 0.3, by - r * 0.35), (bx + r * 0.3, by - r * 0.35), (bx + r * 0.45, by + r * 0.1),
               (bx, by + r * 0.45), (bx - r * 0.45, by + r * 0.1)], fill=INK)

def confetti(im, t, n=90, seed=5):
    d = ImageDraw.Draw(im); r = random.Random(seed)
    cols = [(255, 255, 255), (30, 30, 34), (245, 200, 40), (200, 40, 50), (198, 244, 50)]
    for i in range(n):
        x = (r.uniform(0, SW) + 60 * math.sin(t * 2 + i)) % SW
        y = (r.uniform(-SH, SH) + t * r.uniform(300, 600)) % SH
        a = t * 4 + i
        w, h = 22 * abs(math.cos(a)) + 4, 34
        d.rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill=cols[i % len(cols)])

def goal_frame(im):
    d = ImageDraw.Draw(im)
    gx0, gx1, gy0, gy1 = 200, SW - 200, 1080, 1760
    net = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); nd = ImageDraw.Draw(net)
    nd.rectangle((gx0 + 60, gy0 + 60, gx1 - 60, gy1), fill=(20, 40, 30, 120))
    for x in range(gx0, gx1 + 1, 48): nd.line([(x, gy0), (x + (x - SW / 2) * -0.06, gy1)], fill=(235, 235, 235, 150), width=3)
    for y in range(gy0, gy1 + 1, 48): nd.line([(gx0, y), (gx1, y)], fill=(235, 235, 235, 150), width=3)
    im.alpha_composite(net)
    d.rectangle((gx0 - 22, gy0 - 22, gx1 + 22, gy0 + 8), fill=(250, 250, 250), outline=INK, width=6)
    d.rectangle((gx0 - 22, gy0 - 22, gx0 + 8, gy1), fill=(250, 250, 250), outline=INK, width=6)
    d.rectangle((gx1 - 8, gy0 - 22, gx1 + 22, gy1), fill=(250, 250, 250), outline=INK, width=6)

def keeper_save(im, t, local, shot, side=1, expr_ready='angry'):
    """Emre faces the camera, dives to `side` and holds the ball."""
    d = ImageDraw.Draw(im)
    dive = ease((local - shot) / 0.55)
    R = 120
    kc = Image.new('RGBA', (900, 1500), (0, 0, 0, 0))
    bob = 0 if dive > 0 else 10 * math.sin(t * 9)
    person(kc, 450, 360 + bob, R, kit='keeper', expr=expr_ready if dive < 0.6 else 'happy',
           pose='hug', gloves=True, t=0, blink=B.is_blink(t, 3))
    th = -62 * dive * side
    kc_r = kc.rotate(th, resample=Image.BICUBIC, expand=True)
    kx, ky = SW / 2 + 190 * dive * side, 1060 + 60 * dive
    im.alpha_composite(kc_r, (int(kx - kc_r.width / 2), int(ky - kc_r.height / 2 + 300)))
    # where his diving-side glove ended up (rotate the glove offset around the canvas centre)
    hx, hy = 450 + side * 1.75 * R - 450, 360 + 0.9 * R - 750
    a = math.radians(-th)
    gx = kx + hx * math.cos(a) - hy * math.sin(a); gy = ky + 300 + hx * math.sin(a) + hy * math.cos(a)
    k = smooth((local - shot + 0.05) / 0.55)
    if local >= shot - 0.1:
        p0 = (SW / 2 - 140 * side, SH + 120)
        bx, by = p0[0] + (gx - p0[0]) * k, p0[1] + (gy - p0[1]) * k
        r = 110 - 55 * k
        if k < 1:
            for j in range(1, 5):
                kk = max(0, k - j * 0.05)
                circ(d, p0[0] + (gx - p0[0]) * kk, p0[1] + (gy - p0[1]) * kk, r * (1 + 0.1 * j), (255, 255, 255, 60), 0)
        ball(d, bx, by, r)
        g = local - shot - 0.55
        if 0 < g < 0.35:  # impact burst
            for i in range(10):
                an = i * math.pi / 5
                d.line([(gx + math.cos(an) * 90, gy + math.sin(an) * 90), (gx + math.cos(an) * (150 + 200 * g), gy + math.sin(an) * (150 + 200 * g))],
                       fill=(255, 240, 160), width=10)
    return im

def scoreboard(t, local, minute, before, after, flip):
    im = B.bg_stadium(t).filter(ImageFilter.GaussianBlur(6)).convert('RGBA')
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 140, 480, SW - 140, 1280
    d.rounded_rectangle((x0, y0, x1, y1), radius=40, fill=(10, 12, 18), outline=(70, 74, 90), width=14)
    for y in range(y0 + 20, y1, 10): d.line([(x0 + 20, y), (x1 - 20, y)], fill=(16, 18, 26), width=2)
    on = local >= flip
    fl = on and int((local - flip) * 6) % 2 == 0 and local - flip < 1.5
    pop = 1 + 0.18 * (1 - ease((local - flip) / 0.35)) if on else 1
    d.text((SW / 2, 900), after if on else before, font=font(300 * pop), fill=(120, 255, 120) if fl else (255, 210, 60), anchor='mm')
    d.text((SW / 2, 610), minute, font=font(90), fill=(230, 230, 240), anchor='mm')
    d.text((x0 + 210, 1170), 'EV', font=font(70, 'bold'), fill=(220, 220, 230), anchor='mm')
    d.text((x1 - 210, 1170), 'DEP', font=font(70, 'bold'), fill=(220, 220, 230), anchor='mm')
    if on: confetti(im, local - flip, 70)
    return im

def phone_screen(im, px, py, pw, ph):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((px, py, px + pw, py + ph), radius=80, fill=(20, 20, 24), outline=INK, width=10)
    d.rounded_rectangle((px + 26, py + 26, px + pw - 26, py + ph - 26), radius=60, fill=(14, 16, 22))
    return d

def blurry_room(c0=(40, 34, 30), c1=(18, 16, 14)):
    im = B.vgrad((SW, SH), c0, c1).convert('RGBA'); d = ImageDraw.Draw(im)
    for k in range(7): circ(d, 200 + k * 190, 500 + (k % 3) * 400, 160, tuple(min(255, c + 26 + k * 3) for c in c0), 0)
    return im.filter(ImageFilter.GaussianBlur(40)).convert('RGBA')

# ------------------------------------------------------------------ scenes
def coach3(t, local, seg):
    im = B.cached('locker', B.bg_locker)
    d = ImageDraw.Draw(im)
    stand = ease((local - pg(seg, 3)) / 0.6)
    look = ease((local - pg(seg, 3) - 0.2) / 0.4)
    person(im, 390, 560, 190, kit='coach', expr='angry', pose='point' if local < pg(seg, 2) else 'down',
           hair=(180, 180, 185), hair_style='bald', t=t, look=look * 1.0)
    # bench with the team, heads down
    d.rounded_rectangle((60, 1500, SW - 60, 1580), radius=20, fill=(90, 62, 44), outline=INK, width=6)
    row = [(230, (40, 30, 24), 'bjk'), (530, (90, 60, 40), 'bjk'), (910, (46, 160, 92), 'keeper'), (1210, (150, 110, 60), 'bjk')]
    for i, (x, hc, kit) in enumerate(row):
        if kit == 'keeper': hc = (60, 44, 30)
        lk = -1 if x > SW / 2 else 1
        person(im, x, 1060, 125, kit=kit, expr='sad', hair=hc, gloves=kit == 'keeper', legs=False,
               blink=not look and B.is_blink(t, i) or (local < pg(seg, 3) and local > pg(seg, 2)), look=lk * look * -0.9)
    # you rise in front
    if stand > 0:
        person(im, SW / 2 + 40, 1900 - 700 * stand, 250, kit='bjk', expr='neutral', armband=True, legs=False, blink=B.is_blink(t, 5))
    return im

def blame(t, local, seg):
    im = B.cached('locker', B.bg_locker).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    person(im, SW / 2, 900, 430, kit='bjk', expr='neutral', armband=True, legs=False, blink=B.is_blink(t, 1))
    d = ImageDraw.Draw(im)
    # firm brows
    for s in (-1, 1):
        d.line([(SW / 2 + s * 0.42 * 430, 900 - 0.26 * 430), (SW / 2 + s * 0.18 * 430, 900 - 0.22 * 430)], fill=INK, width=22)
    return im

def emre3(t, local, seg):
    im = B.cached('locker', B.bg_locker)
    d = ImageDraw.Draw(im)
    x, y, R = SW / 2, 1020, 240
    for s in (-1, 1):
        capsule(d, (x + s * 0.45 * R, y + 3.8 * R), (x + s * 0.7 * R, y + 4.6 * R), 0.34 * R, (30, 120, 66), 6)
        capsule(d, (x + s * 0.7 * R, y + 4.6 * R), (x + s * 0.75 * R, y + 5.6 * R), 0.3 * R, (30, 120, 66), 6)
    B.poly(d, [(x - 0.92 * R, y + 3.5 * R), (x + 0.92 * R, y + 3.5 * R), (x + 1.0 * R, y + 4.3 * R), (x - 1.0 * R, y + 4.3 * R)], (30, 120, 66), 6)
    up = ease(local / 0.6)
    person(im, x, y + 40 * (1 - up), R, kit='keeper', expr='sad', gloves=True, legs=False, blink=B.is_blink(t, 2) and local > 1)
    d = ImageDraw.Draw(im)
    if local > pg(seg, 1) - 0.2:  # tears from the eyes
        for j in range(3):
            ph = (local * 0.8 + j * 0.33) % 1.0
            for s in (-1, 1):
                tx, ty = x + s * 0.32 * R, y + 0.12 * R + ph * 0.9 * R
                d.ellipse((tx - 10, ty - 16, tx + 10, ty + 16), fill=(150, 200, 255), outline=INK, width=3)
        for s in (-1, 1):
            d.ellipse((x + s * 0.3 * R - 26, y - 0.02 * R - 22, x + s * 0.3 * R + 26, y - 0.02 * R + 6), outline=(150, 200, 255), width=6)
    # your hand lands on his shoulder
    k = ease((local - kw(seg, 4) + 0.25) / 0.35)
    if k > 0:
        sx, sy = x - 1.0 * R + 40, y + 1.45 * R
        ax = -260 + (sx + 260) * k
        capsule(d, (ax - 500, sy + 300), (ax, sy), 0.5 * R, (240, 240, 240), 8)
        for i in range(3): d.line([(ax - 500 + i * 70 - 40, sy + 330), (ax - 120 + i * 70 - 60, sy + 40)], fill=INK, width=26)
        circ(d, ax + 10, sy, 0.3 * R, SKIN, 8)
    return im

def half2(t, local, seg):
    im = B.bg_stadium(t)
    goal_frame(im)
    person(im, SW / 2, 1240 + 8 * math.sin(t * 6), 140, kit='keeper', expr='angry', pose='hug', gloves=True, t=t * 0.3)
    d = ImageDraw.Draw(im)
    if local > pg(seg, 1):  # he claps his gloves
        k = (local - pg(seg, 1)) * 3
        if int(k) % 2 == 0 and k < 4:
            for i in range(6):
                an = i * math.pi / 3
                d.line([(SW / 2 + math.cos(an) * 60, 1000 + math.sin(an) * 60), (SW / 2 + math.cos(an) * 110, 1000 + math.sin(an) * 110)], fill=(255, 240, 160), width=8)
    return im

def save(t, local, seg, side):
    im = B.bg_stadium(t); goal_frame(im)
    shot = kw(seg, 0) - 0.75
    keeper_save(im, t, local, shot, side)
    return im

def header(t, local, seg):
    if local >= pg(seg, 1):
        return scoreboard(t, local - pg(seg, 1), "74'", '0 - 2', '1 - 2', kw(seg, 1) - pg(seg, 1))
    im = B.bg_stadium(t); d = ImageDraw.Draw(im)
    hit = kw(seg, 0)
    jump = math.sin(min(max((local - hit + 0.55) / 1.1, 0), 1) * math.pi)
    px, py, R = SW / 2 - 60, 1150 - 320 * jump, 170
    person(im, px, py, R, kit='bjk', expr='happy' if local > hit + 0.5 else 'angry', pose='hug' if jump > 0.2 else 'down',
           armband=True, t=0)
    hx, hy = px, py - 0.9 * R
    if local < hit:
        k = smooth((local - hit + 1.0) / 1.0)
        p0 = (-120, 300)
        bx = p0[0] + (hx - p0[0]) * k; by = p0[1] + (hy - p0[1]) * k - 260 * math.sin(k * math.pi)
        if k > 0: ball(d, bx, by, 70)
    else:
        k = smooth((local - hit) / 0.5)
        bx, by = hx + (SW + 200 - hx) * k, hy + (520 - hy) * k
        for j in range(1, 5):
            kk = max(0, k - j * 0.06)
            circ(d, hx + (SW + 200 - hx) * kk, hy + (520 - hy) * kk, 70 * (1 + 0.1 * j), (255, 255, 255, 60), 0)
        ball(d, bx, by, 70)
        big_text(im, 'GOL', 560, local - hit - 0.45, stroke=(20, 20, 24))
    return im

def equal(t, local, seg):
    if local >= pg(seg, 1):
        return scoreboard(t, local - pg(seg, 1), "88'", '1 - 2', '2 - 2', kw(seg, 1) - pg(seg, 1))
    im = B.bg_stadium(t); d = ImageDraw.Draw(im)
    # long ball arcing over the stadium from Emre's side
    k = smooth((local - 0.3) / max(1.0, pg(seg, 1) - 0.4))
    person(im, 260, 1500, 95, kit='keeper', expr='angry', gloves=True, pose='point', t=0)
    for j in range(14, -1, -1):
        kk = max(0, k - j * 0.025)
        bx = 380 + (SW + 100 - 380) * kk; by = 1450 - 1250 * math.sin(kk * math.pi * 0.85)
        if j: circ(d, bx, by, 40 * (1 - j / 18), (255, 255, 255, 90), 0)
        else: ball(d, bx, by, 55)
    return im

def penalty(t, local, seg):
    im = B.bg_stadium(t); goal_frame(im)
    shot = kw(seg, 2) - 0.45
    dark = 1 - smooth((local - shot - 0.6) / 0.3) if local < pg(seg, 2) + 2 else 0
    if local < shot:
        # build-up: Emre bouncing on the line, ball on the spot, taker from behind
        keeper_save(im, t, -1, 0, -1, expr_ready='angry')
        d = ImageDraw.Draw(im)
        ball(d, SW / 2, 1990, 70)
        tx, ty = SW / 2 + 380, 2200
        d.ellipse((tx - 260, ty - 40, tx + 260, ty + 900), fill=(206, 60, 52), outline=INK, width=8)
        d.text((tx, ty + 230), '9', font=font(220), fill=(255, 255, 255), anchor='mm')
        circ(d, tx, ty - 120, 130, (40, 28, 22), 8)
        if local > pg(seg, 1):  # tunnel-vision darkening
            v = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
            ImageDraw.Draw(v).ellipse((-200, 600, SW + 200, 2400), fill=(0, 0, 0, 0))
            im.alpha_composite(Image.new('RGBA', (SW, SH), (0, 0, 0, int(70 * smooth((local - pg(seg, 1)) / 0.6)))))
        return im
    keeper_save(im, t, local, shot, -1)
    g = local - shot - 0.55
    if g > 0:
        flash(im, 1 - g / 0.3)
        if local > pg(seg, 3): confetti(im, local - pg(seg, 3), 110)
    return im

def party(t, local, seg):
    im = B.cached('locker', B.bg_locker)
    hairs = [(40, 30, 24), (90, 60, 40), (20, 20, 22), (150, 110, 60)]
    for i, x in enumerate((240, 560, 880, 1200)):
        hop = abs(math.sin(t * 7 + i * 1.3)) * 70
        kit = 'keeper' if i == 2 else 'bjk'
        person(im, x, 900 - hop, 135, kit=kit, expr='happy', pose='hug', hair=hairs[i], gloves=i == 2,
               armband=i == 1, t=t + i, legs=True)
    confetti(im, local, 120)
    return im

def emremsg(t, local, seg):
    im = blurry_room()
    d = ImageDraw.Draw(im)
    capsule(d, (SW / 2 + 560, SH + 120), (SW / 2 + 330, 1700), 300, (46, 160, 92), 8)   # green keeper sleeve
    px, py, pw, ph = SW / 2 - 400, 360, 800, 1500
    d = phone_screen(im, px, py, pw, ph)
    d.rectangle((px + 26, py + 60, px + pw - 26, py + 200), fill=(30, 34, 44))
    circ(d, px + 110, py + 130, 44, (90, 96, 120), 0)
    d.text((px + 110, py + 130), '?', font=font(56), fill=(230, 230, 240), anchor='mm')
    d.text((px + 180, py + 110), 'Bilinmeyen Numara', font=font(38, 'bold'), fill=(240, 240, 245), anchor='lm')
    d.text((px + 180, py + 158), 'çevrimiçi', font=font(28, 'bold'), fill=(120, 200, 130), anchor='lm')
    fb = font(52, 'bold')
    a = ease((local - kw(seg, 0) + 0.1) / 0.3)
    y = py + 280
    if a > 0:
        off = (1 - a) * 60
        lines = ['Maçı sen bozdun.', 'Parayı yarın', 'akşama kadar getir.']
        w = max(d.textlength(l, font=fb) for l in lines) + 80; h = 72 * len(lines) + 44
        d.rounded_rectangle((px + 60, y + off, px + 60 + w, y + h + off), radius=34, fill=(120, 30, 34))
        for i, l in enumerate(lines): d.text((px + 100, y + 30 + i * 72 + off), l, font=fb, fill=(255, 245, 245))
        d.text((px + 60 + w - 20, y + h + off - 10), '23:14', font=font(24, 'bold'), fill=(230, 200, 200), anchor='rd')
    else:
        for k in range(3):
            circ(d, px + 110 + k * 46, y + 50 - 12 * max(0, math.sin(t * 8 - k)), 14, (150, 150, 160), 0)
    # phone buzz
    if 0 < local - kw(seg, 0) < 0.6:
        im = im.transform(im.size, Image.AFFINE, (1, 0, 10 * math.sin(local * 90), 0, 1, 0))
    return im

def emreface(t, local, seg):
    im = blurry_room((60, 50, 44), (24, 20, 18))
    x, y, R = SW / 2, 900, 400
    person(im, x, y, R, kit='keeper', expr='worried', pose='phone', gloves=True, legs=False, t=t, blink=B.is_blink(t, 4))
    d = ImageDraw.Draw(im)
    for j in range(2):
        ph = (local * 0.7 + j * 0.5) % 1.0
        for s in (-1, 1):
            tx, ty = x + s * 0.32 * R, y + 0.12 * R + ph * 0.8 * R
            d.ellipse((tx - 14, ty - 22, tx + 14, ty + 22), fill=(150, 200, 255), outline=INK, width=4)
    return im

def bank(t, local, seg):
    im = blurry_room((30, 34, 44), (12, 14, 20))
    d = ImageDraw.Draw(im)
    capsule(d, (SW / 2 - 560, SH + 120), (SW / 2 - 330, 1700), 300, (240, 240, 240), 8)   # striped sleeve
    for k in range(3): d.line([(SW / 2 - 560 + k * 60 - 60, SH), (SW / 2 - 380 + k * 60 - 60, 1750)], fill=INK, width=40)
    px, py, pw, ph = SW / 2 - 400, 340, 800, 1520
    d = phone_screen(im, px, py, pw, ph)
    # lock-screen clock
    d.text((SW / 2, py + 190), '23:15', font=font(170), fill=(235, 238, 245), anchor='mm')
    d.text((SW / 2, py + 290), 'Pazar, 8 Aralık', font=font(40, 'bold'), fill=(170, 175, 190), anchor='mm')
    a = ease((local - kw(seg, 1) + 0.2) / 0.35)
    if a > 0:
        by = py + 350 - (1 - a) * 160
        d.rounded_rectangle((px + 50, by, px + pw - 50, by + 260), radius=40, fill=(238, 240, 246))
        d.rounded_rectangle((px + 80, by + 34, px + 150, by + 104), radius=18, fill=(30, 110, 200))
        d.text((px + 115, by + 69), '₺', font=font(48), fill=(255, 255, 255), anchor='mm')
        d.text((px + 175, by + 50), 'BANKA', font=font(32, 'bold'), fill=(90, 94, 110), anchor='lm')
        d.text((px + pw - 80, by + 50), 'şimdi', font=font(28, 'bold'), fill=(120, 124, 140), anchor='rm')
        d.text((px + 80, by + 140), 'Derbi primi yatırıldı', font=font(46, 'bold'), fill=(20, 22, 30), anchor='lm')
        zoom = 1 + 0.25 * smooth((local - pg(seg, 2)) / 0.4) if local > pg(seg, 2) else 1
        d.text((px + 80, by + 210), '+480.000 ₺', font=font(64 * zoom), fill=(30, 150, 70), anchor='lm')
    # the hospital bill from part 1 slides in next to it
    b = ease((local - kw(seg, 3) + 0.4) / 0.4)
    if b > 0:
        bx, byy = px + pw / 2 - 200, SH + 40 - (SH - 1060) * b
        pap = Image.new('RGBA', (600, 640), (0, 0, 0, 0)); pd = ImageDraw.Draw(pap)
        pd.rectangle((10, 10, 590, 630), fill=(250, 250, 245), outline=INK, width=8)
        pd.text((300, 90), 'FATURA', font=font(70), fill=INK, anchor='mm')
        for k in range(4): pd.line([(70, 190 + k * 70), (530, 190 + k * 70)], fill=(170, 170, 170), width=10)
        pd.text((300, 520), '480.000 ₺', font=font(84), fill=(200, 30, 40), anchor='mm')
        pap = pap.resize((380, 405)).rotate(6, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(pap, (int(bx), int(byy)))
        if local > kw(seg, 3):
            d = ImageDraw.Draw(im)
            d.text((SW / 2, 1020), '=', font=font(200), fill=LIME, anchor='mm', stroke_width=10, stroke_fill=INK)
    if 0 < local - kw(seg, 0) + 0.15 < 0.8:   # vibrate
        im = im.transform(im.size, Image.AFFINE, (1, 0, 12 * math.sin(local * 100), 0, 1, 0))
    return im

def face3(t, local, seg):
    im = B.cached('locker', B.bg_locker).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    if local < pg(seg, 2):
        tint = (40, 200, 90, int(60 + 20 * math.sin(t * 3)))          # money-green glow
    else:
        tint = ((220, 40, 50, 90) if int(t * 3) % 2 == 0 else (40, 80, 230, 90))  # police lights
    im.alpha_composite(Image.new('RGBA', (SW, SH), tint))
    person(im, SW / 2, 900, 430, kit='bjk', expr='worried', armband=True, legs=False, blink=B.is_blink(t, 1))
    d = ImageDraw.Draw(im); yy = 620 + (t * 120) % 300
    d.polygon([(SW / 2 + 330, yy - 40), (SW / 2 + 305, yy + 20), (SW / 2 + 355, yy + 20)], fill=(180, 220, 255))
    circ(d, SW / 2 + 330, yy + 22, 27, (180, 220, 255), 4)
    side = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); sd = ImageDraw.Draw(side)
    if local < pg(seg, 2):
        sd.rectangle((0, 0, SW, SH), fill=(0, 0, 0, 0))
        sd.ellipse((-500, 300, 400, 1700), fill=(60, 230, 110, 70))
    else:
        c = (230, 40, 50, 90) if int(t * 3) % 2 == 0 else (50, 90, 240, 90)
        sd.ellipse((SW - 400, 300, SW + 500, 1700), fill=c)
    im.alpha_composite(side.filter(ImageFilter.GaussianBlur(80)))
    return im

def end_card3(t):
    im = B.bg_stadium(t).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
    im.alpha_composite(Image.new('RGBA', (SW, SH), (8, 8, 12, 190)))
    d = ImageDraw.Draw(im)
    f = font(118); k = ease(t / 0.4)
    d.text((SW / 2, 470 - 60 * (1 - k)), 'SEN OLSAN', font=f, fill=(255, 255, 255), anchor='mm')
    d.text((SW / 2, 600 - 60 * (1 - k)), 'NE YAPARDIN?', font=f, fill=LIME, anchor='mm')
    for i, (cx, col, title, sub) in enumerate(((SW / 2 - 330, (245, 200, 40), ['PRİMİNİ', 'VER'], 'borcu sen kapat'),
                                               (SW / 2 + 330, (60, 130, 240), ['POLİSE', 'GİT'], 'her şeyi anlat'))):
        kk = ease((t - 0.3 - i * 0.2) / 0.4)
        if kk <= 0: continue
        pulse = 1 + 0.03 * math.sin(t * 5 + i * 3)
        w2, h2 = 280 * kk * pulse, 340 * kk * pulse; cy = 1250
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), radius=40, fill=(24, 24, 30), outline=col, width=12)
        if kk > 0.6:
            if i == 0:   # banknote
                d.rounded_rectangle((cx - 150, cy - 260, cx + 150, cy - 110), radius=16, fill=(90, 190, 110), outline=INK, width=6)
                circ(d, cx, cy - 185, 46, (60, 150, 80), 5)
                d.text((cx, cy - 185), '₺', font=font(60), fill=(255, 255, 255), anchor='mm')
            else:        # siren
                c = (230, 40, 50) if int(t * 4) % 2 == 0 else (50, 100, 240)
                d.chord((cx - 90, cy - 290, cx + 90, cy - 110), 180, 360, fill=c, outline=INK, width=6)
                d.rectangle((cx - 120, cy - 200, cx + 120, cy - 150), fill=(60, 60, 70), outline=INK, width=6)
            ft = font(92)
            d.text((cx, cy + 10), title[0], font=ft, fill=col, anchor='mm')
            d.text((cx, cy + 110), title[1], font=ft, fill=col, anchor='mm')
            d.text((cx, cy + 230), sub, font=font(42, 'bold'), fill=(235, 235, 235), anchor='mm')
    kv = ease((t - 0.7) / 0.3)
    if kv > 0:
        circ(d, SW / 2, 1250, 80 * kv, (245, 245, 245), 8)
        d.text((SW / 2, 1250), 'VS', font=font(70 * kv + 1), fill=INK, anchor='mm')
    kb = ease((t - 1.1) / 0.4)
    if kb > 0:
        d.text((SW / 2, 1790), 'YORUMLARA YAZ', font=font(86), fill=(255, 255, 255), anchor='mm')
        d.text((SW / 2, 1895), 'en çok seçilen cevapla 4. bölüm gelecek', font=font(46, 'bold'), fill=(200, 200, 205), anchor='mm')
    return im

def draw_scene(seg, t, local):
    sid = seg['sc']['id']
    if sid == 'coach3': return coach3(t, local, seg)
    if sid == 'blame': return blame(t, local, seg)
    if sid == 'emre3': return emre3(t, local, seg)
    if sid == 'half2': return half2(t, local, seg)
    if sid == 'save_a': return save(t, local, seg, 1)
    if sid == 'save_b': return save(t, local, seg, -1)
    if sid == 'header': return header(t, local, seg)
    if sid == 'equal': return equal(t, local, seg)
    if sid == 'penalty': return penalty(t, local, seg)
    if sid == 'party': return party(t, local, seg)
    if sid == 'emremsg': return emremsg(t, local, seg)
    if sid == 'emreface': return emreface(t, local, seg)
    if sid == 'bank': return bank(t, local, seg)
    if sid == 'face3': return face3(t, local, seg)
    if sid == 'end': return end_card3(local)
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
