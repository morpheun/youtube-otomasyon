"""ElevenLabs voice clips for one episode, one clip per caption page.
usage: python3 tts.py N [key ...]   (reads epN_lines.json = [[page_key, voice, text], ...]; writes voN/clips/*.mp3)
Passing page keys regenerates only those. The API key is injected by the network proxy (header xi-api-key)."""
import json, os, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
N = sys.argv[1]; ONLY = set(sys.argv[2:])
V = {'anlatici': 'vegUHi0I1NqMhkd4JDYi',   # Can Celikay
     'emre': '33iogtsm4mmnKNXaL3Yu',       # Yunus Demir
     'hoca': 'QAABwpMjK3YR9pYW5FDO'}       # Recep Sağlık
SET = {'anlatici': dict(stability=0.45, similarity_boost=0.8, style=0.25, use_speaker_boost=True),
       'emre': dict(stability=0.35, similarity_boost=0.8, style=0.45, use_speaker_boost=True),
       'hoca': dict(stability=0.3, similarity_boost=0.8, style=0.6, use_speaker_boost=True)}
LINES = json.load(open(f'ep{N}_lines.json'))
os.makedirs(f'vo{N}/clips', exist_ok=True)
def gen(i):
    key, src, text = LINES[i]
    fn = f"vo{N}/clips/{key.replace('|', '_')}.mp3"
    if os.path.exists(fn) and key not in ONLY: return key, 'cached'
    if ONLY and key not in ONLY: return key, 'skip'
    prev = ' '.join(l[2] for l in LINES[max(0, i - 2):i] if l[1] == src)
    nxt = ' '.join(l[2] for l in LINES[i + 1:i + 3] if l[1] == src)
    body = dict(text=text, model_id='eleven_multilingual_v2', voice_settings=SET[src], language_code='tr')
    if prev: body['previous_text'] = prev
    if nxt: body['next_text'] = nxt
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{V[src]}?output_format=mp3_44100_128",
                                 data=json.dumps(body).encode(), headers={'xi-api-key': 'proxy-injected', 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=120) as r: open(fn, 'wb').write(r.read())
    except urllib.error.HTTPError as e:
        return key, 'ERR ' + e.read().decode()[:300]
    return key, 'ok'
with ThreadPoolExecutor(3) as ex:
    for k, s in ex.map(gen, range(len(LINES))): print(k, s)
