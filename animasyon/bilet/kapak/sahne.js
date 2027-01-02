// BİLET kapak kalıbı: her bölümde yalnızca B içindeki yazılar ve yüz değişir
import {W,H,INK,cv,c,sh,el,at,el_,TIP,kisi,bilet,uzuv} from '../dunya2d.js';
const BL={1:{no:1,ust:'400 MİLYON',alt:'“BOŞ.”'},2:{no:2,ust:'400 MİLYON',alt:'NEREDE?!',alz:205}};let B;
const yazi=(s,x,y,z,col,r=0,kon=true)=>at(x,y,r,1,()=>{c.font=`900 ${z}px "Inter Display","Inter"`;c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';if(kon){c.strokeStyle=INK;c.lineWidth=z*.22;c.strokeText(s,0,z*.04)}c.fillStyle=col;c.fillText(s,0,0)});
window.DUR=1;// go(bölüm) YouTube kapağı, go(bölüm+.5) Instagram kapağı
window.go=t=>{const no=Math.floor(t+.01),n=t-no>.3?1:0;B=BL[no];c.setTransform(1,0,0,1,0,0);const insta=n>0;c.fillStyle=['','#c22a2f','#2a55b8'][no];c.fillRect(0,0,W,H);c.fillStyle=['','#e2453a','#3f78dc'][no];for(let n=0;n<16;n++)at(540,1000,n*.3927,1,()=>{c.beginPath();c.moveTo(0,0);c.lineTo(-230,-1900);c.lineTo(230,-1900);c.fill()});let g=c.createRadialGradient(540,950,150,540,950,1100);g.addColorStop(0,'rgba(255,225,120,.75)');g.addColorStop(.6,'rgba(255,170,70,0)');g.addColorStop(1,'rgba(50,0,30,.6)');c.fillStyle=g;c.fillRect(0,0,W,H);
 if(insta){c.translate(540,960);c.scale(.88,.88);c.translate(-540,-962)}
 if(no==1){kisi('kerem',540,960,1.95,{ex:-.9,by:1.2,br:-.5,pr:.36,alt:.22,m:'sahte',ter:.35,L:[-150,350,0],Lh:'yumruk'});
 uzuv([1010,1450,1090,1420,900,1210],112,TIP.kerem.ust);at(770,1285,-.14,1.6,()=>bilet(0,0,0,1,'704 826',1));el_(1010,1365,-.5,1.8,TIP.kerem.ten,'yumruk');}
 if(no==2){TIP.kerem.ust='#8fc1f0';kisi('kerem',540,960,1.95,{by:1.8,br:-.7,pr:.24,m:'konus',k:.95,ter:.35,L:[-178,40,.35],R:[178,40,-.35],Lh:'acik',Rh:'acik'});TIP.kerem.ust='#f27a1e'}
 at(540,300,-.035,1,()=>{sh(()=>c.roundRect(-300,-88,600,176,36),'#fff4d6',12);c.fillStyle='#1f8a5b';c.fillRect(-292,-80,584,34);yazi('BİLET',-86,20,116,'#c4281f',0,false);sh(()=>el(196,20,58),'#1f8a5b',8);yazi(String(B.no),196,24,82,'#fff',0,false)});
 yazi(B.ust,540,492,158,'#ffd83d',-.035);yazi(B.alt,540,1545,B.alz||280,'#fff',-.04);
 return cv.toDataURL('image/jpeg',.95)};window.ready=1;
