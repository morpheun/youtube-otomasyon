"""'Derbiye 10 dakika' - second-person dilemma story, cartoon style, word-by-word captions.
usage: python3 story.py OUTDIR [--frames a b ...] [--jobs N] [--timeline]"""
import math, os, sys, json, random
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 720, 1280            # output
SS = 2                      # supersampling
SW, SH = W * SS, H * SS     # drawing canvas
FPS = 30
FADE_IN = 0.3   # opening fade from black (0 = start on a full frame)
FONT_BLACK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FONT_BOLD = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
FONT_XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
LIME = (198, 244, 50)
INK = (26, 26, 30)
SKIN = (226, 226, 228)
SKIN_SH = (200, 200, 205)

def ease(x): x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3
def smooth(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)

# ============================================================ script
# scene: id, hud (time, sub) or None, label, camera (z0, z1, fx, fy), pages
# page text: '/' = new line, *word* = keyword
SCENES = [
    dict(id='locker', hud=('20:50', 'DERBİYE 10 DK'), label='SOYUNMA ODASI', cam=(1.0, 1.08, 0.5, 0.42),
         pages=['DERBİYE *ON* DAKİKA VAR', 'VE *KAPTAN* SENSİN', 'KALECİ EMRE SENİN / EN YAKIN *ARKADAŞIN*']),
    dict(id='street', hud=None, label='2007', cam=(1.06, 1.0, 0.5, 0.6),
         pages=['ONU *YEDİ* YAŞINDAN / BERİ TANIYORSUN', 'AYNI SOKAKTA / AYNI *HAYALİ* KURDUNUZ']),
    dict(id='corridor', hud=('20:52', 'DERBİYE 8 DK'), label='STAT KORİDORU', cam=(1.0, 1.12, 0.5, 0.45),
         pages=['SOYUNMA ODASINA / *DÖNERKEN*', 'MALZEME ODASINDAN / ONUN *SESİNİ* DUYUYORSUN']),
    dict(id='door', hud=('20:53', 'DERBİYE 7 DK'), label='MALZEME ODASI', cam=(1.0, 1.15, 0.47, 0.45),
         pages=['KAPI *ARALIĞINDAN* / BAKIYORSUN', 'EMRE TELEFONDA / BİRİNE *SÖZ* VERİYOR']),
    dict(id='phone', hud=('20:53', 'DERBİYE 7 DK'), label=None, cam=(1.12, 1.0, 0.5, 0.42),
         pages=['“İLK YARI / *İKİ GOL* YİYECEĞİM”', '“PARAYI ANNEMİN / *HESABINA* YATIRIN”']),
    dict(id='shock', hud=('20:54', 'DERBİYE 6 DK'), label=None, cam=(1.0, 1.18, 0.5, 0.36),
         pages=['SENİ *GÖRMÜYOR*'], shake=True),
    dict(id='stadium', hud=('20:55', 'DERBİYE 5 DK'), label='TRİBÜN', cam=(1.15, 1.0, 0.5, 0.45),
         pages=['*ELLİ BİN* TARAFTAR / TRİBÜNDE BEKLİYOR']),
    dict(id='hospital', hud=None, label='GEÇEN HAFTA', cam=(1.0, 1.1, 0.5, 0.45),
         pages=['ANNESİNİN *AMELİYATI* İÇİN', 'BORÇ İÇİNDE / *BOĞULUYOR*']),
    dict(id='coach', hud=('20:56', 'DERBİYE 4 DK'), label=None, cam=(1.0, 1.1, 0.5, 0.4),
         pages=['HOCAYA SÖYLERSEN / ONUN *KARİYERİ* BİTER', 'BELKİ DE / *HAPSE* GİRER']),
    dict(id='tunnel', hud=('20:57', 'DERBİYE 3 DK'), label='TÜNEL', cam=(1.0, 1.1, 0.5, 0.42),
         pages=['SUSARSAN / *SATILMIŞ* BİR MAÇTA', 'KOLUNA *KAPTANLIK* / BANDINI TAKARSIN']),
    dict(id='opens', hud=('20:58', 'DERBİYE 2 DK'), label='SOYUNMA ODASI', cam=(1.0, 1.1, 0.5, 0.45),
         pages=['SOYUNMA ODASININ / *KAPISI* AÇILIYOR', 'EMRE ELDİVENLERİNİ GİYİP / *GÜLÜMSÜYOR*',
                '“HADİ *KAPTAN* / BUGÜN BİZİM GÜNÜMÜZ”']),
    dict(id='face', hud=('20:59', 'DERBİYE 1 DK'), label=None, cam=(1.0, 1.25, 0.5, 0.36),
         pages=['HOCAYA *SÖYLER* MİSİN', 'YOKSA SAHAYA MI / *ÇIKARSIN?*']),
    dict(id='end', hud=None, label=None, cam=(1.0, 1.0, 0.5, 0.5), pages=[], dur=6.0),
]
WORD_T, PAGE_PAD, SCENE_PAD = 0.40, 0.6, 0.05

def parse_page(p):
    lines = []
    for ln in p.split('/'):
        words = []
        for w in ln.split():
            key = w.startswith('*') or w.endswith('*') or ('*' in w)
            words.append((w.replace('*', ''), key))
        lines.append(words)
    # keywords spanning two words: "*İKİ GOL*"
    flat = [w for l in lines for w in l]
    return lines, len(flat)

def fix_multi_keys(p):
    """'*İKİ GOL*' -> both words keyed"""
    out, inside = [], False
    for tok in p.replace('/', ' / ').split():
        if tok == '/':
            out.append('/'); continue
        st, en = tok.startswith('*'), tok.endswith('*') and len(tok) > 1
        if st: inside = True
        k = inside
        if en: inside = False
        out.append(('*' + tok.strip('*') + '*') if k else tok)
    return ' '.join(out).replace(' / ', '/')

# voice-over cues: (scene, page) -> list of (source, start, end, n_words)  (seconds in the source file)
A, E = 'anlatici', 'emre'
VO = {
    ('locker', 0): [(A, 0.00, 1.49)], ('locker', 1): [(A, 1.81, 2.77)], ('locker', 2): [(A, 3.32, 5.51)],
    ('street', 0): [(A, 5.74, 7.48)], ('street', 1): [(A, 7.83, 10.21)],
    ('corridor', 0): [(A, 10.79, 12.06)], ('corridor', 1): [(A, 12.56, 14.58)],
    ('door', 0): [(A, 15.11, 16.35)], ('door', 1): [(A, 16.59, 18.55)],
    ('phone', 0): [(E, 0.00, 1.64)], ('phone', 1): [(E, 1.70, 3.50)],
    ('shock', 0): [(A, 18.87, 19.55)],
    ('stadium', 0): [(A, 19.82, 21.93)],
    ('hospital', 0): [(A, 22.54, 23.86)], ('hospital', 1): [(A, 24.28, 25.41)],
    ('coach', 0): [(A, 25.86, 28.12)], ('coach', 1): [(A, 28.38, 29.37)],
    ('tunnel', 0): [(A, 29.83, 30.48), (A, 30.74, 32.05)], ('tunnel', 1): [(A, 32.05, 33.77)],
    ('opens', 0): [(A, 34.37, 36.01)], ('opens', 1): [(A, 36.01, 38.10)], ('opens', 2): [(E, 3.75, 6.43)],
    ('face', 0): [(A, 38.71, 39.65)], ('face', 1): [(A, 40.05, 41.37)],
}
END_VO = [(A, 41.92, 46.21)]
GAP_AFTER = {('shock', 0): 0.7, ('face', 1): 0.9, ('phone', 1): 0.5, ('coach', 1): 0.5}
VOWELS = set('aeıioöuüAEIİOÖUÜ')
def syl(w): return max(1, sum(c in VOWELS for c in w))
CUES = []   # (source, src_start, src_end, timeline_start)

