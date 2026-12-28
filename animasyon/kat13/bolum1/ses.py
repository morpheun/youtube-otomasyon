"""13. KAT bölüm 1 ses tasarımı (hepsi kodla sentez) + anlatım. python3 ses.py <wav klasörü> <çıktı.wav>"""
import sys,json,wave,os
import numpy as np
D,OUT=sys.argv[1:3];Z=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zaman.json')));SR=44100;DUR=Z['DUR'];N=int(SR*DUR);rng=np.random.default_rng(5)
fx=np.zeros(N);vo=np.zeros(N);amb=np.zeros(N);wet=np.zeros(N)
X=lambda d:np.arange(int(d*SR))/SR
def add(b,s,t,g=1.,rev=0):
    i=int(t*SR)
    if i<0:s=s[-i:];i=0
    s=s[:max(0,N-i)];b[i:i+len(s)]+=s*g
    if rev:wet[i:i+len(s)]+=s*g*rev
def bp(x,lo,hi):F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR)+1e-6;return np.fft.irfft(F/(1+(f/hi)**4)/(1+(lo/f)**4),len(x))
def nz(d,lo,hi):y=bp(rng.standard_normal(int(d*SR)),lo,hi);return y/abs(y).max()
sw=lambda f:np.sin(2*np.pi*np.cumsum(f)/SR)
def boom(d=2,f=32):x=X(d);return sw(f+90*np.exp(-x*8))*np.exp(-x*2.2)+nz(d,25,350)*np.exp(-x*4)*.7
def hit(d=1.8):x=X(d);return sum(np.sin(2*np.pi*f*x+i)for i,f in enumerate((233,247,466,494,698,741)))/6*np.exp(-x*2.4)+nz(d,2000,7000)*np.exp(-x*16)*.5
def rise(d):x=X(d);k=x/d;return(sw(180+900*k**2)*.4+sw(187+940*k**2)*.4+nz(d,800,6000)*.5)*k**2.2
def bell(f=1046,d=1.6):x=X(d);return(np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*2.01*x)*np.exp(-x*4)+.25*np.sin(2*np.pi*f*3.9*x)*np.exp(-x*9))*np.exp(-x*3)*.6
def beep(f=880,d=.12):x=X(d);return np.tanh(3*np.sin(2*np.pi*f*x))*np.minimum(1,(d-x)*60)*np.minimum(1,x*300)
def step():x=X(.16);return nz(.16,150,1800)*np.exp(-x*42)+sw(85+60*np.exp(-x*50))*np.exp(-x*30)
def heart():x=X(.42);b=lambda s:np.where(x>s,np.sin(2*np.pi*52*(x-s))*np.exp(-np.maximum(0,x-s)*17),0);return b(0)+.7*b(.17)
def buzz(d):x=X(d);return np.tanh(2.5*np.sin(2*np.pi*155*x))*(.6+.4*np.sin(2*np.pi*27*x))*np.minimum(1,(d-x)*40)*np.minimum(1,x*60)
def pop():x=X(.14);return sw(420+700*x/.14)*np.exp(-x*20)
def groan(d,f=70):x=X(d);w=f*(1+.12*np.sin(2*np.pi*.9*x)+.05*np.sin(2*np.pi*3.1*x));return np.tanh(2*(sw(w)+.6*sw(w*2.37)+.4*sw(w*4.1)))*np.sin(np.pi*x/d)
def twang():x=X(1.1);return(sw(520+900*np.exp(-x*22))+.6*sw(1330+700*np.exp(-x*18)))*np.exp(-x*6)+nz(1.1,3000,12000)*np.exp(-x*28)
def slide(d):x=X(d);return nz(d,180,1500)*np.sin(np.pi*x/d)**.6+.25*np.sin(2*np.pi*96*x)*np.sin(np.pi*x/d)
t0=lambda k:Z[k]['t0'];v0=lambda k:Z[k]['v'];t1=lambda k:Z[k]['t1']
def rng_(a,b,s,g):  # süren ses
    i,j=int(a*SR),min(N,int(b*SR));n=min(j-i,len(s));j=i+n;s=s[:n];e=np.minimum(1,np.minimum(np.arange(n)/(.08*SR),(n-np.arange(n))/(.08*SR)));amb[i:j]+=s*g*e
