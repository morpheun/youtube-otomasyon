"""Sound design for ep8 FINAL (Doğruyu Söyledin) + voice-over with ducking."""
import sys, wave
import numpy as np
_a = sys.argv[:]; sys.argv = [sys.argv[0], '/dev/null']
import ep3, ep8f
B = ep8f.B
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

INT = dict(statement=.6, verdict=.7, cctv=.8, msg8=.9, door=.75, confess=.6, verdict2=.55, final=.5, end=.5)
inten = np.zeros(N)
for s in B.TL: inten[int(s['t0'] * SR):int(s['t1'] * SR)] = INT[s['sc']['id']]
inten = sm(inten, 0.6)
drone = sum(g * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) for f, g in ((55, 1), (55.4, .6), (82.41, .5), (110, .3), (130.81, .25), (155.56, .12)))
drone *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.12 * t)
out += (drone * 0.11 + lowpass(rng.standard_normal(N), 400) * 0.03) * (0.35 + inten)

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


def melody(notes, t0, t1, step, g):
    tt = t0; i = 0
    while tt < t1 - 0.3:
        f = notes[i % len(notes)]; x = np.arange(int(1.0 * SR)) / SR
        add((np.sin(2 * np.pi * f * x) + .3 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 4), tt, g); tt += step; i += 1
def buzz(d=0.6):
    x = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * 150 * x) * (np.sin(2 * np.pi * 9 * x) > 0) * np.minimum(1, (d - x) / .05)
def shutter():
    x = np.arange(int(0.12 * SR)) / SR; c = bandpass(rng.standard_normal(len(x)), 1500, 7000) * (np.exp(-x * 80) + 0.6 * np.exp(-np.maximum(0, x - 0.06) * 80) * (x > 0.06))
    return c / np.abs(c).max()
def engine(d):
    x = np.arange(int(d * SR)) / SR
    e = sum(np.sin(2 * np.pi * f * x + rng.uniform(0, 6)) for f in (38, 76, 114)) * (0.8 + 0.2 * np.sin(2 * np.pi * 7 * x))
    return lowpass(e, 300) / 3


def chirp():
    x = np.arange(int(0.12 * SR)) / SR; return np.sin(2 * np.pi * (3200 + 1800 * x / 0.12) * x) * np.sin(np.pi * x / 0.12)
def steps(t0, t1, rate=6.5):
    tt = t0
    while tt < t1:
        x = np.arange(int(0.06 * SR)) / SR
        add(lowpass(rng.standard_normal(len(x)), 900) * np.exp(-x * 60), tt, .5); tt += 1 / rate
amb = lowpass(rng.standard_normal(N), 250); amb /= np.abs(amb).max()
am = np.zeros(N)
for sid, g in (('statement', .25), ('verdict', .25), ('cctv', .3), ('msg8', .3), ('door', .4), ('confess', .25), ('verdict2', .25)):
    am[int(segs[sid]['t0'] * SR):int(segs[sid]['t1'] * SR)] = g
out += amb * sm(am, .4) * 0.22
add(boom(1.6), 0.0, .7)                                                      # hook hit on frame 1
s_ = segs['statement']; tt = s_['t0'] + 0.2
for k in range(12): add(tick(2400), tt + k * 0.11, .06)                      # pen scratching
add(boom(1.6), kw('statement', 1), .5)
add(thump(45), kw('verdict', 0) - 0.05, 1.0); add(boom(1.2), kw('verdict', 0), .45)   # stamp
add(buzz(), kw('cctv', 0) - 0.3, .35)
add(ding(), kw('cctv', 0) - 0.1, .3)
add(boom(1.8), kw('cctv', 1), .6)
add(ding(), kw('msg8', 1) - 0.7, .28)
add(boom(1.6), kw('msg8', 0), .5)
for sid, bpm in (('cctv', 100), ('msg8', 112), ('door', 124)):
    s_ = segs[sid]; tt = s_['t0'] + 0.1
    while tt < s_['t1']:
        add(thump(), tt, .55); add(thump(48), tt + .17, .4); tt += 60 / bpm
s_ = segs['msg8']; tt = s_['t0'] + .05; j = 0
while tt < s_['t1']:
    add(tick(2600 if j % 2 == 0 else 2000), tt, .13); tt += 0.45; j += 1
for k in range(4): add(thump(70), segs['door']['t0'] + 0.4 + k * 0.55, .35)   # footsteps on stairs
add(boom(1.4), kw('confess', 0), .4)
for i in range(3): add(ding(), kw('confess', 0) + 0.3 + i * 0.55, .2)        # memories pop
add(swish(), kw('verdict2', 0) - 0.05, .4)                                    # strike-through
add(thump(45), kw('verdict2', 0) + 0.3, .9)                                    # İPTAL stamp
add(thump(45), kw('verdict2', 1) - 0.05, 1.0); add(boom(1.2), kw('verdict2', 1), .4)
melody([440, 523.25, 659.25, 523.25, 392, 493.88, 587.33, 493.88], segs['confess']['t0'] + 1.6, segs['verdict2']['t1'], 0.55, 0.05)
melody([523.25, 659.25, 783.99, 659.25, 587.33, 698.46, 880, 783.99], segs['final']['t0'], segs['end']['t1'] - 0.3, 0.5, 0.08)
for k in range(5): add(swish(), segs['final']['t0'] + k * 0.25, .12)   # crowd/confetti
crowd = bandpass(rng.standard_normal(N), 300, 3000); crowd /= np.abs(crowd).max()
cm = np.zeros(N); cm[int(segs['final']['t0'] * SR):int(segs['final']['t1'] * SR)] = 1
out += crowd * sm(cm, .6) * 0.12
for s_ in B.TL[1:]: add(whoosh(), s_['t0'] - 0.22, 0.3)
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
SRC = {k: load(f'vo8f/{k}_44.wav') for k in ('anlatici', 'emre', 'hoca') if os.path.exists(f'vo8f/{k}_44.wav')}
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
mix *= np.clip(np.minimum(t / 0.01, (T - t) / 0.6), 0, 1)
mix = np.tanh(mix * 1.1) / np.tanh(1.1); mix = mix / np.abs(mix).max() * 0.89
mix = mix[:int(T * SR)]
st = np.stack([mix, mix], 1)
with wave.open('ep8f_audio.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
print('audio', round(T, 2))
