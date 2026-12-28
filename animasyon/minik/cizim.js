// Minik ve Baba: ortak çizim kütüphanesi (1080x1920 canvas, her şey kodla çizilir)
const W=1080,H=1920,INK='#1d1a24';let c;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k;
const sm=x=>{x=cl(x);return x*x*(3-2*x)},out=x=>1-Math.pow(1-cl(x),3),inn=x=>Math.pow(cl(x),3);
const back=x=>{x=cl(x);return 1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2)};
const seg=(t,a,b)=>cl((t-a)/(b-a));
const rnd=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
function shape(f,fill,lw=8,st=INK){c.beginPath();f();if(fill){c.fillStyle=fill;c.fill()}if(lw){c.strokeStyle=st;c.lineWidth=lw;c.lineJoin=c.lineCap='round';c.stroke()}}
const el=(x,y,a,b,r=0)=>c.ellipse(x,y,Math.max(a,.1),Math.max(b,.1),r,0,7);
function limb(p,w,col,lw=8){for(const [ww,cc] of [[w+lw*2,INK],[w,col]]){c.beginPath();c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[2],p[3],p[4],p[5]);c.strokeStyle=cc;c.lineWidth=ww;c.lineCap='round';c.stroke()}}
function at(x,y,r,sx,sy,f){c.save();c.translate(x,y);c.rotate(r);c.scale(sx,sy);f();c.restore()}
function eye(x,y,r,px,py,lid,pr=.45){shape(()=>el(x,y,r,r*1.12),'#fff',6);c.save();c.beginPath();el(x,y,r-2,r*1.12-2);c.clip();
 c.fillStyle='#3b2214';c.beginPath();el(x+px*r*.5,y+py*r*.5,r*pr,r*pr);c.fill();c.fillStyle='#fff';c.beginPath();el(x+px*r*.5-r*.14,y+py*r*.5-r*.16,r*.14,r*.14);c.fill();
 if(lid>0){c.fillStyle='#d99a6c';c.fillRect(x-r*1.2,y-r*1.3,r*2.4,r*2.5*lid);c.fillStyle=INK;c.fillRect(x-r*1.2,y-r*1.3+r*2.5*lid,r*2.4,6)}c.restore()}
function mouth(x,y,k,s=1){at(x,y,0,s,s,()=>{
 if(k=='smile')shape(()=>c.arc(0,-16,34,.35,2.8),null,8);
 if(k=='flat')shape(()=>{c.moveTo(-22,0);c.lineTo(22,0)},null,8);
 if(k=='worry')shape(()=>{c.moveTo(-32,6);c.quadraticCurveTo(-16,-12,0,4);c.quadraticCurveTo(16,18,32,0)},null,8);
 if(k=='o')shape(()=>el(0,4,18,24),'#6b1622',7);
 if(k=='scream'){shape(()=>el(0,12,36,46),'#6b1622',8);c.fillStyle='#e8606b';c.beginPath();el(0,38,22,14);c.fill();c.fillStyle='#fff';c.fillRect(-20,-28,40,11)}
 if(k=='grin'){shape(()=>{c.moveTo(-42,-12);c.quadraticCurveTo(0,0,42,-12);c.quadraticCurveTo(34,40,0,40);c.quadraticCurveTo(-34,40,-42,-12)},'#6b1622',8);c.fillStyle='#fff';c.fillRect(-28,-6,24,14);c.fillRect(3,-6,24,14)}
 if(k=='teeth'){shape(()=>c.roundRect(-38,-14,76,32,14),'#fff',7);shape(()=>{c.moveTo(-34,2);c.lineTo(34,2);for(let i=-20;i<=20;i+=20){c.moveTo(i,-12);c.lineTo(i,16)}},null,4)}
})}
function glove(x,y,r,s=1){at(x,y,r,s,s,()=>{
 for(const [a,l] of [[-.62,60],[-.2,72],[.2,72],[.62,60]])at(Math.sin(a)*48,-Math.cos(a)*44,a,1,1,()=>shape(()=>c.roundRect(-19,-l*.62,38,l,19),'#ff8a1f',7));
 at(-54,8,-1.05,1,1,()=>shape(()=>c.roundRect(-18,-44,36,62,18),'#ff8a1f',7));
 shape(()=>c.roundRect(-52,-48,104,98,36),'#ff8a1f',7);c.fillStyle='#ffb057';c.beginPath();el(0,-6,32,28);c.fill();
 shape(()=>c.roundRect(-42,42,84,30,12),'#2b2833',7)})}