def build_timeline():
    t = 0.0
    for sc in SCENES:
        start = t
        pages = []
        for pi, p in enumerate(sc['pages']):
            lines, n = parse_page(fix_multi_keys(p))
            words = [w for l in lines for w, _ in l]
            segs = VO[(sc['id'], pi)]
            lead = 0.18
            words_t = []
            # split words across segments in proportion to segment length (by syllables)
            if len(segs) == 1:
                groups = [words]
            else:
                groups = [words[:1], words[1:]]
            tt = t + lead
            for (src, a, b), grp in zip(segs, groups):
                CUES.append((src, a, b, tt))
                tot = sum(syl(w) for w in grp); acc = 0
                for w in grp:
                    words_t.append(tt + (b - a) * 0.92 * acc / tot + 0.03)
                    acc += syl(w)
                tt += (b - a) + 0.12
            d = (tt - t) + GAP_AFTER.get((sc['id'], pi), 0.22)
            pages.append(dict(lines=lines, t0=t, t1=t + d, wt=words_t))
            t += d
        if not sc['pages']:
            src, a, b = END_VO[0]
            CUES.append((src, a, b, t + 0.6))
            t += max(sc['dur'], 0.6 + (b - a) + 2.3)
        t += SCENE_PAD
        TLx.append(dict(sc=sc, t0=start, t1=t, pages=pages))
    return TLx, t
TLx = []

def build_timeline_old():
    t = 0.0
    tl = []
    for sc in SCENES:
        start = t
        pages = []
        for p in sc['pages']:
            lines, n = parse_page(fix_multi_keys(p))
            words_t = []
            tt = t + 0.12
            for l in lines:
                for _ in l:
                    words_t.append(tt); tt += WORD_T
            d = n * WORD_T + PAGE_PAD + 0.12
            pages.append(dict(lines=lines, t0=t, t1=t + d, wt=words_t))
            t += d
        if not sc['pages']:
            t += sc['dur']
        t += SCENE_PAD
        tl.append(dict(sc=sc, t0=start, t1=t, pages=pages))
    return tl, t

TL, TOTAL = build_timeline()
NF = int(TOTAL * FPS)

# ============================================================ drawing helpers
def S(v): return v  # coordinates are already in canvas pixels

def poly(d, pts, fill, ow=6, oc=INK):
    d.polygon(pts, fill=fill)
    if ow: d.line(pts + [pts[0]], fill=oc, width=ow, joint='curve')

def circ(d, x, y, r, fill, ow=6, oc=INK):
    d.ellipse((x - r, y - r, x + r, y + r), fill=fill, outline=oc if ow else None, width=ow)

def capsule(d, a, b, w, fill, ow=6):
    if ow:
        d.line([a, b], fill=INK, width=int(w + 2 * ow))
        for p in (a, b): circ(d, p[0], p[1], w / 2 + ow, INK, 0)
    d.line([a, b], fill=fill, width=int(w))
    for p in (a, b): circ(d, p[0], p[1], w / 2, fill, 0)

def vgrad(size, top, bot):
    w, h = size
    a = np.linspace(0, 1, h)[:, None, None]
    arr = np.array(top)[None, None, :] * (1 - a) + np.array(bot)[None, None, :] * a
    return Image.fromarray(np.repeat(arr, w, axis=1).astype(np.uint8), 'RGB')

KITS = {
    'bjk': dict(kind='stripes', a=(240, 240, 240), b=(22, 22, 24), sleeve=(240, 240, 240)),
    'keeper': dict(kind='solid', a=(46, 160, 92), b=(30, 120, 66), sleeve=(30, 120, 66)),
    'coach': dict(kind='solid', a=(28, 36, 64), b=(20, 26, 48), sleeve=(28, 36, 64)),
    'kid_red': dict(kind='solid', a=(206, 60, 52), b=(170, 44, 40), sleeve=(206, 60, 52)),
    'kid_blue': dict(kind='solid', a=(60, 110, 200), b=(44, 84, 160), sleeve=(60, 110, 200)),
    'mom': dict(kind='solid', a=(150, 190, 210), b=(120, 160, 185), sleeve=(150, 190, 210)),
}

def torso(img, d, x, y, R, kit):
    k = KITS[kit]
    pts = [(x - 1.05 * R, y + 1.2 * R), (x + 1.05 * R, y + 1.2 * R), (x + 0.9 * R, y + 3.7 * R), (x - 0.9 * R, y + 3.7 * R)]
    # rounded shoulders
    if k['kind'] == 'stripes':
        m = Image.new('L', img.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255)
        st = Image.new('RGB', img.size, k['b']); sd = ImageDraw.Draw(st)
        sw = 0.27 * R; xx = x - sw / 2 - 6 * sw
        i = 0
        while xx < x + 6 * sw:
            if i % 2 == 0: sd.rectangle((xx, 0, xx + sw, img.size[1]), fill=k['a'])
            xx += sw; i += 1
        img.paste(st, (0, 0), m)
        d.line(pts + [pts[0]], fill=INK, width=max(4, int(R * 0.035)), joint='curve')
    else:
        poly(d, pts, k['a'], max(4, int(R * 0.035)))
        d.polygon([(x - 1.05 * R, y + 1.2 * R), (x - 0.75 * R, y + 1.2 * R), (x - 0.62 * R, y + 3.7 * R), (x - 0.9 * R, y + 3.7 * R)], fill=k['b'])
        d.polygon([(x + 1.05 * R, y + 1.2 * R), (x + 0.75 * R, y + 1.2 * R), (x + 0.62 * R, y + 3.7 * R), (x + 0.9 * R, y + 3.7 * R)], fill=k['b'])
        d.line(pts + [pts[0]], fill=INK, width=max(4, int(R * 0.035)), joint='curve')
    if kit == 'coach':
        d.line([(x, y + 1.2 * R), (x, y + 3.7 * R)], fill=(230, 230, 230), width=max(3, int(R * 0.03)))
        d.line([(x - 1.0 * R, y + 2.0 * R), (x + 1.0 * R, y + 2.0 * R)], fill=(200, 30, 40), width=max(3, int(R * 0.05)))
    # collar
    d.arc((x - 0.32 * R, y + 1.0 * R, x + 0.32 * R, y + 1.45 * R), 0, 180, fill=INK, width=max(4, int(R * 0.05)))

