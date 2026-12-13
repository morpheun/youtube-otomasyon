"""Bölüm 8 - 'Beni Koru Dedin'. Reuses story.py / ep2-ep7 helpers.
usage: python3 ep8.py OUTDIR [--frames a b ...] [--timeline]"""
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
    dict(id='ifade', hud=('10:00', 'PAZARTESİ'), label='BÖLÜM 8 • İFADE', cam=(1.12, 1.22, 0.5, 0.45),
         pages=['EMRE’YE / “BENİ *KORU*” DEDİN', 'ERTESİ SABAH / EMRE *İFADE* VERDİ', 'SEN DE SOKAĞIN / *KARŞISINDAN* İZLEDİN']),
    dict(id='statement', hud=('10:20', 'PAZARTESİ'), label=None, cam=(1.1, 1.0, 0.5, 0.42),
         pages=['“KAPTAN ŞİKEYİ / *BİLİYOR* MUYDU?”', '“KAPTAN HİÇBİR ŞEY / *BİLMİYORDU*”', 'EMRE SENİN İÇİN / *YALAN* SÖYLEDİ']),
    dict(id='verdict', hud=('11:30', 'PAZARTESİ'), label=None, cam=(1.0, 1.12, 0.5, 0.4),
         pages=['CEZASI / *2 SEZONA* ÇIKTI', '“DERBİDE SEN / BENİ *KORUDUN*', 'ŞİMDİ *ÖDEŞTİK* ABİ”']),
    dict(id='cctv', hud=('20:15', 'PAZARTESİ'), label=None, cam=(1.06, 1.0, 0.5, 0.42),
         pages=['AKŞAM MÜFETTİŞTEN / BİR *FOTOĞRAF* GELDİ', 'KORİDOR KAMERASI. / DERBİ GÜNÜ. *SEN*.']),
    dict(id='msg8', hud=('20:16', 'PAZARTESİ'), label=None, cam=(1.06, 1.0, 0.5, 0.45),
         pages=['“EMRE YALAN SÖYLEDİYSE / *ÖMÜR BOYU* MEN”', '“KENDİN GELİRSEN / EMRE’YE *YARDIMI* OLUR”',
                '“YARIN SABAH *9’DA* / BEKLİYORUM”']),
    dict(id='face8', hud=('YARIN', '09:00'), label=None, cam=(1.0, 1.25, 0.5, 0.36),
         pages=['İTİRAF EDERSEN / *KAPTANLIĞIN* BİTER', 'AMA EMRE ÖMÜR BOYU / MEN *YEMEZ*',
                'İNKÂR EDERSEN / KAMERADA *SES* YOK', 'AMA EMRE’NİN KADERİ / *ŞANSA* KALIR']),
    dict(id='end', hud=None, label=None, cam=(1.0, 1.0, 0.5, 0.5), pages=[], dur=6.5),
]
B.SCENES = SCENES
GAP_AFTER = {('ifade', 0): 0.5, ('ifade', 2): 0.5, ('statement', 0): 0.4, ('statement', 1): 0.5, ('statement', 2): 0.8, ('verdict', 0): 0.7,
             ('verdict', 2): 0.9, ('cctv', 0): 0.4, ('cctv', 1): 0.8, ('msg8', 0): 0.4, ('msg8', 2): 1.0,
             ('face8', 1): 0.5, ('face8', 3): 0.9}
E2.VO.clear(); E2.END_VO = None
E2.GAP_AFTER.clear(); E2.GAP_AFTER.update(GAP_AFTER)
E2.SCENES[:] = SCENES
if os.path.exists('vo8/cues.json'):
    raw = json.load(open('vo8/cues.json'))
    E2.VO.update({(k.split('|')[0], int(k.split('|')[1])): [tuple(s) for s in v] for k, v in raw['pages'].items()})
    E2.END_VO = [tuple(s) for s in raw['end']]
B.TL, B.TOTAL = E2.build()
B.NF = int(B.TOTAL * B.FPS)

building, phone_ui, bubble = E5.building, E5.phone_ui, E5.bubble

def hand_phone(im):
    d = ImageDraw.Draw(im)
    capsule(d, (SW / 2 - 560, SH + 120), (SW / 2 - 330, 1700), 300, (240, 240, 240), 8)
    for k in range(3): d.line([(SW / 2 - 560 + k * 60 - 60, SH), (SW / 2 - 380 + k * 60 - 60, 1750)], fill=INK, width=40)