// ayak noktası (x,y); gl/gr eldiven konumu (ayağa göre)
function minik(x,y,o={}){o={rot:0,sx:1,sy:1,ex:0,ey:0,lid:0,m:'smile',brow:0,gl:[-120,-150],gr:[110,-150],glr:-.25,grr:.3,gs:1,hair:0,sp:36,pr:.45,duck:0,head:0,...o};
 at(x,y,o.rot,o.sx,o.sy,()=>{const d=o.duck,b=-62+d*20;
 for(const s of [-1,1]){limb([s*24,b-10,s*(o.sp+8),-36,s*o.sp,-14],24,'#e6ab7e');limb([s*(o.sp),-34,s*o.sp,-26,s*o.sp,-18],27,'#fff');shape(()=>c.roundRect(s*o.sp-34,-22,62,26,13),'#fff',7)}
 shape(()=>c.roundRect(-54,b-32,108,50,16),'#2b2833');
 const ty=b-118+d*46;shape(()=>{c.moveTo(-36,ty);c.quadraticCurveTo(0,ty-14,36,ty);c.quadraticCurveTo(64,b-50,56,b-14);c.quadraticCurveTo(0,b,-56,b-14);c.quadraticCurveTo(-64,b-50,-36,ty)},'#2463eb');
 limb([-38,ty+24,(o.gl[0]-38)/2-16,(o.gl[1]+ty)/2+26,o.gl[0],o.gl[1]+40],32,'#2463eb');
 limb([38,ty+24,(o.gr[0]+38)/2+16,(o.gr[1]+ty)/2+26,o.gr[0],o.gr[1]+40],32,'#2463eb');
 at(0,ty-84,o.head,1,1,()=>{
  for(const s of [-1,1])shape(()=>el(s*104,14,22,28),'#e6ab7e');
  shape(()=>c.roundRect(-104,-96,208,196,92),'#f2bd91');
  c.fillStyle='rgba(240,110,90,.35)';for(const s of [-1,1]){c.beginPath();el(s*70,46,20,13);c.fill()}
  eye(-40,4,37,o.ex,o.ey,o.lid,o.pr);eye(40,4,37,o.ex,o.ey,o.lid,o.pr);
  for(const s of [-1,1])shape(()=>{c.moveTo(s*18,-50+o.brow*13);c.lineTo(s*66,-54-o.brow*13)},null,13,'#3a2016');
  mouth(4,62,o.m,.72);const h=o.hair;
  shape(()=>{c.moveTo(-112,-10);c.quadraticCurveTo(-134,-70,-104,-104);c.lineTo(-122,-138-h*20);c.quadraticCurveTo(-84,-146,-62,-134);c.lineTo(-54,-172-h*44);c.quadraticCurveTo(-22,-162,-6,-144);c.lineTo(28,-186-h*50);c.quadraticCurveTo(50,-160,58,-138);c.lineTo(104,-152-h*26);c.quadraticCurveTo(108,-120,106,-98);c.quadraticCurveTo(134,-60,112,-10);c.quadraticCurveTo(100,-48,78,-62);c.lineTo(50,-46);c.lineTo(28,-72);c.lineTo(-8,-48);c.lineTo(-34,-72);c.lineTo(-66,-46);c.quadraticCurveTo(-100,-44,-112,-10)},'#4a2a1c');});
 glove(o.gl[0],o.gl[1],o.glr,o.gs);glove(o.gr[0],o.gr[1],o.grr,o.gs)})}
