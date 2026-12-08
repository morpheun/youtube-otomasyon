"""Bölüm 2 - 'Sustun'. Reuses story.py's drawing kit; overrides script, scenes and end card.
usage: python3 ep2.py OUTDIR [--frames a b ...] [--timeline]"""
import sys, os, math, json, random
_argv = sys.argv[:]
sys.argv = [sys.argv[0], '/dev/null']
import story as B
sys.argv = _argv
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

SW, SH, INK, SKIN, LIME = B.SW, B.SH, B.INK, B.SKIN, B.LIME
ease, smooth, circ, capsule, person = B.ease, B.smooth, B.circ, B.capsule, B.person

SCENES = [
    dict(id='tunnel2', hud=('21:00', 'BAŞLAMA DÜDÜĞÜ'), label='BÖLÜM 2 • TÜNEL', cam=(1.0, 1.12, 0.5, 0.42),
         pages=['*SUSTUN*', 'VE KOLUNA *KAPTANLIK* / BANDINI TAKTIN']),
    dict(id='stadium2', hud=('0-0', "1. YARI • 1'"), label='TRİBÜN', cam=(1.12, 1.0, 0.5, 0.45),
         pages=['MAÇ *BAŞLIYOR*', '*ELLİ BİN* KİŞİ / ADINI BAĞIRIYOR']),
    dict(id='goal1', hud=('0-0', "1. YARI • 12'"), label=None, cam=(1.0, 1.1, 0.5, 0.55),
         pages=['ON İKİNCİ DAKİKA / BASİT BİR *ŞUT*...', 'TOP EMRE’NİN / ELİNDEN *KAYIYOR*']),
    dict(id='facesad', hud=('0-1', "1. YARI • 13'"), label=None, cam=(1.0, 1.15, 0.5, 0.36),
         pages=['HERKES *ŞANSSIZLIK* DİYOR', 'SADECE SEN / *GERÇEĞİ* BİLİYORSUN']),
    dict(id='goal2', hud=('0-1', "1. YARI • 38'"), label=None, cam=(1.0, 1.1, 0.5, 0.4),
         pages=['OTUZ SEKİZİNCİ DAKİKA', '*İKİNCİ* GOL']),
    dict(id='halftime', hud=('0-2', 'DEVRE ARASI'), label='SOYUNMA ODASI', cam=(1.0, 1.12, 0.5, 0.48),
         pages=['*DEVRE ARASI*', 'EMRE KÖŞEDE / BAŞINI ELLERİNE *GÖMMÜŞ*',
                '“YAPAMADIM *KAPTAN*...', '*İKİNCİ YARI* / HEPSİNİ KURTARACAĞIM”']),
    dict(id='msg', hud=('0-2', 'DEVRE ARASI'), label=None, cam=(1.08, 1.0, 0.5, 0.45),
         pages=['TAM O AN TELEFONUNA / BİR *MESAJ* DÜŞÜYOR', '“KORİDORDA / SENİ DE *GÖRDÜK*', 'KONUŞURSAN / SEN DE *BATARSIN*”']),
    dict(id='coach2', hud=('0-2', 'DEVRE ARASI'), label='SOYUNMA ODASI', cam=(1.0, 1.12, 0.5, 0.42),
         pages=['“BU İLK YARIYI / BİRİ BANA *AÇIKLAYACAK!*”', 'BÜTÜN TAKIM / SANA *DÖNÜYOR*', 'KAPTAN *SENSİN*']),
    dict(id='facefinal', hud=('0-2', 'DEVRE ARASI'), label=None, cam=(1.0, 1.25, 0.5, 0.36),
         pages=['GERÇEĞİ SÖYLERSEN / İKİNİZ DE *BİTERSİNİZ*', 'EMRE’Yİ KORURSAN / BU SIR ÖMÜR BOYU / *PEŞİNİ* BIRAKMAZ']),
    dict(id='end', hud=None, label=None, cam=(1.0, 1.0, 0.5, 0.5), pages=[], dur=6.5),
]
B.SCENES = SCENES