def cctv_frame(w, h, t):
    """grainy grey corridor still with you in it"""
    im = B.cached('corr', B.bg_corridor).convert('RGBA').copy()
    person(im, 1080, 820, 260, kit='bjk', expr='shock', look=-0.9, legs=False)
    person(im, 380, 1000, 160, kit='keeper', gloves=False, pose='phone', expr='worried')
    g = np.asarray(im.convert('L').resize((w, h))).astype(float)
    g = g * 0.8 + np.random.default_rng(int(t * 8)).normal(0, 14, g.shape)
    g[::4] *= 0.75
    fr = Image.fromarray(g.clip(0, 255).astype(np.uint8)).convert('RGBA')
    d = ImageDraw.Draw(fr)
    d.text((20, 16), 'KAMERA 3 • KORİDOR', font=font(int(h * 0.06), 'bold'), fill=(255, 255, 255))
    d.text((w - 20, h - 16), 'DERBİ GÜNÜ 19:42', font=font(int(h * 0.06), 'bold'), fill=(255, 255, 255), anchor='rb')
    if int(t * 2) % 2 == 0: circ(d, w - 40, 40, 14, (230, 40, 40), 0)
    return fr

# ------------------------------------------------------------------ scenes
def ifade(t, local, seg):
    im = B.cached('fed', building).copy()
    k = ease(local / 4.0)
    ex, ey, R = SW / 2 + 40, 1080 - 140 * k, 140 - 30 * k
    person(im, ex, ey, R, kit='keeper', gloves=False, expr='neutral', blink=B.is_blink(t, 3))
    # you, from behind a column on the left
    person(im, 210, 1500, 190, kit='bjk', armband=True, expr='worried', look=0.9, legs=False, blink=B.is_blink(t, 1))
    return im

def statement(t, local, seg):
    im = B.cached('office', E6.office).copy()
    E6.inspector(im, 980, 1000, 270, expr='neutral', t=t, pose='point' if local < pg(seg, 1) else 'down')
    person(im, 330, 1080, 250, kit='keeper', gloves=False, expr='worried' if local < pg(seg, 2) else 'sad', legs=False, look=0.9, blink=B.is_blink(t, 3))
    d = E6.desk(im)
    d.rectangle((560, 1340, 900, 1470), fill=(250, 250, 245), outline=INK, width=6)
    d.text((730, 1375), 'İFADE TUTANAĞI', font=font(30, 'bold'), fill=INK, anchor='mm')
    n = int(max(0, local - 0.3) * 4)
    for k in range(min(n, 3)): d.line([(590, 1410 + k * 22), (870, 1410 + k * 22)], fill=(120, 120, 120), width=6)
    if local > pg(seg, 2):   # cold blue tint
        im.alpha_composite(Image.new('RGBA', (SW, SH), (40, 60, 140, int(70 * ease((local - pg(seg, 2)) / 0.5)))))
    return im

def verdict(t, local, seg):
    if local < pg(seg, 1):
        im = B.cached('office', E6.office).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
        d = ImageDraw.Draw(im)
        x0, y0, x1, y1 = 220, 380, SW - 220, 1450
        d.rectangle((x0, y0, x1, y1), fill=(250, 250, 245), outline=INK, width=10)
        d.text((SW / 2, y0 + 110), 'DİSİPLİN KURULU', font=font(64), fill=(30, 50, 110), anchor='mm')
        d.text((SW / 2, y0 + 210), 'KARAR', font=font(54, 'bold'), fill=INK, anchor='mm')
        for k in range(4): d.line([(x0 + 80, y0 + 320 + k * 50), (x1 - 80, y0 + 320 + k * 50)], fill=(170, 170, 170), width=8)
        d.text((SW / 2, y0 + 640), 'EMRE • KALECİ', font=font(60, 'bold'), fill=INK, anchor='mm')
        a = ease((local - kw(seg, 0) + 0.15) / 0.2)
        if a > 0:   # stamp
            s = 1 + 0.6 * (1 - a)
            lay = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            w2, h2 = 380 * s, 130 * s; cy = y0 + 860
            ld.rounded_rectangle((SW / 2 - w2, cy - h2, SW / 2 + w2, cy + h2), radius=20, outline=(200, 30, 40, int(230 * a)), width=int(16 * s))
            ld.text((SW / 2, cy), '2 SEZON MEN', font=font(110 * s), fill=(200, 30, 40, int(230 * a)), anchor='mm')
            im.alpha_composite(lay.rotate(-8, center=(SW / 2, cy)))
        return im
    im = B.cached('fed', building).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    if local > pg(seg, 2):
        g = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((-300, 200, SW + 300, 1900), fill=(255, 210, 140, 45))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(90)))
    person(im, SW / 2, 900, 400, kit='keeper', gloves=False, expr='sad' if local < pg(seg, 2) else 'smile', legs=False, blink=B.is_blink(t, 3))
    return im

def cctv(t, local, seg):
    im = E3.blurry_room((60, 60, 84), (22, 22, 34)); hand_phone(im)
    px, py, pw, ph = SW / 2 - 400, 340, 800, 1520
    d = phone_ui(im, px, py, pw, ph, title='Müfettiş')
    a = ease((local - kw(seg, 0) + 0.3) / 0.3)
    if a > 0:
        fw, fh = 700, 520
        fr = cctv_frame(fw, fh, t)
        if local > pg(seg, 1):   # zoom on you
            z = 1 + 0.6 * ease((local - pg(seg, 1)) / 1.2)
            cw, ch = fw / z, fh / z; cx, cy = fw * 0.72, fh * 0.42
            fr = fr.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((fw, fh))
        m = Image.new('L', (fw, fh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, fw, fh), radius=30, fill=255)
        im.paste(fr, (int(px + 50), int(py + 260 + (1 - a) * 60)), m)
    if 0 < local - kw(seg, 0) + 0.15 < 0.8:
        im = im.transform(im.size, Image.AFFINE, (1, 0, 12 * math.sin(local * 100), 0, 1, 0))
    return im

