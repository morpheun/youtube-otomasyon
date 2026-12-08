"""Sound design for ep3 ('Suçu Üstlendin') + voice-over with ducking."""
import sys, wave
import numpy as np
_a = sys.argv[:]; sys.argv = [sys.argv[0], '/dev/null']
import ep3
B = ep3.B
SR = 44100; T = B.TOTAL; N = int(T * SR) + SR
t = np.arange(N) / SR
out = np.zeros(N)
rng = np.random.default_rng(2)
def lowpass(x, fc, order=2.0):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (f / fc) ** (2 * order)), len(x))
def bandpass(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * (1 / (1 + (f / hi) ** 4)) * (1 - 1 / (1 + (f / lo) ** 4)), len(x))
def add(sig, t0, g=1.0):
    i = int(t0 * SR)
    if i < 0: sig = sig[-i:]; i = 0
    if i >= N: return
    sig = sig[:N - i]; out[i:i + len(sig)] += sig * g
def sm(x, sec):
    k = max(1, int(sec * SR)); return np.convolve(x, np.ones(k) / k, mode='same')
segs = {s['sc']['id']: s for s in B.TL}
def pg(sid, i): return segs[sid]['pages'][i]['t0']
def kw(sid, i): return segs[sid]['t0'] + ep3.kw(segs[sid], i)

INT = dict(coach3=.8, blame=.9, emre3=.5, half2=.6, save_a=.7, save_b=.7, header=.8, equal=.8, penalty=1.0,
           party=.4, emremsg=.8, emreface=.85, bank=.9, face3=1.0, end=.5)
inten = np.zeros(N)
for s in B.TL: inten[int(s['t0'] * SR):int(s['t1'] * SR)] = INT[s['sc']['id']]
inten = sm(inten, 0.6)
drone = sum(g * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) for f, g in ((55, 1), (55.4, .6), (82.41, .5), (110, .3), (130.81, .25), (155.56, .12)))
drone *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.12 * t)
dmask = np.ones(N)
for sid in ('party',): dmask[int(segs[sid]['t0'] * SR):int(segs[sid]['t1'] * SR)] = 0.2
out += (drone * 0.11 + lowpass(rng.standard_normal(N), 400) * 0.03) * (0.35 + inten) * sm(dmask, 0.4)

def tone(f, d, decay=6):
    x = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * x) * np.exp(-x * decay)
def whistle(d=0.9):
    x = np.arange(int(d * SR)) / SR
    w = np.sin(2 * np.pi * (3100 + 120 * np.sin(2 * np.pi * 28 * x)) * x)
    e = np.minimum(1, x / 0.03) * np.minimum(1, (d - x) / 0.1); return w * e
def thump(f0=55):
    x = np.arange(int(0.22 * SR)) / SR; return np.sin(2 * np.pi * (f0 + 40 * np.exp(-x * 30)) * x) * np.exp(-x * 18)
def whoosh(d=0.45):
    x = np.arange(int(d * SR)) / SR; w = bandpass(rng.standard_normal(len(x)), 300, 5000) * np.sin(np.pi * x / d) ** 2
    return w / (np.abs(w).max() + 1e-9)
def boom(d=1.6):
    x = np.arange(int(d * SR)) / SR
    b = np.sin(2 * np.pi * (38 + 60 * np.exp(-x * 9)) * x) * np.exp(-x * 2.6) + lowpass(rng.standard_normal(len(x)), 300) * np.exp(-x * 7) * .5
    return b / np.abs(b).max()
def kick():
    x = np.arange(int(0.15 * SR)) / SR
    k = np.sin(2 * np.pi * (90 + 200 * np.exp(-x * 60)) * x) * np.exp(-x * 30) + rng.standard_normal(len(x)) * np.exp(-x * 80) * .4
    return k
def swish():
    x = np.arange(int(0.5 * SR)) / SR; s = bandpass(rng.standard_normal(len(x)), 2000, 8000) * np.exp(-x * 8); return s / np.abs(s).max()
def ding():
    return tone(1318.5, 0.5, 9) * 0.6 + np.concatenate([np.zeros(int(0.09 * SR)), tone(1760, 0.5, 8) * 0.6])[:int(0.5 * SR)]