# voice-over cues, filled in once the recordings arrive: (scene, page) -> [(source, start, end)]
VO = {}
END_VO = None
GAP_AFTER = {('tunnel2', 0): 0.5, ('goal1', 1): 0.6, ('goal2', 1): 0.7, ('facefinal', 1): 0.9, ('msg', 2): 0.5}
if os.path.exists('vo2/cues.json'):
    raw = json.load(open('vo2/cues.json'))
    VO = {tuple(k.split('|')[:1]) + (int(k.split('|')[1]),): [tuple(s) for s in v] for k, v in raw['pages'].items()}
    END_VO = [tuple(s) for s in raw['end']]

def build():
    t = 0.0; TL = []; B.CUES.clear()
    for sc in SCENES:
        start = t; pages = []
        for pi, p in enumerate(sc['pages']):
            lines, n = B.parse_page(B.fix_multi_keys(p))
            words = [w for l in lines for w, _ in l]
            segs = VO.get((sc['id'], pi))
            lead = 0.18; wt = []
            if segs:
                groups = [words] if len(segs) == 1 else [words[:1], words[1:]]
                tt = t + lead
                for (src, a, b), grp in zip(segs, groups):
                    B.CUES.append((src, a, b, tt))
                    tot = sum(B.syl(w) for w in grp); acc = 0
                    for w in grp:
                        wt.append(tt + (b - a) * 0.92 * acc / tot + 0.03); acc += B.syl(w)
                    tt += (b - a) + 0.12
                d = (tt - t) + GAP_AFTER.get((sc['id'], pi), 0.22)
            else:
                tt = t + lead
                for w in words: wt.append(tt); tt += 0.40
                d = n * 0.40 + 0.6 + GAP_AFTER.get((sc['id'], pi), 0.0)
            pages.append(dict(lines=lines, t0=t, t1=t + d, wt=wt))
            t += d
        if not sc['pages']:
            if END_VO:
                src, a, b = END_VO[0]
                B.CUES.append((src, a, b, t + 0.6))
                t += max(sc['dur'], 0.6 + (b - a) + 2.3)
            else:
                t += sc['dur']
        t += 0.05
        TL.append(dict(sc=sc, t0=start, t1=t, pages=pages))
    return TL, t

B.TL, B.TOTAL = build()
B.NF = int(B.TOTAL * B.FPS)

# ------------------------------------------------------------------ new drawings
def pg(seg, i):
    return seg['pages'][i]['t0'] - seg['t0'] if i < len(seg['pages']) else 99

