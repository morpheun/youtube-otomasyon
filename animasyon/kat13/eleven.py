"""ElevenLabs anlatımı. python3 eleven.py <bölüm> <çıktı klasörü> [yeniden üretilecek no ...]  Sesleri zaman.json'daki sürelere oturtur."""
import sys,os,json,wave,subprocess,urllib.request
from concurrent.futures import ThreadPoolExecutor
E,D=sys.argv[1:3];ONLY=sys.argv[3:];os.makedirs(D,exist_ok=True)
A,B='vegUHi0I1NqMhkd4JDYi','33iogtsm4mmnKNXaL3Yu'  # anlatıcı Can Celikay, "sen"/ikiz Yunus Demir
L=json.load(open(f'{E}/replikler.json'));Z=json.load(open(f'{E}/zaman.json'));S={z['k']:z for z in Z.values() if isinstance(z,dict)}
def one(i):
    l=L[i];k=l['out'][:2];mp=f'{D}/{l["out"]}';v=B if k in('09','11') else A
    if not os.path.exists(mp) or k in ONLY:
        st=dict(stability=.3 if k=='09' else .4,similarity_boost=.8,style=.65 if k=='09' else .35,use_speaker_boost=True)
        b=dict(text=l['text'],model_id='eleven_multilingual_v2',voice_settings=st)
        if v==A:
            p=' '.join(x['text'] for x in L[max(0,i-2):i] if x['out'][:2] not in('09','11'))
            if p:b['previous_text']=p
        r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128',data=json.dumps(b).encode(),headers={'xi-api-key':'proxy-injected','Content-Type':'application/json'})
        open(mp,'wb').write(urllib.request.urlopen(r,timeout=120).read())
    w=mp[:-4]+'.wav';sil='silenceremove=start_periods=1:start_threshold=-42dB:stop_periods=-1:stop_duration=0.24:stop_threshold=-42dB'
    dur=lambda:(lambda q:q.getnframes()/44100)(wave.open(w))
    ff=lambda f:subprocess.run(['ffmpeg','-y','-v','error','-i',mp,'-af',f,'-ar','44100','-ac','1',w],check=True)
    ff(sil);d=dur();m=S[k]['t1']-S[k]['v']-.06;h=max(1,d/m)
    if h>1:ff(f'{sil},atempo={h:.4f}')
    return f'{k} {l["text"]}  süre {d:.2f} yer {m:.2f} hız {h:.2f}'
with ThreadPoolExecutor(3) as x:
    for r in x.map(one,range(len(L))):print(r)