def head(d, x, y, R, expr='smile', hair=(80, 56, 40), hair_style='short', blink=False, look=0.0):
    ow = max(4, int(R * 0.035))
    # neck
    d.rectangle((x - 0.13 * R, y + 0.7 * R, x + 0.13 * R, y + 1.25 * R), fill=SKIN, outline=INK, width=ow)
    circ(d, x, y, R, SKIN_SH, ow)
    d.ellipse((x - 0.93 * R - 0.05 * R, y - 0.95 * R - 0.06 * R, x + 0.86 * R - 0.05 * R, y + 0.83 * R - 0.06 * R), fill=SKIN)
    d.ellipse((x - R, y - R, x + R, y + R), outline=INK, width=ow)
    # hair
    if hair_style == 'short':
        d.chord((x - 1.04 * R, y - 1.08 * R, x + 1.04 * R, y + 0.55 * R), 195, 345, fill=hair, outline=INK, width=ow)
        d.polygon([(x - 0.6 * R, y - 0.47 * R), (x - 0.28 * R, y - 0.3 * R), (x - 0.08 * R, y - 0.47 * R)], fill=hair, outline=INK, width=ow)
        d.line([(x - 0.56 * R, y - 0.47 * R), (x - 0.12 * R, y - 0.47 * R)], fill=hair, width=ow * 2)
    elif hair_style == 'bald':
        d.chord((x - 1.03 * R, y - 0.7 * R, x - 0.55 * R, y + 0.4 * R), 120, 260, fill=hair, outline=INK, width=ow)
        d.chord((x + 0.55 * R, y - 0.7 * R, x + 1.03 * R, y + 0.4 * R), 280, 60, fill=hair, outline=INK, width=ow)
    elif hair_style == 'long':
        d.chord((x - 1.08 * R, y - 1.1 * R, x + 1.08 * R, y + 1.0 * R), 180, 360, fill=hair, outline=INK, width=ow)
        d.rectangle((x - 1.08 * R, y - 0.05 * R, x - 0.8 * R, y + 0.9 * R), fill=hair)
        d.rectangle((x + 0.8 * R, y - 0.05 * R, x + 1.08 * R, y + 0.9 * R), fill=hair)
    ex, ey, lx = 0.3 * R, -0.02 * R, look * 0.08 * R
    if blink and expr not in ('shock', 'happy'):
        for s in (-1, 1):
            d.line([(x + s * ex - 0.08 * R, y + ey), (x + s * ex + 0.08 * R, y + ey)], fill=INK, width=ow)
    elif expr == 'shock':
        for s in (-1, 1):
            circ(d, x + s * ex, y + ey, 0.17 * R, (255, 255, 255), ow)
            circ(d, x + s * ex + lx, y + ey, 0.055 * R, INK, 0)
    elif expr == 'happy':
        for s in (-1, 1):
            d.arc((x + s * ex - 0.1 * R, y + ey - 0.06 * R, x + s * ex + 0.1 * R, y + ey + 0.12 * R), 200, 340, fill=INK, width=ow)
    else:
        for s in (-1, 1):
            circ(d, x + s * ex + lx, y + ey, 0.075 * R, INK, 0)
    if expr in ('worried', 'sad'):
        for s in (-1, 1):
            d.line([(x + s * (ex + 0.12 * R), y - 0.22 * R), (x + s * (ex - 0.1 * R), y - 0.3 * R)], fill=INK, width=ow)
    if expr == 'angry':
        for s in (-1, 1):
            d.line([(x + s * (ex + 0.12 * R), y - 0.3 * R), (x + s * (ex - 0.1 * R), y - 0.18 * R)], fill=INK, width=int(ow * 1.4))
    # mouth
    if expr in ('smile', 'happy'):
        d.arc((x - 0.26 * R, y + 0.08 * R, x + 0.26 * R, y + 0.44 * R), 20, 160, fill=INK, width=ow)
    elif expr == 'shock':
        d.ellipse((x - 0.07 * R, y + 0.3 * R, x + 0.07 * R, y + 0.5 * R), fill=INK)
    elif expr in ('worried', 'sad', 'angry'):
        d.arc((x - 0.2 * R, y + 0.34 * R, x + 0.2 * R, y + 0.6 * R), 200, 340, fill=INK, width=ow)
    else:
        d.line([(x - 0.14 * R, y + 0.38 * R), (x + 0.14 * R, y + 0.38 * R)], fill=INK, width=ow)

def hand(d, p, R, gloves=False):
    r = 0.2 * R
    if gloves:
        circ(d, p[0], p[1], r * 1.25, (250, 250, 250), max(4, int(R * 0.035)))
        d.rectangle((p[0] - r * 0.9, p[1] - r * 0.2, p[0] + r * 0.9, p[1] + r * 0.2), fill=(46, 160, 92))
    else:
        circ(d, p[0], p[1], r, SKIN, max(4, int(R * 0.035)))