def goal_scene(t, local, seg, second=False):
    im = B.bg_stadium(t)
    d = ImageDraw.Draw(im)
    # goal frame + net
    gx0, gx1, gy0, gy1 = 200, SW - 200, 1080, 1760
    net = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); nd = ImageDraw.Draw(net)
    nd.rectangle((gx0 + 60, gy0 + 60, gx1 - 60, gy1), fill=(20, 40, 30, 120))
    for x in range(gx0, gx1 + 1, 48): nd.line([(x, gy0), (x + (x - SW / 2) * -0.06, gy1)], fill=(235, 235, 235, 150), width=3)
    for y in range(gy0, gy1 + 1, 48): nd.line([(gx0, y), (gx1, y)], fill=(235, 235, 235, 150), width=3)
    im.alpha_composite(net)
    d.rectangle((gx0 - 22, gy0 - 22, gx1 + 22, gy0 + 8), fill=(250, 250, 250), outline=INK, width=6)
    d.rectangle((gx0 - 22, gy0 - 22, gx0 + 8, gy1), fill=(250, 250, 250), outline=INK, width=6)
    d.rectangle((gx1 - 8, gy0 - 22, gx1 + 22, gy1), fill=(250, 250, 250), outline=INK, width=6)
    shot = pg(seg, 1) + 0.15 if not second else 0.6
    k = smooth((local - shot) / 0.9)
    # keeper dives late to his left; ball goes under his hands
    dive = ease((local - shot - 0.15) / 0.6)
    kc = Image.new('RGBA', (900, 1500), (0, 0, 0, 0))
    expr = 'shock' if dive > 0.3 else 'worried'
    person(kc, 450, 360, 120, kit='keeper', expr=expr, pose='hug' if dive > 0.1 else 'down', gloves=True, t=t)
    kc = kc.rotate(-62 * dive, resample=Image.BICUBIC, expand=True)
    kx = SW / 2 + 260 * dive; ky = 1180 + 120 * dive
    im.alpha_composite(kc, (int(kx - kc.width / 2), int(ky - kc.height / 2 + 300)))
    # ball path
    if local >= shot - 0.05:
        p0, p1 = (SW / 2 - 120, SH + 120), (SW / 2 + 330, 1660)
        bx, by = p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k
        r = 120 - 70 * k
        for j in range(1, 5):
            kk = max(0, k - j * 0.05)
            tx, ty = p0[0] + (p1[0] - p0[0]) * kk, p0[1] + (p1[1] - p0[1]) * kk
            circ(d, tx, ty, r * (1 + 0.1 * j), (255, 255, 255, 60), 0)
        circ(d, bx, by, r, (250, 250, 250), 6)
        d.polygon([(bx - r * 0.3, by - r * 0.35), (bx + r * 0.3, by - r * 0.35), (bx + r * 0.45, by + r * 0.1),
                   (bx, by + r * 0.45), (bx - r * 0.45, by + r * 0.1)], fill=INK)
    if k >= 1:
        g = local - shot - 0.9
        f = ImageFont.truetype(B.FONT_BLACK, int(260 + 60 * ease(g / 0.3)))
        a = int(255 * (1 - smooth((g - 1.4) / 0.5)))
        if a > 0:
            lay = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
            ImageDraw.Draw(lay).text((SW / 2, 620), 'GOL', font=f, fill=(255, 255, 255, a), anchor='mm', stroke_width=14, stroke_fill=(200, 30, 40, a))
            im.alpha_composite(lay)
    return im

def scoreboard(t, local, seg):
    im = B.bg_stadium(t).filter(ImageFilter.GaussianBlur(6)).convert('RGBA')
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 140, 480, SW - 140, 1280
    d.rounded_rectangle((x0, y0, x1, y1), radius=40, fill=(10, 12, 18), outline=(70, 74, 90), width=14)
    for y in range(y0 + 20, y1, 10): d.line([(x0 + 20, y), (x1 - 20, y)], fill=(16, 18, 26), width=2)
    score = '0 - 1' if local < pg(seg, 1) + 0.15 else '0 - 2'
    flash = local >= pg(seg, 1) + 0.15 and int((local - pg(seg, 1)) * 6) % 2 == 0 and local - pg(seg, 1) < 1.5
    f = ImageFont.truetype(B.FONT_BLACK, 300)
    d.text((SW / 2, 900), score, font=f, fill=(255, 80, 70) if flash else (255, 210, 60), anchor='mm')
    f2 = ImageFont.truetype(B.FONT_BLACK, 90)
    d.text((SW / 2, 610), "38'", font=f2, fill=(230, 230, 240), anchor='mm')
    d.text((x0 + 210, 1170), 'EV', font=ImageFont.truetype(B.FONT_BOLD, 70), fill=(220, 220, 230), anchor='mm')
    d.text((x1 - 210, 1170), 'DEP', font=ImageFont.truetype(B.FONT_BOLD, 70), fill=(220, 220, 230), anchor='mm')
    return im

def face_scene(t, expr, bgk):
    base = (B.bg_stadium(t) if bgk == 'stadium' else B.bg_locker()).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    person(base, SW / 2, 900, 430, kit='bjk', expr=expr, armband=True, legs=False, blink=B.is_blink(t, 1))
    if expr == 'worried':
        d = ImageDraw.Draw(base); y = 620 + (t * 120) % 300
        d.polygon([(SW / 2 + 330, y - 40), (SW / 2 + 305, y + 20), (SW / 2 + 355, y + 20)], fill=(180, 220, 255))
        circ(d, SW / 2 + 330, y + 22, 27, (180, 220, 255), 4)
    return base

