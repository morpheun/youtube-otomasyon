"""Tek parça kaydı repliklere böler, bölüm zamanına yerleştirir; ağız hareketi ve kelime zamanlarını yazar.
python3 anlatim.py <bölüm klasörü> <oyun.py çıktı klasörü>
yer.json: DUR ve K=[ad, konuşan, kayıttaki baş, son, bölümdeki yer]"""
import sys,json,wave,os
import numpy as np
H,D=sys.argv[1:3];SR=44100
w=wave.open(D+'/tam_.wav');y=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
# ad, konuşan, kayıttaki baş, son, bölümdeki yer
Y=json.load(open(H+'/yer.json'));K=Y['K'];DUR=Y['DUR'];o=np.zeros(int(DUR*SR));Z={'DUR':DUR};W=[a for a in json.load(open(D+'/stt.json'))['words'] if a['type']=='word']
for k,v,a,b,t in K:
    s=y[int(a*SR):int(b*SR)].copy();f=int(.012*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);r=np.sqrt((s[abs(s)>.01]**2).mean());s*=(.13/r)**.75
    if v=='R':  # radyo hoparlörü
        F=np.fft.rfft(s);q=np.fft.rfftfreq(len(s),1/SR);s=np.tanh(np.fft.irfft(F*(q>380)*(q<3400),len(s))*3.2)*.42
    i=int(t*SR);o[i:i+len(s)]+=s;Z[k]=dict(t=t,s=round(t+b-a,3),v=v,w=[[x['text'].strip('.,?!'),round(x['start']-a+t,3)] for x in W if a-.02<=x['start']<b])
e=np.sqrt(np.convolve(o**2,np.ones(1500)/1500,'same'));Z['agiz']=[round(float(min(1,e[min(len(e)-1,int(i/30*SR))]/.2)),2) for i in range(int(DUR*30)+1)]
json.dump(Z,open(H+'/zaman.json','w'),ensure_ascii=False);np.save(D+'/anlatim.npy',o)
for k,z in Z.items():
    if isinstance(z,dict):print(k,z['t'],z['s'],z['w'])
