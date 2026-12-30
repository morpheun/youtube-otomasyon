"""Duygulu anlatım: bütün bölüm tek seferde oynatılır (ElevenLabs v3 diyalog), sonra repliklere bölünür.
python3 oyun.py <bölüm> <çıktı klasörü> [stability]"""
import sys,os,json,base64,subprocess,urllib.request,urllib.error,wave
import numpy as np
E,D=sys.argv[1:3];os.makedirs(D,exist_ok=True);V={'A':'vegUHi0I1NqMhkd4JDYi','B':'33iogtsm4mmnKNXaL3Yu','N':'aEJD8mYP0nuof1XHShVY','R':'IuRRIAcbQK5AQk1XevPj'}  # B Kerem, A Tako, N Nazlı, R radyo
L=json.load(open(f'{E}/oyun.json'));R=f'{D}/tam.json'
if not os.path.exists(R):
    b=dict(model_id='eleven_v3',language_code='tr',settings=dict(stability=float(sys.argv[3]) if len(sys.argv)>3 else .5),inputs=[dict(text=t,voice_id=V[v]) for _,v,t in L])
    r=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128',data=json.dumps(b).encode(),headers={'xi-api-key':'proxy-injected','Content-Type':'application/json'})
    try:open(R,'wb').write(urllib.request.urlopen(r,timeout=200).read())
    except urllib.error.HTTPError as e:sys.exit(e.read().decode()[:600])
j=json.load(open(R));open(f'{D}/tam.mp3','wb').write(base64.b64decode(j['audio_base64']))
subprocess.run(['ffmpeg','-y','-v','error','-i',f'{D}/tam.mp3','-ar','44100','-ac','1',f'{D}/tam_.wav'],check=True)
print([k for k in j]);sg=j.get('voice_segments',[]);json.dump(sg,open(f'{D}/seg.json','w'))
for s in sg:print(L[s['dialogue_input_index']][0],round(s['start_time_seconds'],2),round(s['end_time_seconds'],2),L[s['dialogue_input_index']][2])
