"""BİLET bölüm 1: müzik + efekt (hepsi sentez) + anlatım. python3 ses.py <oyun klasörü> <çıktı.wav>"""
import sys,json,wave,os
import numpy as np
D,OUT=sys.argv[1:3];Z=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zaman.json')));SR=44100;DUR=Z['DUR'];N=int(SR*DUR);rng=np.random.default_rng(7)
fx=np.zeros(N);mu=np.zeros(N);X=lambda d:np.arange(int(d*SR))/SR;w=lambda k,i:Z[k]['w'][i][1]
def add(b,s,t,g=1.):
    i=int(t*SR);s=s[:max(0,N-i)];b[i:i+len(s)]+=s*g
def nz(d,lo,hi):
    y=rng.standard_normal(int(d*SR));F=np.fft.rfft(y);f=np.fft.rfftfreq(len(y),1/SR)+1e-6;y=np.fft.irfft(F/(1+(f/hi)**4)/(1+(lo/f)**4),len(y));return y/abs(y).max()
sw=lambda f:np.sin(2*np.pi*np.cumsum(f)/SR)
def tel(f,d=1.1,par=.5):  # tel çalgı (Karplus-Strong)
    n=int(SR/f);b=rng.uniform(-1,1,n);b=par*b+(1-par)*np.roll(b,1);m=int(d*SR)//n+2;o=[b]
    for _ in range(m):b=.496*(b+np.roll(b,1));o.append(b)
    y=np.concatenate(o)[:int(d*SR)];return y*np.minimum(1,(len(y)-np.arange(len(y)))/2000)