def halftime(t, local, seg):
    im = B.cached('locker', B.bg_locker)
    d = ImageDraw.Draw(im)
    x, y, R = SW / 2 + 40, 1260, 210
    shake = 6 * math.sin(t * 22) if local > pg(seg, 1) else 0
    # legs bent forward while sitting on the bench
    for s in (-1, 1):
        capsule(d, (x + s * 0.45 * R, y + 3.8 * R), (x + s * 0.7 * R, y + 4.6 * R), 0.34 * R, (30, 120, 66), 6)
        capsule(d, (x + s * 0.7 * R, y + 4.6 * R), (x + s * 0.75 * R, y + 5.6 * R), 0.3 * R, (30, 120, 66), 6)
        d.ellipse((x + s * 0.75 * R - 0.34 * R, y + 5.5 * R, x + s * 0.75 * R + 0.34 * R, y + 5.78 * R), fill=INK)
    B.poly(d, [(x - 0.92 * R, y + 3.5 * R), (x + 0.92 * R, y + 3.5 * R), (x + 1.0 * R, y + 4.3 * R), (x - 1.0 * R, y + 4.3 * R)], (30, 120, 66), 6)
    person(im, x + shake, y + 0.12 * R, R, kit='keeper', expr='sad', pose='face', gloves=True, legs=False)
    d = ImageDraw.Draw(im)
    for j in range(3):  # tears dropping from under the gloves
        ph = (local * 0.9 + j * 0.33) % 1.0
        for s_ in (-1, 1):
            tx, ty = x + shake + s_ * 0.45 * R, y + 0.45 * R + ph * 1.2 * R
            d.ellipse((tx - 12, ty - 18, tx + 12, ty + 18), fill=(150, 200, 255))
    return im