def person(img, x, y, R, kit='bjk', expr='smile', pose='down', hair=(80, 56, 40), hair_style='short',
           armband=False, gloves=False, blink=False, look=0.0, legs=True, t=0.0, extra=None):
    d = ImageDraw.Draw(img)
    ow = max(4, int(R * 0.035))
    k = KITS[kit]
    if legs:
        for s in (-1, 1):
            capsule(d, (x + s * 0.45 * R, y + 4.2 * R), (x + s * 0.45 * R, y + 6.0 * R), 0.32 * R, SKIN, ow)
            if kit in ('bjk', 'keeper'):
                capsule(d, (x + s * 0.45 * R, y + 5.2 * R), (x + s * 0.45 * R, y + 6.0 * R), 0.36 * R, (22, 22, 24) if kit == 'bjk' else (30, 120, 66), 0)
            d.ellipse((x + s * 0.45 * R - 0.32 * R, y + 5.95 * R, x + s * 0.45 * R + 0.32 * R, y + 6.25 * R), fill=INK)
        sh = (22, 22, 24) if kit in ('bjk',) else k['b']
        poly(d, [(x - 0.92 * R, y + 3.6 * R), (x + 0.92 * R, y + 3.6 * R), (x + 0.95 * R, y + 4.5 * R), (x + 0.05 * R, y + 4.5 * R),
                 (x - 0.05 * R, y + 4.5 * R), (x - 0.95 * R, y + 4.5 * R)], sh, ow)
    shl, shr = (x - 1.0 * R, y + 1.4 * R), (x + 1.0 * R, y + 1.4 * R)
    # arm targets
    if pose == 'down':
        arms = [(shl, (x - 1.22 * R, y + 2.5 * R), (x - 1.12 * R, y + 3.5 * R)),
                (shr, (x + 1.22 * R, y + 2.5 * R), (x + 1.12 * R, y + 3.5 * R))]
    elif pose == 'phone':
        arms = [(shl, (x - 1.22 * R, y + 2.5 * R), (x - 1.12 * R, y + 3.5 * R)),
                (shr, (x + 1.45 * R, y + 1.9 * R), (x + 0.95 * R, y + 0.25 * R))]
    elif pose == 'hug':
        o = 0.15 * math.sin(t * 6)
        arms = [(shl, (x - 1.5 * R, y + 1.9 * R), (x - 1.75 * R - o * R, y + 0.9 * R)),
                (shr, (x + 1.5 * R, y + 1.9 * R), (x + 1.75 * R + o * R, y + 0.9 * R))]
    elif pose == 'armband':
        arms = [(shl, (x - 0.6 * R, y + 2.4 * R), (x + 0.85 * R, y + 1.95 * R)),
                (shr, (x + 1.22 * R, y + 2.5 * R), (x + 1.12 * R, y + 3.5 * R))]
    elif pose == 'paper':
        arms = [(shl, (x - 1.1 * R, y + 2.6 * R), (x - 0.45 * R, y + 2.55 * R)),
                (shr, (x + 1.1 * R, y + 2.6 * R), (x + 0.45 * R, y + 2.55 * R))]
    elif pose == 'face':
        arms = [(shl, (x - 1.25 * R, y + 2.3 * R), (x - 0.19 * R, y + 0.2 * R)),
                (shr, (x + 1.25 * R, y + 2.3 * R), (x + 0.19 * R, y + 0.2 * R))]
    elif pose == 'point':
        arms = [(shl, (x - 1.22 * R, y + 2.5 * R), (x - 1.12 * R, y + 3.5 * R)),
                (shr, (x + 1.6 * R, y + 1.6 * R), (x + 2.3 * R, y + 1.2 * R))]
    torso(img, d, x, y, R, kit)
    def draw_arms():
      for i, (a, e, hnd) in enumerate(arms):
          capsule(d, a, e, 0.3 * R, SKIN, ow)
          capsule(d, e, hnd, 0.27 * R, SKIN, ow)
          capsule(d, a, (a[0] + (e[0] - a[0]) * 0.55, a[1] + (e[1] - a[1]) * 0.55), 0.42 * R, k['sleeve'], ow)
          if armband and i == 1:
              ax, ay = a[0] + (e[0] - a[0]) * 0.42, a[1] + (e[1] - a[1]) * 0.42
              d.rounded_rectangle((ax - 0.24 * R, ay - 0.13 * R, ax + 0.24 * R, ay + 0.13 * R), radius=0.05 * R, fill=(250, 210, 40), outline=INK, width=ow)
              f = ImageFont.truetype(FONT_BLACK, int(0.2 * R))
              d.text((ax, ay), 'C', font=f, fill=INK, anchor='mm')
          if pose == 'phone' and i == 1:
              d.rounded_rectangle((hnd[0] - 0.14 * R, hnd[1] - 0.42 * R, hnd[0] + 0.14 * R, hnd[1] + 0.1 * R), radius=0.05 * R, fill=(30, 30, 36), outline=INK, width=ow)
          hand(d, hnd, R, gloves)
    if pose != 'face': draw_arms()
    if pose == 'paper':
        px, py = x, y + 2.3 * R
        d.rectangle((px - 0.55 * R, py - 0.55 * R, px + 0.55 * R, py + 0.5 * R), fill=(250, 250, 245), outline=INK, width=ow)
        f = ImageFont.truetype(FONT_BLACK, int(0.15 * R))
        d.text((px, py - 0.35 * R), 'FATURA', font=f, fill=INK, anchor='mm')
        for k_ in range(3):
            d.line([(px - 0.4 * R, py - 0.12 * R + k_ * 0.14 * R), (px + 0.4 * R, py - 0.12 * R + k_ * 0.14 * R)], fill=(150, 150, 150), width=ow)
        d.text((px, py + 0.33 * R), '480.000 ₺', font=f, fill=(200, 30, 40), anchor='mm')
        for s in (-1, 1): hand(d, (px + s * 0.48 * R, py + 0.25 * R), R)
    head(d, x, y, R, expr, hair, hair_style, blink, look)
    if pose == 'face': draw_arms()
    if kit == 'coach':
        d.chord((x - 0.3 * R, y + 0.16 * R, x + 0.3 * R, y + 0.42 * R), 180, 360, fill=(120, 120, 125), outline=INK, width=ow)

def is_blink(t, seed=0):
    p = (t + seed * 1.37) % 3.1
    return p < 0.12

# ============================================================ scenes (draw at SW x SH)
rng = random.Random(7)
CROWD = [(rng.uniform(0, SW), rng.uniform(0, 1), rng.choice([(230, 230, 230), (30, 30, 34), (60, 60, 66), (200, 40, 40), (240, 240, 240), (90, 90, 96)])) for _ in range(1400)]

def bg_locker():
    im = vgrad((SW, SH), (120, 86, 62), (70, 48, 36)).convert('RGBA')
    d = ImageDraw.Draw(im)
    for i, x in enumerate(range(0, SW, 260)):
        d.rectangle((x + 10, 300, x + 250, 1900), fill=(96, 68, 50), outline=(60, 40, 30), width=8)
        d.rectangle((x + 30, 360, x + 230, 420), fill=(70, 50, 38))
        for yy in range(1500, 1560, 20): d.line([(x + 60, yy), (x + 200, yy)], fill=(60, 42, 32), width=6)
    for x in range(60, SW, 160):  # bulbs
        circ(d, x, 220, 22, (255, 240, 200), 0)
    glow = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    for x in range(60, SW, 160): gd.ellipse((x - 80, 140, x + 80, 300), fill=(255, 220, 150, 90))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(30)))
    d.rectangle((0, 1900, SW, SH), fill=(60, 44, 34))
    d.rectangle((0, 1980, SW, 2060), fill=(140, 100, 70), outline=INK, width=6)
    return im

def bg_street():
    im = vgrad((SW, SH), (190, 210, 225), (235, 225, 200)).convert('RGBA')
    d = ImageDraw.Draw(im)
    cols = [(214, 140, 90), (200, 170, 110), (170, 120, 90), (210, 190, 150), (160, 150, 130), (220, 160, 110)]
    x = -40; i = 0
    while x < SW:
        w = 220 + (i * 37) % 120; h = 900 + (i * 211) % 600
        d.rectangle((x, 1700 - h, x + w, 1720), fill=cols[i % len(cols)], outline=(120, 90, 70), width=6)
        for wy in range(1700 - h + 60, 1650, 150):
            for wx in range(x + 30, x + w - 50, 80):
                d.rectangle((wx, wy, wx + 46, wy + 70), fill=(110, 110, 120))
        x += w; i += 1
    d.rectangle((0, 1720, SW, SH), fill=(190, 180, 160))
    for k in range(0, SW, 120): d.line([(k, 1720), (k - 300, SH)], fill=(170, 160, 140), width=4)
    return im

