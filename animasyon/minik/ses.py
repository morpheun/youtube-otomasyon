"""Şut Hızı videosunun sesi. python3 ses.py <klip klasörü> <çıktı.wav>  (klipler yoksa ElevenLabs ile üretir)"""
import sys,os,json,wave,subprocess,urllib.request
import numpy as np
D,OUT=sys.argv[1:3];SR=44100;DUR=17;N=SR*DUR;os.makedirs(D,exist_ok=True);rng=np.random.default_rng(3)
A,B='vegUHi0I1NqMhkd4JDYi','QAABwpMjK3YR9pYW5FDO'  # anlatıcı, baba
L=[('kanca',A,'On bin kilometre şut!',.05,1.4),('on',A,'On!',1.6,.7),('tut',B,'Tut bakalım oğlum!',2.15,1.5),('yuz',A,'Yüz!',4.15,.7),('bin',A,'Bin!',6.95,.7),('onbin',A,'On bin!',10.35,1.0),('dunya',A,'Dünyayı dolaştı!',13.1,1.4),('baba',A,'Minik, babasını tuttu!',15.6,1.3)]
def clip(k,v,t):
    f=f'{D}/{k}.mp3'
    if not os.path.exists(f):
        r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128',data=json.dumps(dict(text=t,model_id='eleven_multilingual_v2',voice_settings=dict(stability=.3,similarity_boost=.8,style=.6))).encode(),headers={'xi-api-key':'proxy-injected','Content-Type':'application/json'})
        open(f,'wb').write(urllib.request.urlopen(r,timeout=90).read())
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True,check=True).stdout,np.int16)/32768
    i=np.where(abs(x)>.02)[0];x=x[max(0,i[0]-800):i[-1]+2500];return x/abs(x).max()
fx=np.zeros(N);vo=np.zeros(N);mu=np.zeros(N)
def add(b,s,t,g=1.):
    i=int(t*SR);s=s[:max(0,N-i)];b[i:i+len(s)]+=s*g
