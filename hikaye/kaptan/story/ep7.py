"""Bölüm 7 - 'Sırrı Sakladın'. Reuses story.py / ep2-ep6 helpers.
usage: python3 ep7.py OUTDIR [--frames a b ...] [--timeline]"""
import sys, os, math, json, random
_argv = sys.argv[:]
sys.argv = [sys.argv[0], '/dev/null']
import story as B
import ep2 as E2
import ep3 as E3
import ep4 as E4
import ep5 as E5
import ep6 as E6
sys.argv = _argv
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

SW, SH, INK, SKIN, LIME = B.SW, B.SH, B.INK, B.SKIN, B.LIME
ease, smooth, circ, capsule, person = B.ease, B.smooth, B.circ, B.capsule, B.person
pg, kw, font = E2.pg, E3.kw, E3.font
SCENES = [
    dict(id='reply', hud=('23:53', 'CUMARTESİ'), label='BÖLÜM 7 • KÜME MAÇI', cam=(1.06, 1.0, 0.5, 0.45),
         pages=['SIRRI *SAKLAMAYA* / KARAR VERDİN', 'MÜFETTİŞE YAZDIN: / “HAYIR, *BİLMİYORDUM*”']),
    dict(id='kick', hud=('19:00', 'PAZAR'), label=None, cam=(1.0, 1.12, 0.5, 0.45),
         pages=['PAZAR AKŞAMI / *KÜME* MAÇI', 'KALEDE *EMRE* YOKTU', 'YERİNE *18* YAŞINDA / BİR ÇOCUK ÇIKTI']),
    dict(id='goal7', hud=('20:52', 'PAZAR'), label=None, cam=(1.0, 1.06, 0.5, 0.42),
         pages=['*90* DAKİKA BOYUNCA / SKOR DEĞİŞMEDİ', '90+3’ GOLÜ / *SEN* ATTIN', 'TAKIM LİGDE *KALDI*']),
    dict(id='celeb', hud=('21:10', 'PAZAR'), label=None, cam=(1.0, 1.12, 0.5, 0.38),
         pages=['HERKES SENİ / *OMUZLARDA* TAŞIDI', 'AMA SEN / *SEVİNEMEDİN*']),
    dict(id='call7', hud=('00:12', 'PAZARTESİ'), label=None, cam=(1.06, 1.0, 0.5, 0.45),
         pages=['GECE YARISI / TELEFONUN ÇALDI / ARAYAN *EMRE*']),
    dict(id='emre7', hud=('00:13', 'PAZARTESİ'), label=None, cam=(1.0, 1.15, 0.5, 0.36),
         pages=['“ABİ, MÜFETTİŞ / BENİ YARIN *ÇAĞIRDI*', 'SENİN BİLİP / BİLMEDİĞİNİ *SORACAK*',
                'YALAN SÖYLERSEM / CEZAM *2 SEZONA* ÇIKAR', 'NE DERSEN / ONU *YAPACAĞIM* ABİ”']),
    dict(id='face7', hud=('YARIN', 'İFADE'), label=None, cam=(1.0, 1.25, 0.5, 0.36),
         pages=['DOĞRUYU SÖYLE / DERSEN SEN DE / *CEZA* ALIRSIN', 'ATTIĞIN GOL DE / *TARTIŞILIR*',
                'BENİ KORU DERSEN / EMRE *2 SEZON* / OYNAYAMAZ', 'VE EMRE SENİN İÇİN / *YALAN* SÖYLEMİŞ OLUR']),
    dict(id='end', hud=None, label=None, cam=(1.0, 1.0, 0.5, 0.5), pages=[], dur=6.5),
]
B.SCENES = SCENES
GAP_AFTER = {('reply', 0): 0.4, ('reply', 1): 0.8, ('kick', 0): 0.4, ('kick', 2): 0.6, ('goal7', 0): 0.5,
             ('goal7', 1): 0.9, ('goal7', 2): 0.6, ('celeb', 1): 0.8, ('call7', 0): 0.6, ('emre7', 2): 0.4,
             ('emre7', 3): 0.9, ('face7', 1): 0.5, ('face7', 3): 0.9}