function slipper(x,y,r=0){at(x,y,r,1,1,()=>{shape(()=>{c.moveTo(-48,14);c.lineTo(62,14);c.quadraticCurveTo(66,-26,26,-32);c.quadraticCurveTo(-6,-30,-14,-4);c.lineTo(-48,0);c.closePath()},'#7a4a2e',7)})}
function baba(x,y,o={}){o={rot:0,sx:1,sy:1,ex:0,ey:0,lid:0,m:'smile',brow:0,hl:[-170,-230],hr:[170,-230],fl:[-62,0],fr:[62,0],flr:0,frr:0,slipR:true,lean:0,pr:.45,belly:0,...o};
 at(x,y,o.rot,o.sx,o.sy,()=>{
 const leg=(s,f,r,sl)=>{const p=[s*58,-200,(s*58+f[0])/2+s*12,(f[1]-200)/2,f[0],f[1]-34];limb(p,74,'#8fb6ea');c.save();c.setLineDash([]);for(const k of [-20,0,20]){c.beginPath();c.moveTo(p[0]+k,p[1]);c.quadraticCurveTo(p[2]+k,p[3],p[4]+k*.9,p[5]);c.strokeStyle='#fff';c.lineWidth=7;c.stroke()}c.restore();
  if(sl)slipper(f[0]+6,f[1]-14,r);else at(f[0]+6,f[1]-14,r,1,1,()=>shape(()=>c.roundRect(-34,-22,84,34,17),'#eab184',7))};
 leg(-1,o.fl,o.flr,true);leg(1,o.fr,o.frr,o.slipR);
 at(0,-190,o.lean,1,1,()=>{
 const B=o.belly;limb([-104,-196,(o.hl[0]-130)/2-30,(o.hl[1]+190-190)/2-20,o.hl[0],o.hl[1]+190],52,'#eab184');
 shape(()=>{c.moveTo(-78,-250);c.quadraticCurveTo(0,-278,78,-250);c.quadraticCurveTo(150-B*8,-190,150+B*18,-70);c.quadraticCurveTo(146+B*14,18,0,24);c.quadraticCurveTo(-146-B*14,18,-150-B*18,-70);c.quadraticCurveTo(-150,-190,-78,-250)},'#fbfaf5');
 c.fillStyle='rgba(120,120,150,.16)';c.beginPath();el(0,-6,112,20);c.fill();shape(()=>{c.moveTo(-6,-30);c.lineTo(6,-24)},null,5,'#b9b6c4');
 limb([104,-196,(o.hr[0]+130)/2+30,(o.hr[1])/2-20,o.hr[0],o.hr[1]+190],52,'#eab184');
 for(const h of [o.hl,o.hr])shape(()=>el(h[0],h[1]+190,36,34),'#eab184',7);
 at(0,-346,-o.lean*.6,1,1,()=>{for(const s of [-1,1])shape(()=>el(s*112,10,22,30),'#dca071');
  shape(()=>c.roundRect(-112,-112,224,232,100),'#eab184');
  shape(()=>{c.moveTo(-114,-6);c.quadraticCurveTo(-128,-92,-74,-112);c.quadraticCurveTo(-92,-60,-92,-16);c.closePath()},'#241d22',6);shape(()=>{c.moveTo(114,-6);c.quadraticCurveTo(128,-92,74,-112);c.quadraticCurveTo(92,-60,92,-16);c.closePath()},'#241d22',6);
  shape(()=>{c.moveTo(-14,-112);c.quadraticCurveTo(-6,-146,16,-142);c.moveTo(8,-112);c.quadraticCurveTo(20,-136,38,-128)},null,6);
  c.fillStyle='rgba(235,90,80,.3)';for(const s of [-1,1]){c.beginPath();el(s*74,44,22,15);c.fill()}
  eye(-42,-14,35,o.ex,o.ey,o.lid,o.pr);eye(42,-14,35,o.ex,o.ey,o.lid,o.pr);
  for(const s of [-1,1])shape(()=>{c.moveTo(s*14,-64+o.brow*13);c.lineTo(s*74,-70-o.brow*13)},null,18,'#241d22');
  if(o.m!='smile')mouth(0,86,o.m,.78);
  shape(()=>el(0,26,27,22),'#e09a72',7);
  shape(()=>{c.moveTo(0,46);c.quadraticCurveTo(44,30,82,68);c.quadraticCurveTo(40,86,0,68);c.quadraticCurveTo(-40,86,-82,68);c.quadraticCurveTo(-44,30,0,46)},'#241d22',5)})})})}