def msg_scene(t, local, seg):
    im = B.vgrad((SW, SH), (40, 34, 30), (18, 16, 14)).convert('RGBA')
    d = ImageDraw.Draw(im)
    for k in range(7): circ(d, 200 + k * 190, 500 + (k % 3) * 400, 160, (66 + k * 3, 54, 44), 0)
    im = im.filter(ImageFilter.GaussianBlur(40)).convert('RGBA'); d = ImageDraw.Draw(im)
    capsule(d, (SW / 2 - 560, SH + 120), (SW / 2 - 330, 1700), 300, (240, 240, 240), 8)       # striped sleeve
    for k in range(3): d.line([(SW / 2 - 560 + k * 60 - 60, SH), (SW / 2 - 380 + k * 60 - 60, 1750)], fill=INK, width=40)
    px, py, pw, ph = SW / 2 - 400, 360, 800, 1560
    d.rounded_rectangle((px, py, px + pw, py + ph), radius=80, fill=(20, 20, 24), outline=INK, width=10)
    d.rounded_rectangle((px + 26, py + 26, px + pw - 26, py + ph - 26), radius=60, fill=(14, 16, 22))
    d.rectangle((px + 26, py + 60, px + pw - 26, py + 200), fill=(30, 34, 44))
    circ(d, px + 110, py + 130, 44, (90, 96, 120), 0)
    d.text((px + 110, py + 130), '?', font=ImageFont.truetype(B.FONT_BLACK, 56), fill=(230, 230, 240), anchor='mm')
    d.text((px + 180, py + 110), 'Bilinmeyen Numara', font=ImageFont.truetype(B.FONT_BOLD, 38), fill=(240, 240, 245), anchor='lm')
    d.text((px + 180, py + 158), 'çevrimiçi', font=ImageFont.truetype(B.FONT_BOLD, 28), fill=(120, 200, 130), anchor='lm')
    fb = ImageFont.truetype(B.FONT_BOLD, 52)
    y = py + 250
    def bubble(y, lines, a):
        if a <= 0: return y
        w = max(d.textlength(l, font=fb) for l in lines) + 80; h = 72 * len(lines) + 44
        off = (1 - ease(a)) * 60
        d.rounded_rectangle((px + 60, y + off, px + 60 + w, y + h + off), radius=34, fill=(46, 50, 62))
        for i, l in enumerate(lines): d.text((px + 100, y + 30 + i * 72 + off), l, font=fb, fill=(245, 245, 250))
        return y + h + 30
    t1, t2, t3 = 0.8, pg(seg, 1) + 0.1, pg(seg, 2) + 0.1
    # photo bubble: grainy shot of the corridor with you in it
    a = ease((local - t1) / 0.3)
    if a > 0:
        off = (1 - a) * 60
        bx0, by0 = px + 60, y + off
        d.rounded_rectangle((bx0, by0, bx0 + 420, by0 + 330), radius=30, fill=(46, 50, 62))
        ph_ = Image.new('RGB', (380, 290), (60, 54, 48)); pd = ImageDraw.Draw(ph_)
        pd.polygon([(0, 0), (380, 0), (230, 120), (150, 120)], fill=(80, 72, 64))
        pd.polygon([(0, 290), (380, 290), (230, 170), (150, 170)], fill=(96, 84, 72))
        pd.rectangle((150, 120, 230, 170), fill=(30, 26, 24))
        circ(pd, 120, 120, 26, (210, 210, 210), 3); pd.rectangle((92, 146, 148, 230), fill=(230, 230, 230))
        for k in range(4): pd.rectangle((96 + k * 14, 146, 102 + k * 14, 230), fill=(30, 30, 30))
        pd.ellipse((70, 60, 175, 260), outline=(230, 40, 40), width=6)
        ph_ = ph_.filter(ImageFilter.GaussianBlur(1.5))
        n = (np.random.default_rng(3).normal(0, 14, (290, 380, 1))).astype(np.int16)
        ph_ = Image.fromarray(np.clip(np.asarray(ph_).astype(np.int16) + n, 0, 255).astype(np.uint8))
        im.paste(ph_, (int(bx0 + 20), int(by0 + 20)))
        d.text((bx0 + 400, by0 + 300), '20:52', font=ImageFont.truetype(B.FONT_BOLD, 24), fill=(200, 200, 210), anchor='rm')
        y += 360
    y = bubble(y, ['Koridorda seni de', 'gördük.'], (local - t2) / 0.3)
    y = bubble(y, ['Konuşursan,', 'sen de batarsın.'], (local - t3) / 0.3)
    if local < t1 or (pg(seg, 1) - 0.6 < local < t2) or (pg(seg, 2) - 0.6 < local < t3):
        for k in range(3):
            circ(d, px + 110 + k * 46, y + 50 - 12 * max(0, math.sin(t * 8 - k)), 14, (150, 150, 160), 0)
    return im

def coach_team(t, local, seg):
    im = B.cached('locker', B.bg_locker)
    if local < pg(seg, 1):
        person(im, 520, 760, 230, kit='coach', expr='angry', pose='point', hair=(180, 180, 185), hair_style='bald', t=t)
        person(im, 1150, 1000, 170, kit='keeper', expr='sad', gloves=True, look=-0.6)
        return im
    turn = ease((local - pg(seg, 1)) / 0.5)
    hairs = [(40, 30, 24), (90, 60, 40), (20, 20, 22), (150, 110, 60), (60, 44, 30)]
    row = [(200, 980, 170), (1240, 980, 170), (470, 860, 200), (970, 860, 200), (720, 780, 230)]
    for i, (x, y, R) in enumerate(row):
        side = -1 if x > SW / 2 else 1
        person(im, x, y, R, kit='keeper' if i == 4 else 'bjk', expr='neutral' if i != 4 else 'sad',
               hair=hairs[i], gloves=i == 4, look=side * (1 - turn) * -1.0, blink=B.is_blink(t, i))
    return im