E2.VO.clear(); E2.END_VO = None
E2.GAP_AFTER.clear(); E2.GAP_AFTER.update(GAP_AFTER)
E2.SCENES[:] = SCENES
if os.path.exists('vo7/cues.json'):
    raw = json.load(open('vo7/cues.json'))
    E2.VO.update({(k.split('|')[0], int(k.split('|')[1])): [tuple(s) for s in v] for k, v in raw['pages'].items()})
    E2.END_VO = [tuple(s) for s in raw['end']]
B.TL, B.TOTAL = E2.build()
B.NF = int(B.TOTAL * B.FPS)

building, phone_ui, bubble = E5.building, E5.phone_ui, E5.bubble

def hand_phone(im):
    d = ImageDraw.Draw(im)
    capsule(d, (SW / 2 - 560, SH + 120), (SW / 2 - 330, 1700), 300, (240, 240, 240), 8)
    for k in range(3): d.line([(SW / 2 - 560 + k * 60 - 60, SH), (SW / 2 - 380 + k * 60 - 60, 1750)], fill=INK, width=40)

# ------------------------------------------------------------------ scenes
def reply(t, local, seg):
    im = E3.blurry_room((70, 70, 96), (26, 26, 40)); hand_phone(im)
    px, py, pw, ph = SW / 2 - 400, 340, 800, 1520
    d = phone_ui(im, px, py, pw, ph, title='Müfettiş')
    y = bubble(d, px + 50, py + 260, ['Derbi günü', 'şikeyi biliyor', 'muydun?'], 1, fill=(30, 70, 140))
    a = ease((local - kw(seg, 1) + 0.9) / 0.3)
    if local < pg(seg, 1) + 0.3 or a <= 0:      # typing field
        txt = 'Hayır, bilmiyordum.'[:max(0, int((local - pg(seg, 1) + 0.6) * 12))]
        d.rounded_rectangle((px + 50, py + ph - 200, px + pw - 50, py + ph - 100), radius=40, fill=(40, 44, 56))
        d.text((px + 90, py + ph - 150), txt + ('|' if int(t * 3) % 2 == 0 else ''), font=font(44, 'bold'), fill=(235, 235, 240), anchor='lm')
    if a > 0:
        fb = font(54, 'bold'); w = d.textlength('Hayır, bilmiyordum.', font=fb) + 80
        off = (1 - a) * 60
        x1 = px + pw - 50
        d.rounded_rectangle((x1 - w, y + off, x1, y + 120 + off), radius=34, fill=(40, 130, 80))
        d.text((x1 - w + 40, y + 32 + off), 'Hayır, bilmiyordum.', font=fb, fill=(255, 255, 255))
        if local > kw(seg, 1) + 0.3: d.text((x1 - 20, y + 160), '✓✓ okundu', font=font(32, 'bold'), fill=(120, 190, 255), anchor='rm')
    return im

def kick(t, local, seg):
    im = B.bg_stadium(t)
    if local < pg(seg, 1):
        person(im, SW / 2, 1000, 230, kit='bjk', armband=True, expr='worried', pose='armband', legs=True, blink=B.is_blink(t, 1))
        return im
    E3.goal_frame(im); d = ImageDraw.Draw(im)
    if local < pg(seg, 2):
        a = ease((local - kw(seg, 1) + 0.2) / 0.3)
        if a > 0: d.text((SW / 2, 1420), '?', font=font(320 * a + 1), fill=(255, 255, 255), anchor='mm', stroke_width=12, stroke_fill=INK)
        return im
    sh = 6 * math.sin(t * 40)
    person(im, SW / 2 + sh, 1230, 85, kit='keeper', gloves=True, expr='worried', hair=(200, 160, 80), pose='hug', t=t)
    return im

def goal7(t, local, seg):
    if local < pg(seg, 1):
        return E3.scoreboard(t, local, "90'", '0 - 0', '0 - 0', 99)
    if local >= pg(seg, 2):
        return E3.scoreboard(t, local - pg(seg, 2), "90+3'", '0 - 0', '1 - 0', 0.0)
    im = B.bg_stadium(t); d = ImageDraw.Draw(im)
    hit = kw(seg, 1) - 0.1
    jump = math.sin(min(max((local - hit + 0.55) / 1.1, 0), 1) * math.pi)
    px, py, R = SW / 2 - 60, 1150 - 320 * jump, 170
    person(im, px, py, R, kit='bjk', expr='happy' if local > hit + 0.5 else 'angry', pose='hug' if jump > 0.2 else 'down', armband=True, t=0)
    hx, hy = px, py - 0.9 * R
    if local < hit:
        k = smooth((local - hit + 1.0) / 1.0); p0 = (-120, 300)
        bx = p0[0] + (hx - p0[0]) * k; by = p0[1] + (hy - p0[1]) * k - 260 * math.sin(k * math.pi)
        if k > 0: E3.ball(d, bx, by, 70)
    else:
        k = smooth((local - hit) / 0.5)
        bx, by = hx + (SW + 200 - hx) * k, hy + (520 - hy) * k
        E3.ball(d, bx, by, 70)
        E3.big_text(im, 'GOL', 560, local - hit - 0.45, stroke=(20, 20, 24))
    return im