function ball(x,y,r,rot=0,sx=1,sy=1,ang=0){at(x,y,ang,sx,sy,()=>{shape(()=>el(0,0,r,r),'#fff',7);c.save();c.beginPath();el(0,0,r-3,r-3);c.clip();c.rotate(rot);
 const pent=(px,py,s,a)=>shape(()=>{for(let i=0;i<5;i++)c.lineTo(px+Math.cos(a+i*1.2566)*s,py+Math.sin(a+i*1.2566)*s);c.closePath()},INK,2);
 pent(0,0,r*.38,-1.57);for(let i=0;i<5;i++){const a=-1.57+i*1.2566;pent(Math.cos(a)*r*.98,Math.sin(a)*r*.98,r*.33,a);shape(()=>{c.moveTo(Math.cos(a)*r*.38,Math.sin(a)*r*.38);c.lineTo(Math.cos(a)*r*.7,Math.sin(a)*r*.7)},null,4)}
 c.restore();c.fillStyle='rgba(20,20,60,.13)';c.beginPath();c.arc(0,0,r-3,.2,2.6);c.fill()})}
function flame(x,y,len,w,t,cols=['#ff4b1f','#ff9a1f','#ffe35c']){cols.forEach((col,i)=>{const k=1-i*.27;c.beginPath();c.moveTo(x+w*.35*k,y-w*k);
 for(let j=0;j<=7;j++){const u=j/7;c.lineTo(x-len*k*u,y-w*k*(1-u)+Math.sin(t*38+j*2.1+i)*w*.24*(1-u*.4)+(j%2?-w*.26:w*.12))}
 for(let j=7;j>=0;j--){const u=j/7;c.lineTo(x-len*k*u*.92,y+w*k*(1-u)+Math.sin(t*33+j*1.7+i+2)*w*.24*(1-u*.4)+(j%2?w*.26:-w*.12))}
 c.closePath();c.fillStyle=col;c.fill();if(!i){c.strokeStyle=INK;c.lineWidth=7;c.stroke()}})}
const shadow=(x,y,w,a=.22)=>{c.fillStyle=`rgba(20,50,20,${a})`;c.beginPath();el(x,y,w,w*.15);c.fill()};
function puff(x,y,k,n=7,s=1,seed=1){if(k<=0||k>=1)return;for(let i=0;i<n;i++){const a=rnd(i+seed)*6.28,d=out(k)*(70+rnd(i+seed+9)*110)*s,r=(26+rnd(i+seed+3)*26)*s*(1-k);shape(()=>el(x+Math.cos(a)*d,y-Math.abs(Math.sin(a))*d*.6,r,r),'#fffdf4',5)}}
function burst(x,y,r,k,col='#ffe35c'){if(k<=0||k>=1)return;const R=r*(.5+out(k)*.7);c.globalAlpha=1-inn(k);shape(()=>{for(let i=0;i<22;i++){const a=i*.2856,q=i%2?R*.55:R*(.85+rnd(i)*.3);c.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}c.closePath()},col,8);c.globalAlpha=1}
function text(s,x,y,size,col='#fff',k=1,r=0){if(k<=0)return;at(x,y,r,k,k,()=>{c.font=`900 ${size}px "Inter Display","Inter"`;c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.strokeStyle=INK;c.lineWidth=size*.2;c.strokeText(s,0,size*.05);c.fillStyle=col;c.fillText(s,0,0)})}