def end_card2(t):
    im = B.bg_stadium(t).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
    im.alpha_composite(Image.new('RGBA', (SW, SH), (8, 8, 12, 190)))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(B.FONT_BLACK, 118); k = ease(t / 0.4)
    d.text((SW / 2, 470 - 60 * (1 - k)), 'SEN OLSAN', font=f, fill=(255, 255, 255), anchor='mm')
    d.text((SW / 2, 600 - 60 * (1 - k)), 'NE YAPARDIN?', font=f, fill=LIME, anchor='mm')
    for i, (cx, col, title, sub) in enumerate(((SW / 2 - 330, (230, 50, 60), ['GERÇEĞİ', 'SÖYLE'], 'hocaya her şeyi anlat'),
                                               (SW / 2 + 330, (245, 200, 40), ['EMRE’Yİ', 'KORU'], 'sırrı sakla'))):
        kk = ease((t - 0.3 - i * 0.2) / 0.4)
        if kk <= 0: continue
        pulse = 1 + 0.03 * math.sin(t * 5 + i * 3)
        w2, h2 = 280 * kk * pulse, 340 * kk * pulse; cy = 1250
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), radius=40, fill=(30, 22, 26), outline=col, width=12)
        if kk > 0.6:
            if i == 0:
                d.rounded_rectangle((cx - 110, cy - 270, cx + 110, cy - 110), radius=34, fill=(240, 240, 240), outline=INK, width=6)
                d.polygon([(cx - 55, cy - 112), (cx - 18, cy - 112), (cx - 75, cy - 64)], fill=(240, 240, 240))
                d.text((cx, cy - 190), '!', font=ImageFont.truetype(B.FONT_BLACK, 130), fill=(230, 40, 50), anchor='mm')
            else:
                B.hand(d, (cx - 60, cy - 190), 380, gloves=True); B.hand(d, (cx + 60, cy - 190), 380, gloves=True)
            ft = ImageFont.truetype(B.FONT_BLACK, 92)
            d.text((cx, cy + 10), title[0], font=ft, fill=col, anchor='mm')
            d.text((cx, cy + 110), title[1], font=ft, fill=col, anchor='mm')
            d.text((cx, cy + 230), sub, font=ImageFont.truetype(B.FONT_BOLD, 42), fill=(235, 235, 235), anchor='mm')
    kv = ease((t - 0.7) / 0.3)
    if kv > 0:
        circ(d, SW / 2, 1250, 80 * kv, (245, 245, 245), 8)
        d.text((SW / 2, 1250), 'VS', font=ImageFont.truetype(B.FONT_BLACK, int(70 * kv) + 1), fill=INK, anchor='mm')
    kb = ease((t - 1.1) / 0.4)
    if kb > 0:
        d.text((SW / 2, 1790), 'YORUMLARA YAZ', font=ImageFont.truetype(B.FONT_BLACK, 86), fill=(255, 255, 255), anchor='mm')
        d.text((SW / 2, 1895), 'en çok seçilen cevapla 3. bölüm gelecek', font=ImageFont.truetype(B.FONT_BOLD, 46), fill=(200, 200, 205), anchor='mm')
    return im

def draw_scene(seg, t, local):
    sid = seg['sc']['id']
    if sid == 'tunnel2': return B.bg_tunnel(t)
    if sid == 'stadium2': return B.bg_stadium(t)
    if sid == 'goal1': return goal_scene(t, local, seg)
    if sid == 'facesad': return face_scene(t, 'sad', 'stadium')
    if sid == 'goal2': return scoreboard(t, local, seg)
    if sid == 'halftime': return halftime(t, local, seg)
    if sid == 'msg': return msg_scene(t, local, seg)
    if sid == 'coach2': return coach_team(t, local, seg)
    if sid == 'facefinal': return face_scene(t, 'worried', 'locker')
    if sid == 'end': return end_card2(local)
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