def bg_corridor():
    im = Image.new('RGBA', (SW, SH), (40, 36, 34, 255))
    d = ImageDraw.Draw(im)
    vx, vy = SW / 2, 1050
    d.polygon([(0, 0), (SW, 0), (vx + 180, vy - 300), (vx - 180, vy - 300)], fill=(56, 50, 46))
    d.polygon([(0, SH), (SW, SH), (vx + 180, vy + 300), (vx - 180, vy + 300)], fill=(78, 66, 58))
    d.polygon([(0, 0), (vx - 180, vy - 300), (vx - 180, vy + 300), (0, SH)], fill=(64, 56, 50))
    d.polygon([(SW, 0), (vx + 180, vy - 300), (vx + 180, vy + 300), (SW, SH)], fill=(58, 50, 46))
    d.rectangle((vx - 180, vy - 300, vx + 180, vy + 300), fill=(34, 30, 28))
    d.rectangle((vx - 110, vy - 220, vx + 110, vy + 300), fill=(96, 62, 40), outline=INK, width=6)
    d.rectangle((vx - 70, vy - 200, vx + 70, vy - 160), fill=(190, 30, 36))
    d.text((vx, vy - 180), 'MALZEME', font=ImageFont.truetype(FONT_BLACK, 24), fill=(255, 255, 255), anchor='mm')
    for k in range(1, 6):  # ceiling lights
        f = k / 6.0
        y = vy - 300 - (vy - 300) * (1 - f) ** 1.6 * 0.95
        w = 40 + 260 * (1 - f) ** 1.6
        d.rectangle((vx - w, y - 6 * (1 - f) - 3, vx + w, y + 6 * (1 - f) + 3), fill=(200, 190, 165))
    for k in range(4):  # side doors
        f = (k + 1) / 5
        x0 = (vx - 180) * f ** 0.8
        d.rectangle((x0 - 70 * (1 - f) - 20, vy - 300 + 200 * (1 - f) - 200, x0 + 30 * (1 - f) + 10, vy + 300 + 300 * (1 - f)), outline=(40, 32, 28), width=6)
    return im

def bg_door(t):
    im = Image.new('RGBA', (SW, SH), (36, 30, 28, 255))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, SW, SH), fill=(70, 52, 40))
    for x in range(0, SW, 90): d.line([(x, 0), (x, SH)], fill=(62, 46, 36), width=4)
    gap = 210 + 30 * smooth(t / 1.5)
    gx = 640
    d.rectangle((gx, 200, gx + gap, 2300), fill=(255, 236, 170))
    lg = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
    ImageDraw.Draw(lg).polygon([(gx, 2300), (gx + gap, 2300), (gx + gap + 500, SH), (gx - 200, SH)], fill=(255, 230, 160, 120))
    im.alpha_composite(lg.filter(ImageFilter.GaussianBlur(30)))
    # silhouette of Emre with phone inside the gap
    sil = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
    person(sil, gx + gap * 0.55, 900, 190, kit='keeper', expr='neutral', pose='phone', gloves=True, legs=True)
    a = np.array(sil); mask = a[..., 3] > 0
    a[mask, :3] = (70, 58, 44)
    sil = Image.fromarray(a)
    clip = Image.new('L', (SW, SH), 0); ImageDraw.Draw(clip).rectangle((gx, 200, gx + gap, 2300), fill=255)
    sil.putalpha(Image.fromarray(np.minimum(np.array(sil.getchannel('A')), np.array(clip))))
    im.alpha_composite(sil)
    # door leaf
    d.polygon([(gx - 520, 120), (gx, 200), (gx, 2300), (gx - 520, 2420)], fill=(110, 74, 48), outline=INK)
    d.line([(gx - 520, 120), (gx, 200), (gx, 2300), (gx - 520, 2420), (gx - 520, 120)], fill=INK, width=8)
    circ(d, gx - 70, 1300, 26, (210, 180, 80), 6)
    # your hand on the door
    capsule(d, (0, 1500), (gx - 80, 1420), 120, (30, 40, 70), 6)
    capsule(d, (gx - 200, 1440), (gx - 60, 1410), 90, SKIN, 6)
    circ(d, gx - 40, 1405, 62, SKIN, 6)
    return im

def bg_phone(t):
    im = vgrad((SW, SH), (40, 34, 30), (20, 18, 16)).convert('RGBA')
    d = ImageDraw.Draw(im)
    for k in range(9):
        circ(d, 200 + k * 160, 600 + (k % 3) * 300, 140, (70 + k * 4, 60, 50), 0)
    im = im.filter(ImageFilter.GaussianBlur(40)).convert('RGBA')
    d = ImageDraw.Draw(im)
    # glove holding phone
    px, py, pw, ph = SW / 2 - 300, 650, 600, 1150
    capsule(d, (SW / 2 + 520, SH + 100), (SW / 2 + 260, 1500), 330, (46, 160, 92), 8)
    d.rounded_rectangle((px, py, px + pw, py + ph), radius=70, fill=(24, 24, 28), outline=INK, width=10)
    d.rounded_rectangle((px + 26, py + 26, px + pw - 26, py + ph - 26), radius=50, fill=(36, 46, 70))
    f1, f2 = ImageFont.truetype(FONT_BOLD, 40), ImageFont.truetype(FONT_BLACK, 54)
    d.text((SW / 2, py + 210), 'BİLİNMEYEN NUMARA', font=f1, fill=(220, 225, 240), anchor='mm')
    secs = 47 + int(t)
    d.text((SW / 2, py + 290), f'00:{secs:02d}', font=f2, fill=(255, 255, 255), anchor='mm')
    circ(d, SW / 2, py + 520, 120, (90, 100, 130), 0)
    d.text((SW / 2, py + 520), '?', font=ImageFont.truetype(FONT_BLACK, 150), fill=(230, 230, 240), anchor='mm')
    circ(d, SW / 2, py + ph - 170, 80, (220, 50, 50), 0)
    d.line([(SW / 2 - 40, py + ph - 170), (SW / 2 + 40, py + ph - 170)], fill=(255, 255, 255), width=18)
    # gloved fingers over the phone edge
    capsule(d, (px - 40, py + 900), (px + 90, py + 760), 120, (250, 250, 250), 8)
    return im

