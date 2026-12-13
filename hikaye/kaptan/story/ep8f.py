"""Bölüm 8 FİNAL - 'Doğruyu Söyledin'. Reuses ep8 scenes + story.py / ep2-ep6 helpers.
usage: python3 ep8f.py OUTDIR [--frames a b ...] [--timeline]"""
import sys, os, math, json
_argv = sys.argv[:]
sys.argv = [sys.argv[0], '/dev/null']
import ep8 as E8
B, E2, E3, E6 = E8.B, E8.E2, E8.E3, E8.E6
sys.argv = _argv
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

SW, SH, INK, LIME = B.SW, B.SH, B.INK, B.LIME
ease, circ, person = B.ease, B.circ, B.person
pg, kw, font = E2.pg, E3.kw, E3.font
SCENES = [
    dict(id='statement', hud=('10:20', 'PAZARTESİ'), label='FİNAL • İFADE', cam=(1.1, 1.0, 0.5, 0.42),
         pages=['“KAPTAN HİÇBİR ŞEY / *BİLMİYORDU*”', 'EMRE SENİN İÇİN / *YALAN* SÖYLEDİ']),
    dict(id='verdict', hud=('11:30', 'PAZARTESİ'), label=None, cam=(1.0, 1.1, 0.5, 0.4),
         pages=['CEZASI / *2 SEZONA* ÇIKTI']),
    dict(id='cctv', hud=('20:15', 'PAZARTESİ'), label=None, cam=(1.06, 1.0, 0.5, 0.42),
         pages=['AKŞAM MÜFETTİŞTEN / BİR *FOTOĞRAF* GELDİ', 'KORİDOR KAMERASI. / DERBİ GÜNÜ. *SEN*.']),
    dict(id='msg8', hud=('20:16', 'PAZARTESİ'), label=None, cam=(1.06, 1.0, 0.5, 0.45),
         pages=['“EMRE YALAN SÖYLEDİYSE / *ÖMÜR BOYU* MEN”', '“KENDİN GELİRSEN / EMRE’YE *YARDIMI* OLUR”']),
    dict(id='door', hud=('09:00', 'SALI'), label=None, cam=(1.0, 1.2, 0.5, 0.4),
         pages=['SABAH *9’DA* / MÜFETTİŞİN KAPISINDA']),
    dict(id='confess', hud=('09:05', 'SALI'), label=None, cam=(1.08, 1.0, 0.5, 0.42),
         pages=['HER ŞEYİ / *ANLATTIN*']),
    dict(id='verdict2', hud=('16:00', 'SALI'), label=None, cam=(1.0, 1.1, 0.5, 0.4),
         pages=['EMRE ÖMÜR BOYU / MEN *YEMEDİ*', 'SEN DE *1 SEZON* MEN / BANDI BIRAKTIN']),
    dict(id='final', hud=('2 SEZON', 'SONRA'), label=None, cam=(1.0, 1.18, 0.5, 0.4),
         pages=['İKİ SEZON SONRA / İKİNİZ DE *SAHADA*', '“KAPTAN HER ŞEYİ / *BİLİYORDU*', 'AMA SONUNDA / *DOĞRUYU* SÖYLEDİ”']),
    dict(id='end', hud=None, label=None, cam=(1.0, 1.0, 0.5, 0.5), pages=[], dur=5.2),
]
B.SCENES = SCENES
B.FADE_IN = 0   # hook: first frame must already be the full picture
GAP_AFTER = {('statement', 0): 0.35, ('statement', 1): 0.4, ('verdict', 0): 0.5, ('cctv', 0): 0.3, ('cctv', 1): 0.5,
             ('msg8', 0): 0.3, ('msg8', 1): 0.5, ('door', 0): 0.3, ('confess', 0): 0.5, ('verdict2', 0): 0.4,
             ('verdict2', 1): 0.6, ('final', 0): 0.4, ('final', 1): 0.25, ('final', 2): 1.0}
E2.VO.clear(); E2.END_VO = None
E2.GAP_AFTER.clear(); E2.GAP_AFTER.update(GAP_AFTER)
E2.SCENES[:] = SCENES
if os.path.exists('vo8f/cues.json'):
    raw = json.load(open('vo8f/cues.json'))
    E2.VO.update({(k.split('|')[0], int(k.split('|')[1])): [tuple(s) for s in v] for k, v in raw['pages'].items()})
    E2.END_VO = [tuple(s) for s in raw['end']]
B.TL, B.TOTAL = E2.build()
B.NF = int(B.TOTAL * B.FPS)
building = E8.building

