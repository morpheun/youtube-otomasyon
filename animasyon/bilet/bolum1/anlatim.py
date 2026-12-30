"""Tek parça kaydı repliklere böler, bölüm zamanına yerleştirir; ağız hareketi ve kelime zamanlarını yazar.
python3 anlatim.py <oyun.py çıktı klasörü>"""
import sys,json,wave,os
import numpy as np
D=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));SR=44100
w=wave.open(D+'/tam_.wav');y=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
# ad, konuşan, kayıttaki baş, son, bölümdeki yer
K=[('cati','K',.08,2.78,.08),('once','K',3.55,6.22,3.1),('ev','T',6.75,10.34,5.95),('yaz','N',10.55,11.5,9.6),('pecete','K',12.05,16.02,10.8),('soz','T',16.15,17.62,14.85),('cay','N',18.25,19.82,16.5),('kapti','K',20.14,21.66,18.15),('radyo','R',21.9,28.05,19.95),('elim','K',28.42,31.98,26.25),('sende','T',32.6,34.2,30.05),('bos','K',34.6,35.6,32.75),('yalan','K',35.82,37.2,34.3)]
DUR=37.0;o=np.zeros(int(DUR*SR));Z={'DUR':DUR};W=[a for a in json.load(open(D+'/stt.json'))['words'] if a['type']=='word']
for k,v,a,b,t in K:
    s=y[int(a*SR):int(b*SR)].copy();f=int(.012*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);r=np.sqrt((s[abs(s)>.01]**2).mean());s*=(.13/r)**.75
    if v=='R':  # radyo hoparlörü
        F=np.fft.rfft(s);q=np.fft.rfftfreq(len(s),1/SR);s=np.tanh(np.fft.irfft(F*(q>380)*(q<3400),len(s))*3.2)*.42
    i=int(t*SR);o[i:i+len(s)]+=s;Z[k]=dict(t=t,s=round(t+b-a,3),v=v,w=[[x['text'].strip('.,?!'),round(x['start']-a+t,3)] for x in W if a-.02<=x['start']<b])
e=np.sqrt(np.convolve(o**2,np.ones(1500)/1500,'same'));Z['agiz']=[round(float(min(1,e[min(len(e)-1,int(i/30*SR))]/.2)),2) for i in range(int(DUR*30)+1)]
json.dump(Z,open(H+'/zaman.json','w'),ensure_ascii=False);np.save(D+'/anlatim.npy',o)
for k,z in Z.items():
    if isinstance(z,dict):print(k,z['t'],z['s'],z['w'])