def bg_stadium(t):
    im = vgrad((SW, SH), (14, 18, 34), (30, 36, 60)).convert('RGBA')
    d = ImageDraw.Draw(im)
    top, bot = 500, 1650
    d.rectangle((0, top, SW, bot), fill=(26, 26, 32))
    for x, f, c in CROWD:
        y = top + 40 + f * (bot - top - 80)
        r = 14 + 10 * f
        jump = 8 * max(0, math.sin(t * 8 + x * 0.05)) if c[0] > 150 else 0
        circ(d, x, y - jump, r, c, 0)
        d.rectangle((x - r * 1.1, y - jump + r * 0.8, x + r * 1.1, y - jump + r * 2.4), fill=tuple(int(v * 0.7) for v in c))
    for i, x in enumerate(range(0, SW, 120)):  # banner
        d.rectangle((x, 920, x + 120, 1080), fill=(240, 240, 240) if i % 2 == 0 else (16, 16, 18))
    d.text((SW / 2, 1000), '1903', font=ImageFont.truetype(FONT_BLACK, 150), fill=(255, 255, 255), anchor='mm', stroke_width=10, stroke_fill=INK)
    d.rectangle((0, bot, SW, SH), fill=(40, 130, 60))
    for k in range(8):
        y0 = bot + (SH - bot) * (k / 8) ** 1.4; y1 = bot + (SH - bot) * ((k + 1) / 8) ** 1.4
        if k % 2: d.rectangle((0, y0, SW, y1), fill=(48, 146, 70))
    d.line([(0, bot + 60), (SW, bot + 60)], fill=(240, 240, 240), width=8)
    gl = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    for cx in (220, SW - 220):
        gd.ellipse((cx - 260, 100, cx + 260, 420), fill=(255, 255, 230, 150))
        for i in range(4):
            for j in range(2): gd.rectangle((cx - 120 + i * 62, 220 + j * 50, cx - 80 + i * 62, 250 + j * 50), fill=(255, 255, 255, 255))
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(25)))
    im.alpha_composite(gl)
    # flares
    fl = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); fd = ImageDraw.Draw(fl)
    for k in range(7):
        x = (k * 211 + 90) % SW; y = top + 100 + (k * 173) % 700
        r = 16 + 5 * math.sin(t * 10 + k)
        fd.ellipse((x - r * 3, y - r * 3, x + r * 3, y + r * 3), fill=(255, 70, 40, 110))
        fd.ellipse((x - r * 0.6, y - r * 0.6, x + r * 0.6, y + r * 0.6), fill=(255, 240, 210, 255))
    im.alpha_composite(fl.filter(ImageFilter.GaussianBlur(8))); im.alpha_composite(fl)
    return im

def bg_hospital(t):
    im = vgrad((SW, SH), (196, 214, 214), (160, 180, 182)).convert('RGBA')
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1750, SW, SH), fill=(140, 150, 150))
    d.rectangle((140, 260, 640, 760), fill=(210, 230, 245), outline=INK, width=8)
    d.line([(390, 260), (390, 760)], fill=INK, width=6)
    # monitor
    mx, my = 1020, 420
    d.rounded_rectangle((mx, my, mx + 330, my + 240), radius=20, fill=(20, 26, 30), outline=INK, width=8)
    pts = []
    for k in range(60):
        xx = mx + 20 + k * 5
        ph = (k * 0.12 - t * 2.2) % 1.0
        yy = my + 130 - (90 if 0.45 < ph < 0.5 else (-40 if 0.5 <= ph < 0.54 else 0))
        pts.append((xx, yy))
    d.line(pts, fill=(80, 240, 120), width=6)
    # bed + mom
    d.rectangle((520, 1250, SW - 40, 1420), fill=(240, 240, 240), outline=INK, width=8)
    d.rectangle((520, 1420, 560, 1750), fill=(150, 150, 160)); d.rectangle((SW - 80, 1420, SW - 40, 1750), fill=(150, 150, 160))
    d.rounded_rectangle((560, 1120, 860, 1260), radius=40, fill=(250, 250, 250), outline=INK, width=6)
    head(d, 700, 1110, 120, expr='neutral', hair=(150, 140, 135), hair_style='long', blink=True)
    d.rounded_rectangle((760, 1180, SW - 60, 1300), radius=30, fill=(150, 190, 210), outline=INK, width=6)
    person(im, 330, 1080, 150, kit='keeper', expr='sad', pose='paper', legs=True, look=0.5)
    return im

def bg_coach(t, local, pages):
    im = bg_locker()
    person(im, 360, 760, 200, kit='coach', expr='angry', pose='point', hair=(180, 180, 185), hair_style='bald', t=t)
    person(im, 1040, 900, 210, kit='keeper', expr='sad' if local < pages[0]['t1'] - pages[0]['t0'] else 'shock', gloves=True, look=-0.6)
    # camera flashes
    fl = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); fd = ImageDraw.Draw(fl)
    for k in range(5):
        if int((t * 7 + k * 3.3)) % 5 == 0:
            x, y = 200 + (k * 331) % 1100, 300 + (k * 517) % 1600
            fd.ellipse((x - 120, y - 120, x + 120, y + 120), fill=(255, 255, 255, 170))
    im.alpha_composite(fl.filter(ImageFilter.GaussianBlur(25)))
    p2 = pages[1]['t0'] - pages[0]['t0'] if len(pages) > 1 else 99
    if local >= p2:  # prison bars drop
        k = ease((local - p2) / 0.35)
        bars = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); bd = ImageDraw.Draw(bars)
        off = -SH + SH * k
        for x in range(60, SW, 150):
            bd.rectangle((x, off, x + 46, off + SH), fill=(60, 64, 72, 255), outline=INK, width=6)
            bd.rectangle((x + 8, off, x + 18, off + SH), fill=(120, 126, 136, 255))
        bd.rectangle((0, off + 250, SW, off + 330), fill=(60, 64, 72, 255), outline=INK, width=6)
        im.alpha_composite(bars)
    return im

def bg_tunnel(t):
    im = Image.new('RGBA', (SW, SH), (30, 30, 34, 255))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((260, 300, SW - 260, 1500), radius=300, fill=(230, 240, 255))
    gl = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
    ImageDraw.Draw(gl).rounded_rectangle((160, 200, SW - 160, 1600), radius=320, fill=(200, 220, 255, 140))
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(60)))
    d = ImageDraw.Draw(im)
    d.rectangle((260, 1150, SW - 260, 1500), fill=(80, 170, 90))
    for x in range(0, SW, 140):
        d.line([(x, 0), (x, 300)], fill=(46, 46, 52), width=8)
    d.polygon([(0, SH), (SW, SH), (SW - 260, 1500), (260, 1500)], fill=(58, 58, 64))
    person(im, SW / 2, 1150, 230, kit='bjk', expr='worried', pose='armband', armband=True, blink=is_blink(t))
    return im

def bg_opens(t, local, pages):
    im = Image.new('RGBA', (SW, SH), (50, 38, 30, 255))
    d = ImageDraw.Draw(im)
    for x in range(0, SW, 90): d.line([(x, 0), (x, SH)], fill=(44, 34, 26), width=4)
    k = ease(local / 1.0)
    dx0, dx1 = 300, SW - 300
    d.rectangle((dx0, 300, dx1, 2350), fill=(255, 238, 180))
    gl = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
    ImageDraw.Draw(gl).rectangle((dx0 - 80, 220, dx1 + 80, 2430), fill=(255, 230, 160, 120))
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(50)))
    d = ImageDraw.Draw(im)
    p1 = pages[1]['t0'] - pages[0]['t0']; p2 = pages[2]['t0'] - pages[0]['t0']
    if local > 0.5:
        e = ease((local - 0.5) / 1.2)
        expr = 'smile' if local < p2 else 'happy'
        pose = 'down' if local < p2 else 'hug'
        R = 190 + 60 * e
        person(im, SW / 2, 1000 - 40 * e, R, kit='keeper', expr=expr, pose=pose, gloves=local > p1 - 0.2, blink=is_blink(t, 2), t=t)
    # door leaf swinging open
    w = (dx1 - dx0) * (1 - k)
    if w > 4:
        d.rectangle((dx0, 300, dx0 + w, 2350), fill=(100, 70, 46), outline=INK, width=8)
    d.rectangle((dx0 - 30, 270, dx1 + 30, 300), fill=(70, 50, 36))
    return im

