"""BİLET bölüm 2 sesleri. python3 ses.py <oyun klasörü> <çıktı.wav>"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from sesler import *
def hisirti(d,t,g):add(fx,nz(d,900,7000)*np.sin(np.pi*X(d)/d)**.7*(.5+.5*rng.random(int(d*SR))),t,g)
def adim(t,g=.5):add(fx,nz(.16,500,5200)*np.exp(-X(.16)*26),t,g);add(fx,pat(.18),t,g*.5)
# oda: fırlama, panik
add(fx,pat(.6),0,1.2);hisirti(.5,0,.4);add(fx,whoosh(.35),.0,.4);add(mu,dron(4.1,52),0,.5)
for i in range(8):add(fx,kalp(),.1+i*.47,.7)
v=w('nerede',2);add(fx,whoosh(.25),v-.25,.35);add(fx,pat(.9),v-.04,1.3);add(fx,yuksel(.7),1.1,.18)
add(fx,ding(1047),1.84,.2);add(fx,whoosh(.35),1.8,.35);add(fx,yuksel(.9),1.95,.16)
for i,f in enumerate((659,784,1047,1319)):add(fx,ding(f),w('dort',2)+i*.06,.15)
add(fx,nz(.5,900,7000)*np.linspace(1,0,int(.5*SR)),3.95,.2);add(fx,pat(.6),4.1,.8)
# bir gece önce: geri sarma çanı, hafif müzik
add(fx,ding(1568),4.14,.15);add(fx,ding(2093),4.26,.12);muzik(4.2,7.75,.75,108)
T=w('gece',3);add(fx,yuksel(.5),T-.5,.14)
for i,f in enumerate((523,659,784,1047)):add(fx,ding(f),T-.05+i*.07,.15)
T=w('gece',7);add(fx,pat(1),T,1.2)
for i,f in enumerate((0,-1,-2,-5)):add(mu,tel(n(f+12),.7 if i<3 else 1.3),T+.3+i*.15,.32)
# selo yırtıyor
T=w('selo',2);x=X(.34);add(fx,nz(.34,1500,9500)*(.35+.65*np.abs(np.sin(2*np.pi*34*x)))*np.minimum(1,x*40)*np.exp(-x*3),T-.06,.75);hisirti(.3,T+.35,.18)
for i in range(40):add(fx,nz(.3,250,1400)*np.sin(np.pi*X(.3)/.3),8.7+rng.random()*3.6,.022)
# nazlı parçaları savuruyor
muzik(10.5,12.5,.9);add(fx,whoosh(.35),10.5,.45)
for i in range(9):add(fx,kagit(.12),10.65+i*.13+rng.random()*.05,.16)
# tako bakıyor: müzik susar
add(mu,dron(6.2,49),12.6,.42);add(fx,kagit(),12.7,.2)
T=w('bakti',3);add(mu,tel(n(0),2.4,.4),T,.5);add(mu,tel(n(1),2.2,.5),w('bakti',5),.42);add(mu,tel(n(-5),2.6,.3),15.6,.5)
for t in(14.3,15.0,15.7):add(fx,kalp(),t,.6)
add(fx,pat(.3),16.35,.7);hisirti(.2,16.3,.2)
for t,k in((16.3,0),(17.0,3),(17.6,7),(18.05,8)):add(mu,tel(n(k),1.6,.4),t,.26)
# koşu: kar adımları, rüzgâr
add(fx,nz(2.1,200,1500)*(.6+.4*np.sin(X(2.1)*9)),18.35,.22)
t=18.42
while t<20.35:adim(t,.55);t+=np.pi/13
muzik(18.4,20.4,.95,176,8)
# dikiş
add(mu,dron(4.1,58),20.4,.28);hisirti(.5,20.65,.25)
for i in range(15):add(fx,nz(.05,2500,9000)*np.exp(-X(.05)*70),20.8+i*.095,.22);add(fx,ding(2400+rng.random()*300)[:4000]*np.linspace(1,0,4000),20.84+i*.095,.03)
for i in range(7):add(mu,tel(n([0,1,4,5,7,5,4][i]),.5),20.6+i*.27,.22)
hisirti(.3,22.5,.3);add(fx,pat(.3),22.85,.5)
# kapı gıcırtısı
x=X(.7);add(fx,sw(260+120*x/.7+30*np.sin(2*np.pi*21*x))*np.sin(np.pi*x/.7)*(.5+.5*np.sign(np.sin(2*np.pi*27*x))),w('dik',5)-.1,.10);add(mu,tel(n(-11),2.2,.3),w('dik',5)+.1,.5)
# sabah: kuşlar, huzur
for i in range(7):
    x=X(.13);add(fx,sw(2700+rng.random()*900+700*np.sin(2*np.pi*17*x))*np.sin(np.pi*x/.13),24.5+i*.28+rng.random()*.08,.07)
for i,k in enumerate((12,16,19,24,19)):add(mu,tel(n(k),1.3,.6),24.5+i*.36,.24)
# mont yok
T=w('yok',0);add(fx,whoosh(.4),26.55,.3);add(fx,pat(1.1),T-.03,1.5);add(mu,dron(1.9,46),T-.05,.6);x=X(.8);add(fx,sw(1900-900*x)*np.exp(-x*5),T-.03,.09)
add(fx,cam(1250)[:9000],28.36,.10);add(fx,nz(.05,900,5000)*np.exp(-X(.05)*60),28.42,.35);add(fx,nz(.05,900,5000)*np.exp(-X(.05)*60),28.72,.3)
T=w('mandal',1);add(mu,tel(n(5),.5),T,.36);add(mu,tel(n(4),.5),w('mandal',2),.36);add(mu,tel(n(-1),1.4),w('mandal',2)+.38,.42)
add(fx,pat(1),30.9,1.2)
for i,m in enumerate((12,13,16,17)):add(mu,tel(n(m),1.2),30.95+i*.11,.34)
bitir()