def msg8(t, local, seg):
    im = E3.blurry_room((60, 60, 84), (22, 22, 34)); hand_phone(im)
    px, py, pw, ph = SW / 2 - 400, 340, 800, 1520
    d = phone_ui(im, px, py, pw, ph, title='Müfettiş')
    fr = cctv_frame(280, 200, t)
    im.paste(fr, (int(px + 50), int(py + 220)))
    d = ImageDraw.Draw(im)
    y = py + 450
    msgs = [['Emre yalan söylediyse', 'ömür boyu men.'], ['Kendin gelirsen', "Emre'ye yardımı olur."], ["Yarın 9'da", 'bekliyorum.']]
    for i, lines in enumerate(msgs):
        a = ease((local - kw(seg, i) + 0.7) / 0.3) if i else 1
        y = bubble(d, px + 50, y, lines, a, fill=(30, 70, 140), fb=font(48, 'bold')) if a > 0 else y
    return im

def face8(t, local, seg):
    im = B.cached('fed', building).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    tell = local < pg(seg, 2)
    im.alpha_composite(Image.new('RGBA', (SW, SH), (60, 110, 230, 80) if tell else (150, 40, 40, 90)))
    person(im, SW / 2, 900, 430, kit='bjk', expr='worried', armband=True, legs=False, blink=B.is_blink(t, 1))
    d = ImageDraw.Draw(im); yy = 620 + (t * 120) % 300
    d.polygon([(SW / 2 + 330, yy - 40), (SW / 2 + 305, yy + 20), (SW / 2 + 355, yy + 20)], fill=(180, 220, 255))
    circ(d, SW / 2 + 330, yy + 22, 27, (180, 220, 255), 4)
    side = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); sd = ImageDraw.Draw(side)
    if tell: sd.ellipse((-500, 300, 400, 1700), fill=(80, 140, 255, 100))
    else: sd.ellipse((SW - 400, 300, SW + 500, 1700), fill=(255, 70, 70, 100))
    im.alpha_composite(side.filter(ImageFilter.GaussianBlur(80)))
    return im

def end_card8(t):
    im = B.bg_stadium(t).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
    im.alpha_composite(Image.new('RGBA', (SW, SH), (8, 8, 12, 190)))
    d = ImageDraw.Draw(im)
    f = font(118); k = ease(t / 0.4)
    d.text((SW / 2, 470 - 60 * (1 - k)), 'SEN OLSAN', font=f, fill=(255, 255, 255), anchor='mm')
    d.text((SW / 2, 600 - 60 * (1 - k)), 'NE YAPARDIN?', font=f, fill=LIME, anchor='mm')
    for i, (cx, col, title, sub) in enumerate(((SW / 2 - 330, (90, 180, 255), ['İTİRAF', 'ET'], 'kaptanlığı bırak'),
                                               (SW / 2 + 330, (255, 90, 90), ['İNKÂR', 'ET'], 'kamerada ses yok'))):
        kk = ease((t - 0.3 - i * 0.2) / 0.4)
        if kk <= 0: continue
        pulse = 1 + 0.03 * math.sin(t * 5 + i * 3)
        w2, h2 = 280 * kk * pulse, 340 * kk * pulse; cy = 1250
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), radius=40, fill=(24, 24, 30), outline=col, width=12)
        if kk > 0.6:
            if i == 0:   # armband
                d.rounded_rectangle((cx - 130, cy - 250, cx + 130, cy - 130), radius=24, fill=(250, 210, 40), outline=INK, width=6)
                d.text((cx, cy - 190), 'C', font=font(90), fill=INK, anchor='mm')
            else:        # camera
                d.rounded_rectangle((cx - 120, cy - 260, cx + 80, cy - 130), radius=20, fill=col, outline=INK, width=6)
                d.polygon([(cx + 80, cy - 230), (cx + 140, cy - 260), (cx + 140, cy - 130), (cx + 80, cy - 160)], fill=col, outline=INK)
                circ(d, cx - 20, cy - 195, 34, (24, 24, 30), 0)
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
        d.text((SW / 2, 1895), 'en çok seçilen cevapla 9. bölüm gelecek', font=font(46, 'bold'), fill=(200, 200, 205), anchor='mm')
    return im

def draw_scene(seg, t, local):
    sid = seg['sc']['id']
    if sid == 'end': return end_card8(local)
    return {'ifade': ifade, 'statement': statement, 'verdict': verdict, 'cctv': cctv, 'msg8': msg8, 'face8': face8}[sid](t, local, seg)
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