def bg_face(t, expr='shock', bgk='corridor'):
    base = bg_corridor() if bgk == 'corridor' else bg_tunnel(t)
    base = base.filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    person(base, SW / 2, 900, 430, kit='bjk', expr=expr, pose='down', armband=True, legs=False, blink=is_blink(t, 1) and expr != 'shock')
    if expr == 'worried':  # sweat drop
        d = ImageDraw.Draw(base)
        y = 620 + (t * 120) % 300
        d.polygon([(SW / 2 + 330, y - 40), (SW / 2 + 305, y + 20), (SW / 2 + 355, y + 20)], fill=(180, 220, 255))
        circ(d, SW / 2 + 330, y + 22, 27, (180, 220, 255), 4)
    return base

def end_card(t):
    im = bg_stadium(t).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
    im.alpha_composite(Image.new('RGBA', (SW, SH), (8, 8, 12, 190)))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_BLACK, 118)
    k = ease(t / 0.4)
    d.text((SW / 2, 470 - 60 * (1 - k)), 'SEN OLSAN', font=f, fill=(255, 255, 255), anchor='mm')
    d.text((SW / 2, 600 - 60 * (1 - k)), 'NE YAPARDIN?', font=f, fill=LIME, anchor='mm')
    for i, (cx, col, title, sub) in enumerate(((SW / 2 - 330, (230, 50, 60), 'SÖYLE', 'hocaya her şeyi anlat'),
                                               (SW / 2 + 330, (245, 200, 40), 'SUS', 'sahaya çık'))):
        kk = ease((t - 0.3 - i * 0.2) / 0.4)
        if kk <= 0: continue
        pulse = 1 + 0.03 * math.sin(t * 5 + i * 3)
        w2, h2 = 270 * kk * pulse, 330 * kk * pulse
        cy = 1250
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), radius=40, fill=(30, 22, 26), outline=col, width=12)
        if kk > 0.6:
            if i == 0:
                d.rounded_rectangle((cx - 120, cy - 250, cx + 120, cy - 70), radius=36, fill=(240, 240, 240), outline=INK, width=6)
                d.polygon([(cx - 60, cy - 72), (cx - 20, cy - 72), (cx - 80, cy - 20)], fill=(240, 240, 240))
                d.text((cx, cy - 160), '!', font=ImageFont.truetype(FONT_BLACK, 140), fill=(230, 40, 50), anchor='mm')
            else:
                d.rounded_rectangle((cx - 150, cy - 220, cx + 150, cy - 100), radius=24, fill=(250, 210, 40), outline=INK, width=8)
                d.text((cx, cy - 160), 'C', font=ImageFont.truetype(FONT_BLACK, 100), fill=INK, anchor='mm')
            d.text((cx, cy + 60), title, font=ImageFont.truetype(FONT_BLACK, 120), fill=col, anchor='mm')
            d.text((cx, cy + 190), sub, font=ImageFont.truetype(FONT_BOLD, 44), fill=(235, 235, 235), anchor='mm')
    kv = ease((t - 0.7) / 0.3)
    if kv > 0:
        circ(d, SW / 2, 1250, 80 * kv, (245, 245, 245), 8)
        d.text((SW / 2, 1250), 'VS', font=ImageFont.truetype(FONT_BLACK, int(70 * kv) + 1), fill=INK, anchor='mm')
    kb = ease((t - 1.1) / 0.4)
    if kb > 0:
        d.text((SW / 2, 1780), 'YORUMLARA YAZ', font=ImageFont.truetype(FONT_BLACK, 86), fill=(255, 255, 255), anchor='mm')
        d.text((SW / 2, 1880), 've en yakın arkadaşına gönder', font=ImageFont.truetype(FONT_BOLD, 50), fill=(200, 200, 205), anchor='mm')
    return im

_cache = {}
def cached(key, fn):
    if key not in _cache: _cache[key] = fn()
    return _cache[key].copy()

def draw_scene(seg, t, local):
    sid = seg['sc']['id']; pages = seg['pages']
    if sid == 'locker':
        im = cached('locker', bg_locker)
        person(im, SW / 2 - 330, 820, 230, kit='keeper', expr='smile', gloves=False, blink=is_blink(t, 3), look=0.5)
        person(im, SW / 2 + 330, 800, 235, kit='bjk', expr='smile', armband=True, blink=is_blink(t))
        return im
    if sid == 'street':
        im = cached('street', bg_street)
        d = ImageDraw.Draw(im)
        hop = abs(math.sin(local * 5)) * 20
        person(im, 480, 1300 - hop, 95, kit='kid_red', expr='happy', pose='down', hair=(60, 40, 30), t=t)
        person(im, 980, 1300, 95, kit='kid_blue', expr='smile', pose='down', hair=(40, 30, 24), t=t)
        bx = 560 + (math.sin(local * 2.2) * 0.5 + 0.5) * 340
        by = 1860 - abs(math.sin(local * 4.4)) * 140
        circ(d, bx, by, 38, (245, 245, 245), 6)
        d.polygon([(bx - 12, by - 14), (bx + 12, by - 14), (bx + 18, by + 8), (bx, by + 20), (bx - 18, by + 8)], fill=INK)
        a = np.asarray(im.convert('RGB'), float)
        g = a.mean(axis=2, keepdims=True)
        sep = np.concatenate([g * 1.08 + 18, g * 0.95 + 8, g * 0.78], axis=2) * 0.6 + a * 0.4
        im = Image.fromarray(sep.clip(0, 255).astype(np.uint8)).convert('RGBA')
        return im
    if sid == 'corridor':
        im = cached('corridor', bg_corridor)
        p2 = pages[1]['t0'] - seg['t0']
        expr = 'neutral' if local < p2 + 0.5 else 'shock'
        bob = abs(math.sin(local * 5.5)) * 18 if local < p2 else 0
        person(im, SW / 2, 980 - bob, 260, kit='bjk', expr=expr, armband=True, blink=is_blink(t), look=0.8 if expr == 'shock' else 0, legs=True)
        return im
    if sid == 'door': return bg_door(local)
    if sid == 'phone': return bg_phone(local)
    if sid == 'shock': return bg_face(t, 'shock')
    if sid == 'stadium': return bg_stadium(t)
    if sid == 'hospital': return bg_hospital(t)
    if sid == 'coach': return bg_coach(t, local, pages)
    if sid == 'tunnel': return bg_tunnel(t)
    if sid == 'opens': return bg_opens(t, local, pages)
    if sid == 'face': return bg_face(t, 'worried', 'tunnel')
    if sid == 'end': return end_card(local)