def dron(d,b=55):x=X(d);return sum(np.sin(2*np.pi*f*x+i)*(.7+.3*np.sin(2*np.pi*(.13+i*.05)*x))for i,f in enumerate((b,b*1.006,b*1.5,b*2.12,b*2.83)))/5+nz(d,40,260)*.35
# kanca
add(fx,boom(2.4),0,1,.5);add(fx,hit(2),0,.5,.6);rng_(0,t1('kanca'),dron(3.2),.5)
for i in range(4):add(fx,heart(),.5+i*.62,.8)
add(fx,rise(.9),t1('kanca')-.92,.35);add(fx,hit(1.5),v0('kanca')+1.15,.4,.6)
# giriş
rng_(t0('giris'),t0('gec'),nz(6.2,90,700)*.25+.25*np.sin(2*np.pi*100*X(6.2)),.12)
for i in range(7):add(fx,step(),t0('giris')+.18+i*.383,.42,.5)
add(fx,bell(784),t0('giris')+.05,.18,.6)
add(fx,slide(.9),t0('bas')+.08,.4,.3);add(fx,step(),t0('bas')+.92,.7,.4)
p=t0('bas')+1.45+.45;add(fx,step(),p,.6);add(fx,beep(1175,.13),p+.02,.16,.3);add(fx,beep(1568,.16),p+.13,.13,.3)
# motor + kat bipleri
a,b=t0('bas')+2.0,t0('onuc')+.5;x=X(b-a);rng_(a,b,sw(62+26*x/(b-a))*.5+sw(124+52*x/(b-a))*.25+nz(b-a,60,500)*.3,.32)
L=t1('gec')-t0('gec')
for i in range(1,5):add(fx,beep(880),t0('gec')+i*L/5.2,.13,.3)
c=(t1('say')-t0('say'))/3
for i in range(3):add(fx,beep(740-i*70,.2),t0('say')+i*c,.2,.4);add(fx,boom(.8,45),t0('say')+i*c,.45)
q=t0('gec')+1.4
while q<t0('onuc')+.4:add(fx,heart(),q,.55);q+=.62
rng_(t0('say'),t0('onuc')+.5,dron(6,49),.35)
# 13
k=t0('onuc')+.5;add(fx,rise(1.3),k-1.3,.4);add(fx,boom(2.6,28),k,1.25,.6);add(fx,hit(2.2),k,.6,.7);x=X(1.5);add(fx,sw(300*np.exp(-x*2.4)+25)*np.exp(-x*1.4),k+.05,.35,.4);add(fx,groan(1.2),k+.4,.12,.6)
rng_(k,DUR,dron(DUR-k,46),.5);x=X(DUR-k);rng_(k,DUR,np.tanh(3*np.sin(2*np.pi*100*x))*(np.sin(2*np.pi*7*x)>.3)*.5,.045)
# kapı
add(fx,slide(1.2),t0('acil')+.15,.55,.6);add(fx,groan(1.1,110),t0('acil')+.2,.10,.7);add(fx,hit(2.2),v0('acil')+1.25,.65,.7);add(fx,boom(1.6),v0('acil')+1.25,.8,.4)
q=t0('acil')+.3
while q<t0('mesaj'):add(fx,heart(),q,.6);q+=.5
add(fx,hit(1),t0('ikiz')+.02,.3,.5)
# telefon
add(fx,buzz(.38),t0('tel')+.02,.22);add(fx,buzz(.38),t0('tel')+.55,.22);add(fx,buzz(.22),t0('tel')+1.75,.12)
add(fx,pop(),v0('mesaj')-.05,.5,.2);add(fx,boom(1.4),v0('mesaj')-.02,.6,.4);add(fx,pop(),v0('mesaj')+1.0,.5,.2);add(fx,hit(2),v0('mesaj')+1.05,.5,.7)
# halat
h=t0('halat');L=t1('halat')-h;add(fx,groan(L*.6,58),h,.3,.5)
for i,q in enumerate((.02,.2,.42,.62,.8,.98)):add(fx,twang(),h+q,.32,.5)
add(fx,boom(1.8,30),h+L*.46,1.1,.5);add(fx,slide(1.1),h+L*.52,.55,.5)
# seçim
s=t0('secim');q=s
while q<DUR-.3:add(fx,heart(),q,.75);q+=.44
add(fx,boom(1.2),v0('secim'),.6,.3);add(fx,boom(1.2),v0('secim')+(t1('secim')-v0('secim'))*.5,.6,.3)
n=(DUR-v0('yaz')-.1)/3
for i in range(3):add(fx,beep(660,.09),v0('yaz')+i*n,.26,.4)
add(fx,rise(2.2),DUR-2.25,.4);add(fx,hit(.7),DUR-.75,.45,.5)
# yankı
ir=rng.standard_normal(int(1.6*SR))*np.exp(-X(1.6)*3.6);n2=N+len(ir);r=np.fft.irfft(np.fft.rfft(wet,n2)*np.fft.rfft(ir,n2),n2)[:N];r=r/(abs(r).max()+1e-9)*.33
for k,z in Z.items():
    if k=='DUR':continue
    f=[f for f in os.listdir(D) if f.startswith(z['k']) and f.endswith('.wav')][0];w=wave.open(f'{D}/{f}');y=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768;y=y/abs(y).max()
    if k=='mesaj':e=np.zeros(len(y)+9000);e[:len(y)]=y;e[4400:4400+len(y)]+=y*.35;e[8800:8800+len(y)]+=(y*.18)[:len(e)-8800];y=e
    # cümleleri ekrandaki yazının geldiği ana oturt
    d=z['t1']-z['v'];w3=(z['t1']-z['t0'])/3
    H={'kanca':[.36*d],'giris':[.42*d],'bas':[.5*d],'gec':[.4*d],'acil':[.44*d],'ikiz':[.4*d],'tel':[.47*d],'mesaj':[1.0],'halat':[.5*d],'secim':[.5*d],'say':[z['t0']+w3-z['v']+.04,z['t0']+2*w3-z['v']+.04]}.get(k,[])
    e=np.convolve(abs(y),np.ones(900)/900,'same');q=e<.025;g=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if i>5000 and j<len(q)-3000:g.append((j-i,i,j))
            i=j
        else:i+=1
    g=sorted(sorted(g)[::-1][:len(H)],key=lambda r:r[1])
    if len(g)<len(H):print('bölünemedi',k);H=[]
    cut=[0]+[(r[1]+r[2])//2 for r in g[:len(H)]]+[len(y)];pos=0
    for n,h in enumerate([0]+H):
        c=y[cut[n]:cut[n+1]].copy();f=min(300,len(c)//4);c[:f]*=np.linspace(0,1,f);c[-f:]*=np.linspace(1,0,f)
        lead=(np.argmax(e[cut[n]:cut[n+1]]>.03))/SR if n else 0;st=max(z['v']+h-lead,pos);add(vo,c,st,.95);pos=st+len(c)/SR
        if n:print(k,'yazı',round(z['v']+h,2),'ses',round(st+lead,2))
    if pos>z['t1']+.05:print('TAŞIYOR',k,round(pos-z['t1'],2))
env=np.convolve(abs(vo),np.ones(5000)/5000,'same');m=(fx*.5+amb*.5+r)*(1-.6*np.minimum(1,env*6))+vo*.95;m=np.tanh(m*1.1);m[-700:]*=np.linspace(1,0,700)
w=wave.open(OUT,'wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((m/abs(m).max()*31000).astype(np.int16).tobytes());w.close();print('tamam',DUR)