def whoosh(d=.35):x=X(d);return nz(d,300,4500)*np.sin(np.pi*x/d)**2
def pat(d=.5):x=X(d);return sw(60+130*np.exp(-x*28))*np.exp(-x*9)+nz(d,60,900)*np.exp(-x*26)*.8
def cam(f=2300):x=X(.7);return sum(np.sin(2*np.pi*f*k*x)*np.exp(-x*(9+4*i))/(i+1) for i,k in enumerate((1,1.51,2.27,3.1)))*.5
def ding(f):x=X(1.1);return(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*7))*np.exp(-x*4.5)
def kalp():x=X(.4);b=lambda s:np.where(x>s,np.sin(2*np.pi*55*(x-s))*np.exp(-np.maximum(0,x-s)*17),0);return b(0)+.7*b(.16)
def kagit(d=.22):x=X(d);return nz(d,1800,9000)*np.exp(-x*14)*(.6+.4*np.sign(np.sin(x*260)))
def cizik(d):x=X(d);return nz(d,2200,7500)*(.25+.75*np.abs(np.sin(2*np.pi*5.2*x)))*np.minimum(1,(d-x)*20)
def dron(d,b=55):x=X(d);return(sum(np.sin(2*np.pi*f*x+i)*(.7+.3*np.sin(2*np.pi*(.17+i*.05)*x))for i,f in enumerate((b,b*1.5,b*2.02,b*2.12)))/4+nz(d,40,240)*.3)*np.minimum(1,np.minimum(x*8,(d-x)*8))
def yuksel(d):x=X(d);k=x/d;return(sw(170+850*k**2)*.4+nz(d,700,6000)*.5)*k**2.2
# çatı: rüzgâr, gerilim
add(fx,nz(3.1,150,900)*(.6+.4*np.sin(X(3.1)*4)),0,.16);add(mu,dron(3.1,49),0,.55);add(fx,pat(.9),0,1.1)
for i in range(5):add(fx,kalp(),.3+i*.52,.7)
add(fx,whoosh(.4),1.85,.4);add(fx,pat(.8),2.05,.8);add(fx,yuksel(.9),2.1,.25)
# çay ocağı müziği: hicaz, neşeli
def n(k):return 146.83*2**(k/12)
MEL=[12,None,13,16,17,16,13,12,10,None,12,13,12,10,8,7, 7,8,11,12,13,12,11,8,7,None,7,8,7,None,0,None]
def muzik(a,b,g,bpm=132,off=0):
    q=60/bpm/2;t=a;i=off
    while t<b-.05:
        m=MEL[i%32]
        if m is not None:add(mu,tel(n(m),.8),t,.30*g);add(mu,tel(n(m)*2,.4,.8),t+.012,.07*g)
        if i%4==0:add(mu,tel(n([0,0,-2,0,-5,-5,-2,0][(i//4)%8])/1.0,.9,.3),t,.36*g);add(mu,pat(.22),t,.16*g)
        if i%4==2:add(mu,nz(.05,3000,9000)*np.exp(-X(.05)*60),t,.10*g)
        t+=q;i+=1
add(fx,ding(1568),3.02,.16);add(fx,ding(2093),3.14,.13);add(fx,nz(3,120,700),3.0,.04)
muzik(3.05,15.7,1)
for i in range(60):add(fx,nz(.3,250,1400)*np.sin(np.pi*X(.3)/.3),3+rng.random()*13,.022)  # uğultu
for t in(6.6,8.9,10.3,13.6):add(fx,cam(2600+rng.random()*500),t,.05)
add(fx,whoosh(.3),6.0,.25);add(fx,whoosh(.22),9.5,.2);add(fx,kagit(),9.65,.25)
for i in range(4):add(fx,cizik(.26),10.85+i*.32,.10)
add(fx,cizik(1.0),12.15,.10);add(fx,cizik(.8),13.8,.10)
# masaya vurma, çay
v=w('soz',2);add(fx,whoosh(.3),v-.3,.35);add(fx,pat(.7),v,1.7);add(fx,cam(2100),v+.03,.35);add(fx,cam(2700),v+.38,.4);x=X(1.3);add(fx,nz(1.3,500,5200)*np.exp(-x*3)*(.6+.4*np.sin(x*70)),v+.4,.3)
add(mu,tel(n(1),1.6),v+.1,.4);add(mu,tel(n(0)/2,1.8,.3),v+.1,.5)
q=16.45
while q<18.3:add(mu,tel(n([0,1][int(q*8)%2]),.3),q,.26);q+=.114
g=w('kapti',1)-.35
for a in(.05,.28,.5,.8):add(fx,pat(.25),g+a,.45);add(fx,kagit(),g+a+.03,.5);add(fx,whoosh(.35),g+a+.05,.22)
# radyo
add(fx,nz(6.3,900,5000)*(.5+.5*rng.random(int(6.3*SR))),19.85,.022);x=X(.4);add(fx,sw(500+1500*x/.4)*np.sin(np.pi*x/.4)*.5+nz(.4,800,6000)*.4,19.82,.13)
add(mu,dron(6.4,55),19.9,.32);R=X(2.6);add(fx,nz(2.6,120,1500)*(.35+.65*np.abs(np.sin(2*np.pi*11*R)))*np.minimum(1,R),20.2,.10)
add(fx,pat(.8),w('radyo',2),.7);add(fx,whoosh(.3),22.7,.3)
for i in range(6):T=w('radyo',4+i);add(fx,ding([523,587,659,698,784,880][i]),T,.26);add(fx,pat(.3),T,.5)
for i in range(3):add(fx,nz(.12,200,3000)*np.exp(-X(.12)*30),22.72+.55+i*.2,.3)
# gerçek anlaşılıyor
q=24.3
while q<33:add(fx,kalp(),q,.75);q+=.52 if q<28 else .44
add(mu,dron(3.8,52),26.2,.5);add(fx,yuksel(1.5),w('elim',4)-1.5,.32);add(fx,pat(1),w('elim',4),1.3)
for i,f in enumerate((523,659,784,1047,1319)):add(fx,ding(f),w('elim',4)+i*.05,.14)
for i in range(3):add(fx,ding(700),w('elim',i),.13)
add(mu,dron(4.2,46),29.95,.55);add(fx,pat(.8),29.95,.6)
T=w('bos',0);add(fx,sw(np.linspace(300,140,int(.3*SR)))*np.exp(-X(.3)*7),T-.5,.18)  # yutkunma
for i,f in enumerate((0,-1,-2,-5)):add(mu,tel(n(f+12),.7 if i<3 else 1.4),T+.62+i*.17,.34)  # komik iniş
add(fx,whoosh(.4),34.15,.35);add(mu,dron(2.9,44),34.1,.5);add(fx,pat(1),35.95,1.2)
for i,m in enumerate((12,13,16,17)):add(mu,tel(n(m),1.2),35.98+i*.11,.34)
vo=np.load(D+'/anlatim.npy');M=len(vo);h=rng.standard_normal(int(.25*SR))*np.exp(-X(.25)*27);h/=np.sqrt((h**2).sum());L=M+len(h);vo=vo+np.fft.irfft(np.fft.rfft(vo,L)*np.fft.rfft(h,L),L)[:M]*.09
e=np.convolve(abs(vo),np.ones(5000)/5000,'same');m=(fx*.55+mu*.62)*(1-.66*np.minimum(1,e*11))+vo*1.9;m=np.tanh(m);m[-900:]*=np.linspace(1,0,900)
o=wave.open(OUT,'wb');o.setparams((1,2,SR,0,'NONE',''));o.writeframes((m/abs(m).max()*31000).astype(np.int16).tobytes());o.close();print('ses tamam')