# ============================================================ overlays (final resolution)
_wcache = {}
def word_img(text, state, size=60):
    key = (text, state, size)
    if key in _wcache: return _wcache[key]
    f = ImageFont.truetype(FONT_BLACK, size)
    col = {'done': (255, 255, 255), 'key': LIME, 'todo': (150, 150, 155)}[state]
    l, tt, r, b = f.getbbox(text, stroke_width=6)
    im = Image.new('RGBA', (r - l + 16, b - tt + 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((8 - l + 3, 8 - tt + 4), text, font=f, fill=(0, 0, 0, 160), stroke_width=6, stroke_fill=(0, 0, 0, 160))
    d.text((8 - l, 8 - tt), text, font=f, fill=col + (255,) if state != 'todo' else col + (215,), stroke_width=6, stroke_fill=(10, 10, 12, 255))
    im = im.resize((max(1, int(im.width * 0.8)), im.height), Image.LANCZOS)   # condensed look
    _wcache[key] = im
    return im

def draw_captions(fr, page, t):
    lines = page['lines']
    n_words = sum(len(l) for l in lines)
    size = 62 if max(len(' '.join(w for w, _ in l)) for l in lines) <= 18 else 54
    y = int(H * 0.66) - (len(lines) - 1) * size // 2
    idx = 0
    for l in lines:
        imgs = []
        for w, key in l:
            st = page['wt'][idx]
            if t >= st: state = 'key' if key else 'done'
            else: state = 'todo'
            im = word_img(w, state, size)
            pop = 1 + 0.18 * (1 - ease((t - st) / 0.14)) if t >= st else 1
            if pop > 1.001:
                im = im.resize((int(im.width * pop), int(im.height * pop)), Image.BILINEAR)
            imgs.append(im); idx += 1
        gap = int(size * 0.22)
        tw = sum(i.width for i in imgs) + gap * (len(imgs) - 1)
        x = (W - tw) // 2
        for im in imgs:
            fr.alpha_composite(im, (x, y - im.height // 2))
            x += im.width + gap
        y += int(size * 1.08)

def draw_hud(fr, hud, label, t, local):
    d = ImageDraw.Draw(fr)
    if hud:
        tm, sub = hud
        urgent = sub.endswith(' 1 DK') or sub.endswith(' 2 DK')
        blink = urgent and int(t * 2) % 2 == 0
        circ(d, 26, 34, 6, (230, 50, 50), 0)
        d.text((38, 34), 'KAPTAN', font=ImageFont.truetype(FONT_BOLD, 18), fill=(255, 255, 255), anchor='lm')
        d.text((20, 52), tm, font=ImageFont.truetype(FONT_BLACK, 50), fill=(240, 60, 60) if blink else (255, 255, 255),
               stroke_width=2, stroke_fill=(0, 0, 0))
        d.text((22, 112), sub, font=ImageFont.truetype(FONT_BOLD, 16), fill=(220, 220, 220), stroke_width=1, stroke_fill=(0, 0, 0))
    if label:
        f = ImageFont.truetype(FONT_BOLD, 18)
        tw = d.textlength(label, font=f)
        x0 = W / 2 - tw / 2 - 14
        d.rectangle((x0, 26, x0 + tw + 28, 56), fill=(40, 26, 20), outline=(180, 120, 60), width=2)
        d.text((W / 2, 41), label, font=f, fill=(235, 170, 90), anchor='mm')

def render_frame(n, out):
    t = n / FPS
    seg = next(s for s in TL if s['t0'] <= t < s['t1']) if t < TL[-1]['t1'] else TL[-1]
    local = t - seg['t0']
    sc = seg['sc']
    im = draw_scene(seg, t, local)
    z0, z1, fx, fy = sc['cam']
    dur = seg['t1'] - seg['t0']
    z = z0 + (z1 - z0) * smooth(local / dur)
    z *= 1 + 0.07 * (1 - ease(local / 0.25))          # punch-in on every cut
    cw, ch = SW / z, SH / z
    cx = min(max(fx * SW, cw / 2), SW - cw / 2); cy = min(max(fy * SH, ch / 2), SH - ch / 2)
    if sc.get('shake'):
        a = 26 * (1 - ease(local / 1.2))
        r = random.Random(n)
        cx = min(max(cx + r.uniform(-a, a), cw / 2), SW - cw / 2); cy = min(max(cy + r.uniform(-a, a), ch / 2), SH - ch / 2)
    fr = im.resize((W, H), Image.LANCZOS, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)).convert('RGBA')
    # vignette
    fr.alpha_composite(VIG)
    if sc['id'] == 'shock':
        fl = max(0.0, 1 - local / 0.25)
        if fl > 0: fr = Image.blend(fr, Image.new('RGBA', (W, H), (255, 255, 255, 255)), fl * 0.7)
    for p in seg['pages']:
        if p['t0'] <= t < p['t1']:
            draw_captions(fr, p, t)
    draw_hud(fr, sc['hud'], sc['label'], t, local)
    fade = (smooth(t / FADE_IN) if FADE_IN else 1.0) * (1 - smooth((t - (TOTAL - 0.4)) / 0.4))
    if fade < 1: fr = Image.blend(Image.new('RGBA', (W, H), (0, 0, 0, 255)), fr, fade)
    fr.convert('RGB').save(f'{out}/{n:05d}.jpg', quality=93)

def make_vig():
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    r = np.sqrt(((xx - W / 2) / (W * 0.8)) ** 2 + ((yy - H / 2) / (H * 0.75)) ** 2)
    a = (np.clip((r - 0.55) / 0.5, 0, 1) * 150).astype(np.uint8)
    return Image.merge('RGBA', [Image.new('L', (W, H), 0)] * 3 + [Image.fromarray(a)])
VIG = make_vig()

def _work(args):
    n, out = args
    render_frame(n, out)
    return n

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    if '--timeline' in sys.argv:
        print(json.dumps([dict(id=s['sc']['id'], t0=round(s['t0'], 2), t1=round(s['t1'], 2),
                               pages=[(round(p['t0'], 2), round(p['t1'], 2)) for p in s['pages']]) for s in TL]))
        print('TOTAL', round(TOTAL, 2), 'frames', NF)
        print('CUES', [(c[0], c[1], c[2], round(c[3], 2)) for c in CUES])
        sys.exit()
    if '--frames' in sys.argv:
        frames = [int(a) for a in sys.argv[sys.argv.index('--frames') + 1:]]
    else:
        frames = list(range(NF))
    jobs = 4
    with Pool(jobs) as pool:
        for _ in pool.imap_unordered(_work, [(n, out) for n in frames], chunksize=8):
            pass
    print('rendered', len(frames))