def celeb(t, local, seg):
    if local < pg(seg, 1):
        im = B.cached('locker', B.bg_locker).copy()
        for i, x in enumerate((200, 1240)):
            hop = abs(math.sin(t * 7 + i * 1.3)) * 50
            person(im, x, 1000 - hop, 130, kit='bjk', expr='happy', pose='hug', hair=[(40, 30, 24), (20, 20, 22)][i], t=t + i)
        hop = abs(math.sin(t * 5)) * 60
        person(im, SW / 2, 620 - hop, 150, kit='bjk', expr='smile', pose='hug', armband=True, legs=False, t=t)
        for i, x in enumerate((SW / 2 - 200, SW / 2 + 200)):   # teammates lifting you
            person(im, x, 1150, 140, kit='bjk', expr='happy', pose='hug', hair=[(90, 60, 40), (150, 110, 60)][i], t=t + 2 + i)
        E3.confetti(im, local, 120)
        return im
    im = B.cached('locker', B.bg_locker).filter(ImageFilter.GaussianBlur(16)).convert('RGBA')
    im.alpha_composite(Image.new('RGBA', (SW, SH), (20, 24, 40, 110)))
    E3.confetti(im, local * 0.3, 40)
    person(im, SW / 2, 900, 430, kit='bjk', expr='sad', armband=True, legs=False, blink=B.is_blink(t, 1))
    return im

def call7(t, local, seg):
    im = E3.blurry_room((40, 40, 60), (14, 14, 24)); hand_phone(im)
    px, py, pw, ph = SW / 2 - 400, 340, 800, 1520
    d = E3.phone_screen(im, px, py, pw, ph)
    ring = 1 + 0.06 * abs(math.sin(t * 6))
    circ(d, SW / 2, py + 420, 150 * ring, (46, 160, 92), 8)
    B.head(d, SW / 2, py + 410, 100, 'worried')
    d.text((SW / 2, py + 680), 'Emre', font=font(90), fill=(255, 255, 255), anchor='mm')
    d.text((SW / 2, py + 770), 'arıyor...', font=font(44, 'bold'), fill=(170, 170, 185), anchor='mm')
    for cx, col in ((SW / 2 - 200, (220, 50, 50)), (SW / 2 + 200, (50, 190, 90))):
        circ(d, cx, py + ph - 260, 80 + 6 * math.sin(t * 6), col, 6)
    if int(t * 6) % 2 == 0:
        im = im.transform(im.size, Image.AFFINE, (1, 0, 6 * math.sin(t * 90), 0, 1, 0))
    return im

def emre7(t, local, seg):
    im = E3.blurry_room((40, 40, 60), (14, 14, 24))
    final = local >= pg(seg, 3)
    if final:
        g = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((-300, 200, SW + 300, 1900), fill=(255, 210, 140, 45))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(90)))
    expr = 'worried' if local < pg(seg, 2) else ('sad' if not final else 'neutral')
    person(im, SW / 2, 900, 400, kit='keeper', gloves=False, pose='phone', expr=expr, legs=False, t=t, blink=B.is_blink(t, 3))
    if pg(seg, 2) <= local < pg(seg, 3):
        d = ImageDraw.Draw(im); a = ease((local - kw(seg, 2) + 0.2) / 0.3)
        if a > 0:
            d.rounded_rectangle((120, 380 - 30 * (1 - a), 520, 560 - 30 * (1 - a)), radius=24, fill=(200, 40, 50), outline=INK, width=8)
            d.text((320, 470 - 30 * (1 - a)), '2 SEZON', font=font(64), fill=(255, 255, 255), anchor='mm')
    return im