x_=lambda d:np.arange(int(d*SR))/SR
def bp(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR)+1e-6;return np.fft.irfft(X/(1+(f/hi)**4)/(1+(lo/f)**4),len(x))
nz=lambda d,lo,hi:(lambda y:y/abs(y).max())(bp(rng.standard_normal(int(d*SR)),lo,hi))
def kick(p=1):x=x_(.25*p+.1);return np.sin(2*np.pi*np.cumsum(50+160*np.exp(-x*45))/SR)*np.exp(-x*14/p)+nz(.25*p+.1,800,6000)*np.exp(-x*70)*.6
def boom(d=1.4):x=x_(d);return np.sin(2*np.pi*np.cumsum(34+90*np.exp(-x*9))/SR)*np.exp(-x*3)+nz(d,30,500)*np.exp(-x*5)*.8
def whoosh(d,lo=300,hi=4000):x=x_(d);return nz(d,lo,hi)*np.sin(np.pi*x/d)**2
def ding():x=x_(.6);y=np.sin(2*np.pi*1319*x)*np.exp(-x*8);z=np.sin(2*np.pi*1760*x)*np.exp(-x*7);y[4000:]+=z[:-4000];return y*.5
def boing(d=.6,f=170):x=x_(d);return np.sin(2*np.pi*np.cumsum(f+90*np.sin(2*np.pi*11*x)*np.exp(-x*3)+150*x)/SR)*np.exp(-x*5)
def slide(f0,f1,d):x=x_(d);return np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(x/d))/SR)*np.minimum(1,x*30)*np.minimum(1,(d-x)*15)
def crowd(d):x=x_(d);return nz(d,400,2600)*np.minimum(1,x*5)*np.exp(-x*.9)*(.8+.2*np.sin(x*40))
# 0 kanca
add(fx,boom(1.2),0,.8);add(fx,whoosh(1.5,150,2500),0,.7);add(fx,whoosh(.3,800,8000),1.3,.6)
# 10: 1.5 | 100: 4.1 | 1.000: 6.9
add(fx,kick(.5),1.86,.4)
for i in range(6):add(fx,kick(.25),2.0+i*.2,.10)
add(fx,slide(420,230,.55),2.5,.10);add(fx,kick(.4),3.27,.4);add(fx,ding(),3.42,.6)
add(fx,whoosh(.4),4.2,.3);add(fx,kick(1.2),4.65,.9);add(fx,whoosh(.35),4.62,.6);add(fx,kick(1),4.95,.9);add(fx,nz(.6,900,5000)*np.exp(-x_(.6)*5),5.0,.35);add(fx,ding(),5.82,.6)
add(fx,whoosh(.6,200,2000),6.95,.4);add(fx,boom(1.),7.6,.9);add(fx,kick(1.5),7.74,1);add(fx,slide(160,520,.9),7.85,.14);add(fx,boing(.7),8.8,.6);add(fx,whoosh(.25),8.8,.5);add(fx,kick(1),9.02,.9)
for i in range(6):add(fx,slide(1500+i%2*300,1900,.09),9.2+i*.14,.10)
add(fx,ding(),8.95,.5)
# 10.000: 10.3 şarj, 11.75 vuruş, 12.75 geçiş
x=x_(1.4);add(fx,np.sin(2*np.pi*np.cumsum(60+300*(x/1.4)**2)/SR)*(x/1.4)**1.5,10.35,.4);add(fx,nz(1.4,30,220)*(x/1.4),10.35,.7)
add(fx,boom(1.5),11.72,1.1);add(fx,kick(2),11.74,1);h=x_(.8);add(fx,(np.sin(2*np.pi*46*h)+.4*nz(.8,200,900))*np.minimum(1,(.8-h)*8),11.95,.3)
add(fx,whoosh(.5,300,7000),12.45,1);add(fx,boom(1.),12.76,.8);add(fx,slide(300,1100,.75),13.1,.10);add(fx,slide(1100,300,.75),13.85,.10);add(fx,whoosh(1.5,500,3000),13.05,.35)
add(fx,whoosh(.5,300,7000),14.5,.9);add(fx,boom(1.1),14.95,1);add(fx,slide(900,350,.5),15.0,.16);add(fx,kick(1.6),15.5,1);add(fx,boing(.6,140),15.52,.5);add(fx,crowd(1.45),15.52,.45)
for i,f in enumerate((523,659,784,1047)):
    q=x_(.5);add(fx,np.sign(np.sin(2*np.pi*f*q))*np.exp(-q*6),15.6+i*.1,.08)
# hafif, seviyeyle tizleşen ritim
for a,b,step,base in((1.5,4.1,.4,196),(4.1,6.9,.35,220),(6.9,10.3,.3,247),(10.3,11.7,.2,262)):
    t=a;i=0
    while t<b-.05:q=x_(.16);add(mu,np.sin(2*np.pi*base*(1,1.5,2,1.5)[i%4]*q)*np.exp(-q*16),t,.16);add(mu,nz(.05,5000,12000)*np.exp(-x_(.05)*70),t+step/2,.05);t+=step;i+=1
for k,v,t,s,m in L:
    y=clip(k,v,t);sp=len(y)/SR/m
    if sp>1:open(f'{D}/_.raw','wb').write((y*32000).astype(np.int16).tobytes());y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(SR),'-ac','1','-i',f'{D}/_.raw','-af',f'atempo={sp:.3f}','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16)/32768
    print(k,round(len(y)/SR,2),'hız',round(max(sp,1),2));add(vo,y,s,.95)
env=np.convolve(abs(vo),np.ones(4000)/4000,'same');mix=(fx*.55+mu)*(1-.55*np.minimum(1,env*7))+vo
mix=np.tanh(mix*1.1);mix[-900:]*=np.linspace(1,0,900)
w=wave.open(OUT,'wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((mix/abs(mix).max()*31000).astype(np.int16).tobytes());w.close()
