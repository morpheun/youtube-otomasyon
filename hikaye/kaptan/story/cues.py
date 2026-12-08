"""Join one episode's clips per voice into voN/{voice}_44.wav and write voN/cues.json (exact start/end per page).
usage: python3 cues.py N      optional epN_cut.json = {"page_key": seconds} trims a clip's tail (stray syllables)."""
import json, os, subprocess, sys, wave
import numpy as np
N = sys.argv[1]; SR = 44100
LINES = json.load(open(f'ep{N}_lines.json'))
CUT = json.load(open(f'ep{N}_cut.json')) if os.path.exists(f'ep{N}_cut.json') else {}
def dec(fn):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', fn, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(float) / 32768
def trim(x):
    e = np.convolve(np.abs(x), np.ones(441) / 441, mode='same'); thr = max(0.01, e.max() * 0.04)
    idx = np.where(e > thr)[0]
    return x[max(0, idx[0] - 600):min(len(x), idx[-1] + 2200)]
buf = {}; pages = {}; end = None
for key, src, text in LINES:
    x = dec(f"vo{N}/clips/{key.replace('|', '_')}.mp3")
    if key in CUT:
        x = x[:int(CUT[key] * SR)].copy(); f = int(0.03 * SR); x[-f:] *= np.linspace(1, 0, f)
    x = trim(x)
    b = buf.setdefault(src, []); t0 = sum(len(c) for c in b) / SR
    b.append(x); b.append(np.zeros(int(0.4 * SR)))
    seg = [src, round(t0 + 0.04, 3), round(t0 + len(x) / SR - 0.06, 3)]
    if key.startswith('end|'): end = [seg]
    else: pages[key] = [seg]
for src, b in buf.items():
    with wave.open(f'vo{N}/{src}_44.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(np.concatenate(b), -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(dict(pages=pages, end=end), open(f'vo{N}/cues.json', 'w'), indent=1)
print({k: round(sum(len(c) for c in v) / SR, 1) for k, v in buf.items()}, len(pages), 'pages')