def tick(f):
    x = np.arange(int(0.05 * SR)) / SR; return (np.sin(2 * np.pi * f * x) * .6 + rng.standard_normal(len(x)) * .4) * np.exp(-x * 140)


def catch():
    x = np.arange(int(0.18 * SR)) / SR
    return np.sin(2 * np.pi * (70 + 120 * np.exp(-x * 40)) * x) * np.exp(-x * 22) + bandpass(rng.standard_normal(len(x)), 200, 1500) * np.exp(-x * 50) * .6
def melody(notes, t0, t1, step, g, pan=0):
    tt = t0; i = 0
    while tt < t1 - 0.3:
        f = notes[i % len(notes)]; x = np.arange(int(1.0 * SR)) / SR
        add((np.sin(2 * np.pi * f * x) + .3 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 4), tt, g); tt += step; i += 1
def clap():
    x = np.arange(int(0.08 * SR)) / SR; c = bandpass(rng.standard_normal(len(x)), 800, 4000) * np.exp(-x * 45); return c / np.abs(c).max()

# ---- crowd bed + roars
crowd = bandpass(rng.standard_normal(N), 250, 2500); crowd /= np.abs(crowd).max()
cm = np.zeros(N)
for sid, g in (('half2', .7), ('save_a', .8), ('save_b', .8), ('header', .85), ('equal', .85), ('penalty', .5), ('party', .55), ('end', .15)):
    s = segs[sid]; cm[int(s['t0'] * SR):int(s['t1'] * SR)] = g
# hush before the penalty kick
pshot = segs['penalty']['t0'] + ep3.kw(segs['penalty'], 2) - 0.45
cm[int(pg('penalty', 1) * SR):int(pshot * SR)] = 0.18
roars = [(segs['save_a']['t0'] + ep3.kw(segs['save_a'], 0) - 0.2, 1.0), (segs['save_b']['t0'] + ep3.kw(segs['save_b'], 0) - 0.2, 1.0),
         (kw('header', 0) + 0.4, 1.4), (kw('header', 1), 1.0), (kw('equal', 1), 1.6), (pshot + 0.55, 2.0)]
for tr, g in roars:
    i0 = int(tr * SR); i1 = min(N, i0 + int(2.4 * SR)); cm[i0:i1] = np.maximum(cm[i0:i1], g * np.linspace(1, .6, i1 - i0))
cm = sm(cm, 0.25)
chant = lowpass((np.sin(2 * np.pi * 1.7 * t) > 0.5) * 1.0, 8)
out += crowd * cm * (0.75 + 0.35 * chant) * 0.24

# ---- locker room tension
add(boom(1.4), pg('coach3', 3) + 0.2, 0.5)
for sid, bpm in (('coach3', 96), ('blame', 104), ('emreface', 100), ('bank', 108), ('face3', 122)):
    s = segs[sid]; tt = s['t0'] + 0.1
    while tt < s['t1']:
        add(thump(), tt, .55); add(thump(48), tt + .17, .4); tt += 60 / bpm
for sid in ('coach3', 'bank', 'face3'):
    s = segs[sid]; tt = s['t0'] + .05; j = 0
    while tt < s['t1']:
        add(tick(2600 if j % 2 == 0 else 2000), tt, .13); tt += 0.45; j += 1
# sad music box for Emre, bright one for the party
melody([440, 523.25, 659.25, 523.25, 392, 493.88, 587.33, 493.88], segs['emre3']['t0'] + 0.2, segs['emre3']['t1'], 0.5, 0.07)
melody([523.25, 659.25, 783.99, 1046.5, 783.99, 659.25], segs['party']['t0'], segs['party']['t1'], 0.22, 0.06)
tt = segs['party']['t0']
while tt < segs['party']['t1']:
    add(clap(), tt, .25); add(clap(), tt + 0.3, .2); tt += 0.9

# ---- match
add(whistle(), segs['half2']['t0'] + 0.25, 0.22)
for sid in ('save_a', 'save_b'):
    sh = segs[sid]['t0'] + ep3.kw(segs[sid], 0) - 0.75
    add(kick(), sh, .8); add(catch(), sh + .55, .9)
