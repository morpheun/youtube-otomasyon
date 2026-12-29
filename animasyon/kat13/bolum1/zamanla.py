import json,subprocess,wave,numpy as np
import sys
S=sys.argv[1]+"/";SR=44100  # oyun.py çıktı klasörü; stt.json = scribe_v1 dökümü
w=wave.open(S+'tam_.wav');y=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
W=[(a['text'],a['start'],a['end'])for a in json.load(open(S+'stt.json'))['words'] if a['type']=='word']
e=np.sqrt(np.convolve(y**2,np.ones(2205)/2205,'same'))
print('kanca boşluk enerjisi',[(round(t,2),round(float(e[int(t*SR)]),4))for t in np.arange(.9,2.35,.1)])
# kancadaki en sessiz 0,4 sn'yi çıkar
r=[(e[int(t*SR):int((t+.4)*SR)].mean(),t)for t in np.arange(.95,1.85,.02)];q=min(r)[1];c=.4;T=1.05
f=int(.02*SR);a=y[:int(q*SR)].copy();b=y[int((q+c)*SR):].copy();a[-f:]*=np.linspace(1,0,f);b[:f]*=np.linspace(0,1,f);y=np.concatenate([a,b])
m=lambda t:round((t-(c if t>q else 0))/T,3)
s=[(x,m(a),m(b))for x,a,b in W]
# replik düzeyleri: fısıltıyı kısmen yükselt
seg=json.load(open(S+'seg.json'));g=np.ones(len(y));tg=.11
for z in seg:
    i,j=[int((v-(c if v>q else 0))*SR)for v in(z['start_time_seconds'],z['end_time_seconds'])];p=y[i:j];k=np.sqrt((p[abs(p)>.01]**2).mean());g[i:j]=(tg/k)**.65;print(z['dialogue_input_index']+1,'düzey',round(float(k),3),'kazanç',round(float(g[i]),2))
g=np.convolve(np.pad(g,2000,'edge'),np.ones(4001)/4001,'valid')[:len(y)];y=np.clip(y*g,-1,1)
o=wave.open(S+'a.wav','wb');o.setparams((1,2,SR,0,'NONE',''));o.writeframes((y*32000).astype(np.int16).tobytes());o.close()
subprocess.run(['ffmpeg','-y','-v','error','-i',S+'a.wav','-af',f'atempo={T},highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=140:makeup=1.6,alimiter=limit=0.9','-ar','44100','-ac','1',S+'anlatim.wav'],check=True)
I=dict(kanca=0,giris=5,bas=12,gec=16,say=20,bina=23,onuc=27,acil=28,ikiz=33,tel=37,mesaj=44,halat=49,secim=53,yaz=58);
Y=dict(kanca=2,giris=8,bas=14,gec=18,acil=30,ikiz=35,tel=41,mesaj=46,halat=51,secim=56)
lead=dict(giris=.12,bas=.12,gec=.1,say=.3,bina=.08,onuc=.62,acil=.5,ikiz=.12,tel=.25,mesaj=.5,halat=.15,secim=.2,yaz=.1)
K=list(I);Z={}
for k in K:Z[k]=dict(v=s[I[k]][1],t0=0 if k=='kanca' else round(s[I[k]][1]-lead[k],3),ilk=s[I[k]][0])
for a,b in zip(K,K[1:]):Z[a]['t1']=Z[b]['t0']
D=round(s[-1][2]+1.55,3);Z['yaz']['t1']=D
for k,i in Y.items():Z[k]['y2']=s[i][1];Z[k]['iki']=s[i][0]
Z['say']['n']=[Z['say']['t0'],round(s[21][1]-.05,3),round(s[22][1]-.05,3)];Z['DUR']=D
json.dump(Z,open('bolum1/zaman.json','w'),indent=0,ensure_ascii=False)
for k,z in Z.items():print(k,z)
