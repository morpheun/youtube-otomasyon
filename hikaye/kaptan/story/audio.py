"""Synthesised sound design for story.py: drone, clock ticks, heartbeat, whooshes, booms, crowd."""
import sys, wave, math
import numpy as np
sys.argv = [sys.argv[0], '/dev/null', '--noop']
import story

SR = 44100
T = story.TOTAL
N = int(T * SR) + SR
t = np.arange(N) / SR
out = np.zeros((N, 2))
rng = np.random.default_rng(1903)

def lowpass(x, fc, order=2.0):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (f / fc) ** (2 * order)), len(x))

def bandpass(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / (1 + (f / hi) ** 4) * (1 - 1 / (1 + (f / lo) ** 4))
    return np.fft.irfft(X * g, len(x))

def add(sig, t0, gain=1.0, pan=0.0):
    i = int(t0 * SR)
    if i >= N: return
    sig = sig[: N - i]
    l, r = gain * (1 - max(0, pan)), gain * (1 + min(0, pan))
    out[i:i + len(sig), 0] += sig * l
    out[i:i + len(sig), 1] += sig * r

def env(n, a, d):
    e = np.ones(n); ai = int(a * SR); di = int(d * SR)
    if ai: e[:ai] = np.linspace(0, 1, ai)
    if di: e[-di:] *= np.linspace(1, 0, di)
    return e

segs = {s['sc']['id']: s for s in story.TL}
INT = dict(locker=0.35, street=0.25, corridor=0.55, door=0.75, phone=0.85, shock=1.0, stadium=0.8,
           hospital=0.5, coach=0.9, tunnel=0.85, opens=0.6, face=1.0, end=0.55)

# ---- intensity curve (smoothed per scene)
inten = np.zeros(N)
for s in story.TL:
    a, b = int(s['t0'] * SR), int(s['t1'] * SR)
    inten[a:b] = INT[s['sc']['id']]
k = int(0.6 * SR)
inten = np.convolve(inten, np.ones(k) / k, mode='same')

# ---- drone: A minor, slowly breathing
drone = np.zeros(N)
for f, g in ((55, 1.0), (55.3, 0.6), (82.41, 0.55), (110, 0.35), (130.81, 0.25), (164.81, 0.12)):
    drone += g * np.sin(2 * np.pi * f * t + rng.uniform(0, 6))
drone *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t)
air = lowpass(rng.standard_normal(N), 400) * 0.6
drone = (drone * 0.11 + air * 0.05) * (0.35 + inten)
out[:, 0] += drone; out[:, 1] += drone * 0.97

# ---- warm music-box melody for the 2007 flashback
s = segs['street']
notes = [523.25, 659.25, 783.99, 659.25, 587.33, 698.46, 880.0, 698.46]
tt = s['t0'] + 0.2; i = 0
while tt < s['t1'] - 0.3:
    f = notes[i % len(notes)]; n = int(0.9 * SR); x = np.arange(n) / SR
    tone = (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(2 * np.pi * 2 * f * x)) * np.exp(-x * 4.5)
    add(tone, tt, 0.09, pan=0.2 if i % 2 else -0.2)
    tt += 0.42; i += 1

# ---- clock ticks
def tick(freq):
    n = int(0.05 * SR); x = np.arange(n) / SR
    return (np.sin(2 * np.pi * freq * x) * 0.6 + rng.standard_normal(n) * 0.4) * np.exp(-x * 140)
for sg in story.TL:
    sid = sg['sc']['id']
    if sid in ('street', 'hospital', 'end'): continue
    step = 0.5 if INT[sid] < 0.8 else 0.4
    tt = sg['t0'] + 0.05; j = 0
    while tt < sg['t1']:
        add(tick(2600 if j % 2 == 0 else 2000), tt, 0.16, pan=-0.3)
        tt += step; j += 1

# ---- heartbeat
def thump(f0=55):
    n = int(0.22 * SR); x = np.arange(n) / SR
    return np.sin(2 * np.pi * (f0 + 40 * np.exp(-x * 30)) * x) * np.exp(-x * 18)
for sid, bpm in (('door', 88), ('phone', 96), ('shock', 110), ('coach', 100), ('face', 118)):
    sg = segs[sid]; tt = sg['t0'] + 0.1
    while tt < sg['t1']:
        add(thump(), tt, 0.55); add(thump(48), tt + 0.17, 0.4)
        tt += 60 / bpm

# ---- hospital monitor beep
sg = segs['hospital']; tt = sg['t0'] + 0.2
while tt < sg['t1']:
    n = int(0.09 * SR); x = np.arange(n) / SR
    add(np.sin(2 * np.pi * 1046 * x) * env(n, 0.005, 0.02), tt, 0.12, pan=0.4)
    tt += 1 / 2.2