def stamp(im, txt, cy, a, col=(200, 30, 40), w=380, h=130, size=110, rot=-8):
    s = 1 + 0.6 * (1 - a)
    lay = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    w2, h2 = w * s, h * s
    ld.rounded_rectangle((SW / 2 - w2, cy - h2, SW / 2 + w2, cy + h2), radius=20, outline=col + (int(230 * a),), width=int(16 * s))
    ld.text((SW / 2, cy), txt, font=font(int(size * s)), fill=col + (int(230 * a),), anchor='mm')
    im.alpha_composite(lay.rotate(rot, center=(SW / 2, cy)))

def statement(t, local, seg):
    im = B.cached('office', E6.office).copy()
    E6.inspector(im, 980, 1000, 270, expr='neutral', t=t, pose='point' if local < pg(seg, 1) else 'down')
    person(im, 330, 1080, 250, kit='keeper', gloves=False, expr='worried' if local < pg(seg, 1) else 'sad', legs=False, look=0.9, blink=B.is_blink(t, 3))
    d = E6.desk(im)
    d.rectangle((560, 1340, 900, 1470), fill=(250, 250, 245), outline=INK, width=6)
    d.text((730, 1375), 'İFADE TUTANAĞI', font=font(30, 'bold'), fill=INK, anchor='mm')
    n = int(max(0, local - 0.2) * 4)
    for k in range(min(n, 3)): d.line([(590, 1410 + k * 22), (870, 1410 + k * 22)], fill=(120, 120, 120), width=6)
    if local > pg(seg, 1):   # cold blue tint: it was a lie
        im.alpha_composite(Image.new('RGBA', (SW, SH), (40, 60, 140, int(70 * ease((local - pg(seg, 1)) / 0.4)))))
    if local < pg(seg, 1):   # hook: FİNAL slam in the first second
        E3.big_text(im, 'FİNAL', 330, local, size=230, col=(255, 255, 255), stroke=(200, 30, 40))
    return im

def verdict(t, local, seg):
    return E8.verdict(t, local, seg)

def door(t, local, seg):
    im = B.cached('fed', building).copy()
    k = ease(local / 2.6)
    person(im, SW / 2 + 40, 1500 - 380 * k, 300 - 150 * k, kit='bjk', armband=True, expr='worried', look=0, blink=B.is_blink(t, 1))
    return im

def confess(t, local, seg):
    im = B.cached('office', E6.office).copy()
    E6.inspector(im, 980, 1000, 270, expr='neutral', t=t, pose='down')
    person(im, 330, 1080, 250, kit='bjk', armband=True, expr='sad', legs=False, look=0.9, blink=B.is_blink(t, 1))
    d = E6.desk(im)
    d.rectangle((560, 1340, 900, 1470), fill=(250, 250, 245), outline=INK, width=6)
    d.text((730, 1375), 'İFADE TUTANAĞI', font=font(30, 'bold'), fill=INK, anchor='mm')
    n = int(max(0, local - 0.2) * 3)
    for k in range(min(n, 3)): d.line([(590, 1410 + k * 22), (870, 1410 + k * 22)], fill=(120, 120, 120), width=6)
    # three memories pop above: corridor, envelope, silence
    for i, (lab, col) in enumerate((('KORİDOR', (90, 90, 110)), ('ZARF', (200, 170, 90)), ('SESSİZLİK', (60, 60, 70)))):
        a = ease((local - kw(seg, 0) - 0.3 - i * 0.55) / 0.25)
        if a <= 0: continue
        cx, cy = 260 + i * 460, 470
        lay = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle((cx - 200, cy - 110, cx + 200, cy + 110), radius=30, fill=col + (int(235 * a),), outline=(250, 250, 250, int(255 * a)), width=8)
        ld.text((cx, cy), lab, font=font(56), fill=(255, 255, 255, int(255 * a)), anchor='mm')
        im.alpha_composite(lay)
    warm = ease((local - 1.8) / 1.0)
    if warm > 0:
        g = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((-300, 300, SW + 300, 2000), fill=(255, 210, 140, int(40 * warm)))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(90)))
    return im

