"""BİLET ortak ses aletleri (hepsi sentez). bolumN/ses.py bunu içe alır, sonunda bitir() çağırır."""
import sys,json,wave,os
import numpy as np
D,OUT=sys.argv[1:3];Z=json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])),'zaman.json')));SR=44100;DUR=Z['DUR'];N=int(SR*DUR);rng=np.random.default_rng(7)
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
def bitir():
    vo=np.load(D+'/anlatim.npy');M=len(vo);h=rng.standard_normal(int(.25*SR))*np.exp(-X(.25)*27);h/=np.sqrt((h**2).sum());L=M+len(h);vo=vo+np.fft.irfft(np.fft.rfft(vo,L)*np.fft.rfft(h,L),L)[:M]*.09
    e=np.convolve(abs(vo),np.ones(5000)/5000,'same');m=(fx*.55+mu*.62)*(1-.66*np.minimum(1,e*11))+vo*1.9;m=np.tanh(m);m[-900:]*=np.linspace(1,0,900)
    o=wave.open(OUT,'wb');o.setparams((1,2,SR,0,'NONE',''));o.writeframes((m/abs(m).max()*31000).astype(np.int16).tobytes());o.close();print('ses tamam')