# ---- crowd (stadium, tunnel, end)
crowd = bandpass(rng.standard_normal(N), 250, 2500)
crowd /= np.abs(crowd).max()
cmask = np.zeros(N)
for sid, g in (('stadium', 1.0), ('tunnel', 0.55), ('end', 0.25)):
    sg = segs[sid]; cmask[int(sg['t0'] * SR):int(sg['t1'] * SR)] = g
k = int(0.3 * SR); cmask = np.convolve(cmask, np.ones(k) / k, mode='same')
crowd_sig = crowd * cmask * (0.7 + 0.3 * np.sin(2 * np.pi * 0.9 * t)) * 0.22
# chant-ish rhythmic swell in the stadium
chant = (np.sin(2 * np.pi * 1.6 * t) > 0.6) * 1.0
crowd_sig *= 1 + 0.5 * lowpass(chant, 8)
out[:, 0] += crowd_sig; out[:, 1] += np.roll(crowd_sig, 300)

# ---- whoosh on every cut, booms on the key moments
def whoosh(d=0.45):
    n = int(d * SR); x = np.arange(n) / SR
    w = rng.standard_normal(n)
    w = bandpass(w, 300, 5000) * np.sin(np.pi * x / d) ** 2
    return w / (np.abs(w).max() + 1e-9)
def boom(d=1.6):
    n = int(d * SR); x = np.arange(n) / SR
    b = np.sin(2 * np.pi * (38 + 60 * np.exp(-x * 9)) * x) * np.exp(-x * 2.6)
    b += lowpass(rng.standard_normal(n), 300) * np.exp(-x * 7) * 0.5
    return b / np.abs(b).max()
for sg in story.TL[1:]:
    add(whoosh(), sg['t0'] - 0.22, 0.32)
add(boom(), segs['shock']['t0'], 0.95)
add(boom(1.2), segs['coach']['pages'][1]['t0'], 0.7)        # prison bars drop
add(boom(2.0), segs['end']['t0'], 0.8)
# metallic clang for the bars
n = int(0.8 * SR); x = np.arange(n) / SR
clang = sum(np.sin(2 * np.pi * f * x) for f in (523, 811, 1307, 1999)) * np.exp(-x * 6) / 4
add(clang, segs['coach']['pages'][1]['t0'] + 0.3, 0.35)

# ---- soft pop on every keyword reveal
def pop():
    n = int(0.06 * SR); x = np.arange(n) / SR
    return np.sin(2 * np.pi * (900 - 500 * x / 0.06) * x) * np.exp(-x * 60)
for sg in story.TL:
    for p in sg['pages']:
        idx = 0
        for line in p['lines']:
            for w, key in line:
                if key: add(pop(), p['wt'][idx], 0.18)
                idx += 1

# ---- end sting: minor chord swell
sg = segs['end']; n = int(3.5 * SR); x = np.arange(n) / SR
chord = sum(np.sin(2 * np.pi * f * x) for f in (220, 261.63, 329.63, 440)) / 4
add(chord * env(n, 0.05, 2.5) * np.exp(-x * 0.4), sg['t0'], 0.22)

# ---- voice-over + ducking
def load(fn):
    w = wave.open(fn); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    return x
SRC = {k: load(f'vo/{k}_44.wav') for k in ('anlatici', 'emre')}
voice = np.zeros(N); vmask = np.zeros(N)
for src, a, b, at in story.CUES:
    x = SRC[src][max(0, int((a - 0.04) * SR)):int((b + 0.08) * SR)].copy()
    f = int(0.012 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    if src == 'emre':
        x = x * 1.0
    i = int((at - 0.04) * SR); x = x[:N - i]
    voice[i:i + len(x)] += x; vmask[i:i + len(x)] = 1
k = int(0.25 * SR); vmask = np.convolve(vmask, np.ones(k) / k, mode='same')
duck = 1 - 0.55 * vmask
bg_peak = np.abs(out).max()
out = out / bg_peak * 0.55 * duck[:, None]
voice = voice / (np.abs(voice).max() + 1e-9) * 0.95
# phone voice of Emre: band-limited "telephone" colour for the two call lines
tel = np.zeros(N)
for src, a, b, at in story.CUES:
    if src == 'emre' and a < 3.6:
        i0, i1 = int((at - 0.05) * SR), int((at + (b - a) + 0.1) * SR)
        seg = voice[i0:i1].copy(); voice[i0:i1] = 0
        tel[i0:i1] = bandpass(seg, 350, 3200) * 1.6
voice = voice + tel
out[:, 0] += voice; out[:, 1] += voice

# ---- master
out *= np.clip(np.minimum(t / 0.3, (T - t) / 0.6), 0, 1)[:, None]
out = np.tanh(out * 1.1) / np.tanh(1.1)
out = out / np.abs(out).max() * 0.89
out = out[: int(T * SR)]
with wave.open(sys.stdout.buffer if False else 'story_audio.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype(np.int16).tobytes())
print('audio', round(T, 2), 's')