hit = kw('header', 0)
add(kick(), hit - 1.0, .6); add(catch(), hit, .7); add(swish(), hit + .4, .45); add(boom(1.2), hit + .45, .55)
add(boom(1.2), kw('header', 1), .4)
add(kick(), segs['equal']['t0'] + 0.3, .8); add(boom(1.6), kw('equal', 1), .7)
add(whistle(0.5), pg('penalty', 1) + 0.2, .2)
s = segs['penalty']; tt = pg('penalty', 1)
while tt < pshot:
    add(thump(), tt, .7); add(thump(48), tt + .17, .5); tt += 60 / 130
add(kick(), pshot, .9); add(catch(), pshot + .55, 1.0); add(boom(2.0), pshot + .55, .8)

# ---- phones
add(ding(), kw('emremsg', 0) - 0.1, .32); add(boom(1.4), kw('emremsg', 0), .4)
def buzz(d=0.6):
    x = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * 150 * x) * (np.sin(2 * np.pi * 9 * x) > 0) * np.minimum(1, (d - x) / .05)
add(buzz(), kw('bank', 0) - 0.15, .35)
add(ding(), kw('bank', 1) - 0.2, .32)
add(boom(1.6), kw('bank', 3), .6)
# police siren far away on the last choice
s0, s1 = pg('face3', 2), segs['face3']['t1']
x = np.arange(int((s1 - s0) * SR)) / SR
sir = np.sin(2 * np.pi * np.cumsum(700 + 250 * np.sin(2 * np.pi * 0.6 * x)) / SR)
add(bandpass(sir, 400, 2000) * np.minimum(1, x / 0.8) * 0.5, s0, .12)

for s in B.TL[1:]: add(whoosh(), s['t0'] - 0.22, 0.3)
add(boom(2.0), segs['end']['t0'], 0.8)
x = np.arange(int(3.5 * SR)) / SR
add(sum(np.sin(2 * np.pi * f * x) for f in (220, 261.63, 329.63, 440)) / 4 * np.minimum(1, x / .05) * np.exp(-x * .5), segs['end']['t0'], 0.22)
def pop():
    x = np.arange(int(0.06 * SR)) / SR; return np.sin(2 * np.pi * (900 - 500 * x / .06) * x) * np.exp(-x * 60)
for s in B.TL:
    for p in s['pages']:
        i = 0
        for line in p['lines']:
            for w, key in line:
                if key: add(pop(), p['wt'][i], 0.18)
                i += 1

# voice + ducking
def load(fn):
    w = wave.open(fn); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
import os
SRC = {k: load(f'vo3/{k}_44.wav') for k in ('anlatici', 'emre', 'hoca') if os.path.exists(f'vo3/{k}_44.wav')}
GAIN = {'anlatici': 1.0, 'emre': 1.0, 'hoca': 1.0}
peaks = {k: np.percentile(np.abs(v), 99.5) for k, v in SRC.items()}
B.CUES[:] = [c for c in B.CUES if c[0] in SRC]
voice = np.zeros(N); vm = np.zeros(N)
for src, a, b, at in B.CUES:
    v = SRC[src][max(0, int((a - 0.04) * SR)):int((b + 0.08) * SR)].copy() / peaks[src] * 0.5
    f = int(0.012 * SR); v[:f] *= np.linspace(0, 1, f); v[-f:] *= np.linspace(1, 0, f)
    i = int((at - 0.04) * SR); v = v[:N - i]; voice[i:i + len(v)] += v * GAIN[src]; vm[i:i + len(v)] = 1
duck = 1 - 0.55 * sm(vm, 0.25)
out = out / np.abs(out).max() * 0.55 * duck
mix = out + voice
mix *= np.clip(np.minimum(t / 0.3, (T - t) / 0.6), 0, 1)
mix = np.tanh(mix * 1.1) / np.tanh(1.1); mix = mix / np.abs(mix).max() * 0.89
mix = mix[:int(T * SR)]
st = np.stack([mix, mix], 1)
with wave.open('ep3_audio.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
print('audio', round(T, 2))