def verdict2(t, local, seg):
    im = B.cached('office', E6.office).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 220, 380, SW - 220, 1450
    d.rectangle((x0, y0, x1, y1), fill=(250, 250, 245), outline=INK, width=10)
    d.text((SW / 2, y0 + 110), 'DİSİPLİN KURULU', font=font(64), fill=(30, 50, 110), anchor='mm')
    d.text((SW / 2, y0 + 210), 'KARAR', font=font(54, 'bold'), fill=INK, anchor='mm')
    if local < pg(seg, 1):
        d.text((SW / 2, y0 + 360), 'EMRE • KALECİ', font=font(60, 'bold'), fill=INK, anchor='mm')
        d.text((SW / 2, y0 + 520), 'ÖMÜR BOYU MEN', font=font(84), fill=(120, 120, 120), anchor='mm')
        a = ease((local - kw(seg, 0) + 0.1) / 0.35)
        if a > 0: d.line([(x0 + 70, y0 + 525), (x0 + 70 + (x1 - x0 - 140) * a, y0 + 515)], fill=(200, 30, 40), width=18)
        b = ease((local - kw(seg, 0) - 0.3) / 0.2)
        if b > 0: stamp(im, 'İPTAL', y0 + 820, b, col=(40, 150, 70), w=300, size=120)
        return im
    l1 = local - pg(seg, 1)
    d.text((SW / 2, y0 + 360), 'KAPTAN', font=font(60, 'bold'), fill=INK, anchor='mm')
    a = ease((local - kw(seg, 1) + 0.1) / 0.2)
    if a > 0: stamp(im, '1 SEZON MEN', y0 + 560, a)
    # armband laid down on the paper
    k = ease((l1 - 1.2) / 0.5)
    if k > 0:
        cx, cy = SW / 2, y0 + 830 + 120 * (1 - k)
        lay = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle((cx - 170, cy - 80, cx + 170, cy + 80), radius=28, fill=(250, 210, 40, int(255 * k)), outline=(20, 20, 24, int(255 * k)), width=8)
        ld.text((cx, cy), 'C', font=font(120), fill=(20, 20, 24, int(255 * k)), anchor='mm')
        im.alpha_composite(lay.rotate(6, center=(cx, cy)))
    return im

def final(t, local, seg):
    im = B.bg_stadium(t).convert('RGBA')
    glow = ease((local - pg(seg, 2)) / 0.6)
    if glow > 0:
        g = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((-300, 200, SW + 300, 1900), fill=(255, 210, 140, int(55 * glow)))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(90)))
    talk = local > pg(seg, 1)
    person(im, SW / 2 - 360, 1100, 175, kit='keeper', gloves=True, expr='smile' if not talk else 'happy', legs=False, look=0.6, blink=B.is_blink(t, 3))
    person(im, SW / 2 + 360, 1100, 175, kit='bjk', expr='smile', legs=False, look=-0.6, blink=B.is_blink(t, 1))
    if local < pg(seg, 1): E3.confetti(im, t, n=50)
    return im

def end_card(t):
    im = B.bg_stadium(t).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
    im.alpha_composite(Image.new('RGBA', (SW, SH), (8, 8, 12, 190)))
    d = ImageDraw.Draw(im)
    k = ease(t / 0.4)
    d.text((SW / 2, 420 - 60 * (1 - k)), 'KAPTAN', font=font(170), fill=(255, 255, 255), anchor='mm')
    d.rounded_rectangle((SW / 2 - 230, 540, SW / 2 + 230, 660), radius=26, fill=(200, 30, 40))
    d.text((SW / 2, 600), 'FİNAL', font=font(84), fill=(255, 255, 255), anchor='mm')
    kk = ease((t - 0.3) / 0.4)
    if kk > 0:
        cx, cy = SW / 2, 1050
        d.rounded_rectangle((cx - 200 * kk, cy - 95 * kk, cx + 200 * kk, cy + 95 * kk), radius=30, fill=(250, 210, 40), outline=INK, width=8)
        if kk > 0.6: d.text((cx, cy), 'C', font=font(140), fill=INK, anchor='mm')
    if ease((t - 1.0) / 0.4) > 0:
        d.text((SW / 2, 1420), 'SEN OLSAN', font=font(110), fill=(255, 255, 255), anchor='mm')
        d.text((SW / 2, 1545), 'NE YAPARDIN?', font=font(110), fill=LIME, anchor='mm')
    if ease((t - 1.8) / 0.4) > 0:
        d.text((SW / 2, 1780), 'YORUMLARA YAZ', font=font(86), fill=(255, 255, 255), anchor='mm')
        d.text((SW / 2, 1890), 'yeni seri çok yakında', font=font(50, 'bold'), fill=(200, 200, 205), anchor='mm')
    return im

def draw_scene(seg, t, local):
    sid = seg['sc']['id']
    if sid == 'end': return end_card(local)
    return {'statement': statement, 'verdict': verdict, 'cctv': E8.cctv, 'msg8': E8.msg8, 'door': door,
            'confess': confess, 'verdict2': verdict2, 'final': final}[sid](t, local, seg)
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