def face7(t, local, seg):
    im = B.cached('locker', B.bg_locker).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    tell = local < pg(seg, 2)
    im.alpha_composite(Image.new('RGBA', (SW, SH), (60, 110, 230, 80) if tell else (46, 140, 80, 90)))
    person(im, SW / 2, 900, 430, kit='bjk', expr='worried', armband=True, legs=False, blink=B.is_blink(t, 1))
    d = ImageDraw.Draw(im); yy = 620 + (t * 120) % 300
    d.polygon([(SW / 2 + 330, yy - 40), (SW / 2 + 305, yy + 20), (SW / 2 + 355, yy + 20)], fill=(180, 220, 255))
    circ(d, SW / 2 + 330, yy + 22, 27, (180, 220, 255), 4)
    side = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); sd = ImageDraw.Draw(side)
    if tell: sd.ellipse((-500, 300, 400, 1700), fill=(80, 140, 255, 100))
    else: sd.ellipse((SW - 400, 300, SW + 500, 1700), fill=(60, 220, 120, 100))
    im.alpha_composite(side.filter(ImageFilter.GaussianBlur(80)))
    return im

def end_card7(t):
    im = B.bg_stadium(t).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
    im.alpha_composite(Image.new('RGBA', (SW, SH), (8, 8, 12, 190)))
    d = ImageDraw.Draw(im)
    f = font(118); k = ease(t / 0.4)
    d.text((SW / 2, 470 - 60 * (1 - k)), 'SEN OLSAN', font=f, fill=(255, 255, 255), anchor='mm')
    d.text((SW / 2, 600 - 60 * (1 - k)), 'NE YAPARDIN?', font=f, fill=LIME, anchor='mm')
    for i, (cx, col, title, sub) in enumerate(((SW / 2 - 330, (90, 180, 255), ['DOĞRUYU', 'SÖYLE'], 'sen de ceza al'),
                                               (SW / 2 + 330, (70, 220, 120), ['BENİ', 'KORU'], 'Emre 2 sezon yanar'))):
        kk = ease((t - 0.3 - i * 0.2) / 0.4)
        if kk <= 0: continue
        pulse = 1 + 0.03 * math.sin(t * 5 + i * 3)
        w2, h2 = 280 * kk * pulse, 340 * kk * pulse; cy = 1250
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), radius=40, fill=(24, 24, 30), outline=col, width=12)
        if kk > 0.6:
            if i == 0:   # scales
                d.line([(cx, cy - 290), (cx, cy - 110)], fill=col, width=14)
                d.line([(cx - 120, cy - 250), (cx + 120, cy - 250)], fill=col, width=14)
                for s in (-1, 1): d.chord((cx + s * 120 - 60, cy - 220, cx + s * 120 + 60, cy - 140), 0, 180, fill=col)
                d.rectangle((cx - 70, cy - 120, cx + 70, cy - 100), fill=col)
            else:        # shield
                d.polygon([(cx - 110, cy - 290), (cx + 110, cy - 290), (cx + 100, cy - 190), (cx, cy - 100), (cx - 100, cy - 190)], fill=col, outline=INK)
                d.text((cx, cy - 210), 'C', font=font(90), fill=(24, 24, 30), anchor='mm')
            ft = font(88)
            d.text((cx, cy + 10), title[0], font=ft, fill=col, anchor='mm')
            d.text((cx, cy + 110), title[1], font=ft, fill=col, anchor='mm')
            d.text((cx, cy + 230), sub, font=font(40, 'bold'), fill=(235, 235, 235), anchor='mm')
    kv = ease((t - 0.7) / 0.3)
    if kv > 0:
        circ(d, SW / 2, 1250, 80 * kv, (245, 245, 245), 8)
        d.text((SW / 2, 1250), 'VS', font=font(70 * kv + 1), fill=INK, anchor='mm')
    if ease((t - 1.1) / 0.4) > 0:
        d.text((SW / 2, 1790), 'YORUMLARA YAZ', font=font(86), fill=(255, 255, 255), anchor='mm')
        d.text((SW / 2, 1895), 'en çok seçilen cevapla 8. bölüm gelecek', font=font(46, 'bold'), fill=(200, 200, 205), anchor='mm')
    return im

def draw_scene(seg, t, local):
    sid = seg['sc']['id']
    if sid == 'end': return end_card7(local)
    return {'reply': reply, 'kick': kick, 'goal7': goal7, 'celeb': celeb, 'call7': call7,
            'emre7': emre7, 'face7': face7}[sid](t, local, seg)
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
