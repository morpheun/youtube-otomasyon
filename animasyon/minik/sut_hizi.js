// "Babamın şutu 10.000 km/sa" - 17 sn, sonu başına bağlanır
const DUR=17,G=1500,BX=235,MX=770,BR=44;
const T={s1:1.5,s2:4.1,s3:6.9,s4:10.3,k4:11.75,pass:12.75,globe:13.05,back:14.6,hit:14.95,catch:15.5};
function bg(t){let g=c.createLinearGradient(0,0,0,G);g.addColorStop(0,'#3fa9f5');g.addColorStop(1,'#c9efff');c.fillStyle=g;c.fillRect(-600,-900,2400,G+900);
 c.fillStyle='#fff';for(let i=0;i<4;i++){const x=((i*420+t*14)%1700)-300,y=690+rnd(i)*170;c.globalAlpha=.9;for(const [a,b,r] of [[0,0,52],[56,-24,64],[120,0,50]]){c.beginPath();el(x+a,y+b,r,r*.72);c.fill()}c.globalAlpha=1}
 // apartmanlar
 [['#f3c79b',-180,470],['#e79a86',90,380],['#f6dd9d',330,520],['#b9d3b0',610,410],['#e9b7c4',860,490],['#f3c79b',1120,400]].forEach(([col,x,h],i)=>{shape(()=>c.rect(x,G-120-h,240,h),col,6,'#8b6a62');for(let r=0;r<4;r++)for(let k=0;k<3;k++){if(120+r*96>h-30)continue;shape(()=>c.rect(x+28+k*68,G-120-h+36+r*96,44,54),rnd(i*20+r*3+k)>.7?'#ffe9a6':'#8fc3dc',4,'#8b6a62')}});
 // çit + çim
 for(let i=-6;i<24;i++)shape(()=>{const x=i*84;c.moveTo(x,G-60);c.lineTo(x,G-196);c.lineTo(x+36,G-226);c.lineTo(x+72,G-196);c.lineTo(x+72,G-60);c.closePath()},'#fff3dc',5,'#b48b62');
 g=c.createLinearGradient(0,G-90,0,H);g.addColorStop(0,'#7ed957');g.addColorStop(1,'#3f9b3a');c.fillStyle=g;c.fillRect(-600,G-90,2400,1300);
 c.fillStyle='rgba(255,255,255,.10)';for(let i=-3;i<8;i++){c.beginPath();c.moveTo(i*300,G-90);c.lineTo(i*300+150,G-90);c.lineTo(i*400-20,H+500);c.lineTo(i*400-240,H+500);c.fill()}
 for(let i=0;i<46;i++){const x=-300+rnd(i+50)*1700,y=G+40+rnd(i+90)*420;shape(()=>{c.moveTo(x-10,y-16);c.lineTo(x,y);c.lineTo(x+4,y-22);c.lineTo(x+8,y);c.lineTo(x+18,y-14)},null,5,'#37883a')}}
function goal(bulge=0,hole=0,sh=0){const x=850+sh,t=G-430,b=G+8,r=1060+sh;
 c.strokeStyle='rgba(255,255,255,.85)';c.lineWidth=5;const bx=(u,v)=>x+(r-x)*u+bulge*Math.sin(Math.PI*cl(v))*u*210;
 for(let i=0;i<=9;i++){c.beginPath();for(let j=0;j<=12;j++)c.lineTo(bx(i/9,j/12),lerp(t+i*5,b,j/12));c.stroke()}
 for(let j=0;j<=12;j++){c.beginPath();for(let i=0;i<=9;i++)c.lineTo(bx(i/9,j/12),lerp(t+i*5,b,j/12));c.stroke()}
 if(hole){c.save();c.beginPath();el(965+sh,G-205,78,84);c.fillStyle='#fff3dc';c.fill();c.clip();c.fillStyle='#8fc3dc';c.fillRect(800,G-400,400,300);c.restore();shape(()=>{for(let i=0;i<16;i++){const a=i*.3927,q=i%2?68:98;c.lineTo(965+sh+Math.cos(a)*q,G-205+Math.sin(a)*q)}c.closePath()},null,7)}
 limb([x,t,(x+r)/2,t+18,r,t+44],16,'#fff',6)}
const post=(sh=0)=>limb([850+sh,G-430,850+sh,G-200,850+sh,G+8],22,'#fff',7);
const HB=[MX-190,G-205];// donmuş kare: topun yeri
function panic(t){const j=Math.sin(t*70)*4;return{ex:-.9,ey:.1,pr:.24,m:'scream',brow:-1.1,hair:1,gl:[-164+j,-215],gr:[168-j,-245],glr:-.5,grr:.45,gs:1.06,sp:40,rot:.05}}
const kickPose=k=>({fr:[lerp(62,205,k),lerp(0,-150,k)],frr:-.9*k,lean:-.17*k,hl:[-190,lerp(-230,-330,k)],hr:[lerp(170,150,k),lerp(-230,-370,k)],m:'grin',brow:.8,ex:.8});
const windPose=k=>({fr:[lerp(62,-120,k),lerp(0,-105,k)],frr:.9*k,lean:.13*k,hl:[-190,-300],hr:[190,-330],m:'teeth',brow:1,ex:.8});
function label(n,t,t0,col){text(n,W/2,300,n.length>5?170:200,col,back(seg(t,t0,t0+.22)),Math.sin((t-t0)*3)*.015);text('KM/SA',W/2,440,84,'#fff',back(seg(t,t0+.08,t0+.3)))}
const tick=(t,t0)=>{const k=back(seg(t,t0,t0+.2));if(k>0)at(W/2,585,0,k,k,()=>{shape(()=>el(0,0,64,64),'#27c25b');shape(()=>{c.moveTo(-28,2);c.lineTo(-8,24);c.lineTo(30,-22)},null,17,'#fff')})};
function cam(z,fx,fy,sh=0,t=0){c.translate(W/2+Math.sin(t*91)*sh,H/2+Math.cos(t*77)*sh);c.scale(z,z);c.translate(-fx,-fy)}
function frozen(t,k){ // açılış karesi
 c.save();cam(1.08+.2*k,lerp(530,600,k),lerp(1020,1110,k),9,t);bg(t);goal();const b=(1-k)*30;
 for(let i=0;i<14;i++){c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=5+rnd(i)*7;const y=G-520+i*42,x=((rnd(i+Math.floor(t*24))*900))-250;c.beginPath();c.moveTo(x,y);c.lineTo(x+240,y);c.stroke()}
 shadow(BX,G+6,170);baba(BX,G,{...kickPose(1),slipR:false,m:'scream',brow:-1,pr:.28});slipper(BX+200,G-560+Math.sin(t*9)*8,t*2);
 post();shadow(MX,G+6,100);minik(MX,G,panic(t));
 flame(HB[0]-b,HB[1],470,82,t);ball(HB[0]-b,HB[1],58,t*20,1.12,.92);c.restore()}
function draw(ctx,t){c=ctx;c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,W,H);
 if(t<T.s1){frozen(t,out(t/1.5));text('10.000',W/2,300,215,'#ff4b2b',t<.12?1+.12*(1-t/.12):1);text('KM/SA ŞUT!',W/2,460,104,'#fff');const k=seg(t,1.36,1.5);if(k>0){c.fillStyle=`rgba(255,255,255,${k})`;c.fillRect(0,0,W,H)}return}
 if(t<T.s2){const u=t-T.s1;c.save();cam(1.06,540,1010);bg(t);goal();post();
  const w=seg(u,.05,.25),kk=seg(u,.25,.38),ret=seg(u,.6,.9);const p=u<.25?windPose(w*.35):kickPose(kk*.3*(1-ret));
  shadow(BX,G+6,170);baba(BX,G,{...p,m:u>1.9?'flat':'smile',brow:.2});
  const bx=lerp(BX+165,MX-92,sm(seg(u,.32,1.75)));const y1=u>1.75;
  shadow(MX,G+6,100);const yaw=Math.sin(cl((u-.35)/1.1)*Math.PI);const st=sm(seg(u,1.6,1.85));
  minik(MX,G,{ex:-.7,ey:.3,lid:y1?.0:lerp(.35,.8,yaw),m:yaw>.35&&!y1?'o':y1?'grin':'flat',gl:[lerp(-120,-112,st),lerp(-150,-58,st)],glr:lerp(-.25,3.0,st)*(st>.5?1:.3),gr:yaw>.2&&!y1?[70,-160]:[144,-130],rot:-.07*st,sy:1+.03*yaw});
  shadow(bx,G+8,42);ball(bx,G-BR+8,BR,(bx-BX)/BR);if(y1)minikGloveTop(bx);c.restore();label('10',t,T.s1,'#fff');tick(t,T.s1+1.9);
  const f=1-seg(u,0,.14);if(f>0){c.fillStyle=`rgba(255,255,255,${f})`;c.fillRect(0,0,W,H)}return}
 if(t<T.s3){const u=t-T.s2,K=.55,A=.85;const hit=seg(u,A,A+.75),sh=u>A&&u<A+.3?10*(1-(u-A)/.3):0;c.save();cam(1.06,540,1010,sh,t);bg(t);goal(Math.sin(hit*Math.PI)*.12);post();
  const r=seg(u,.95,1.3);shadow(BX,G+6,170);baba(BX,G,u<K-.1?windPose(sm(seg(u,.1,.42))*.8):{...kickPose(back(seg(u,K-.1,K+.05))*.8*(1-sm(r))),m:u>1.5?'o':'grin',brow:u>1.5?-.4:.8});
  const sl=out(hit)*62,mx=MX-40+sl;const wob=u>A?Math.sin((u-A)*30)*Math.exp(-(u-A)*4)*.12:0;
  shadow(mx,G+6,100);const ok=u>A+.8;
  minik(mx,G,u<A?{ex:-.9,m:'teeth',brow:.9,gl:[-150,-150],gr:[-52,-96],glr:-.6,grr:-.35,sp:48,duck:.3}:{ex:ok?0:-.6,m:ok?'grin':'teeth',brow:ok?0:.9,lid:0,gl:[-124,-128],gr:[-50,-88],glr:-.55,grr:.2,rot:.13*(1-hit)+wob,sx:1-.1*(1-hit),sp:48,hair:(1-hit)*.7,duck:.2});
  if(u<A){const k=seg(u,K,A),bx=lerp(BX+190,mx-120,k),by=u<K?G-BR+8:lerp(G-120,G-190,k);if(u>K){for(let i=0;i<5;i++){c.strokeStyle='rgba(255,255,255,.8)';c.lineWidth=9;c.beginPath();c.moveTo(bx-60,by-32+i*16);c.lineTo(bx-190-rnd(i)*70,by-32+i*16);c.stroke()}}ball(u<K?BX+165:bx,by,BR,k*9,u<K?1:1.2,u<K?1:.86)}
  else{ball(mx-104,G-128,BR,3,1-.2*(1-hit),1);glove(mx-66,G-84,.5,.92)}
  burst(mx-120,G-185,150,seg(u,A,A+.22));puff(mx-20,G,seg(u,A+.05,A+.6),7,.8,3);puff(BX+190,G,seg(u,K,K+.4),5,.6,5);
  if(u>A)shape(()=>{c.moveTo(MX-60,G+14);c.lineTo(MX-60+sl,G+14);c.moveTo(MX+10,G+18);c.lineTo(MX+10+sl,G+18)},null,8,'#5b7f2d');
  c.restore();label('100',t,T.s2,'#ffe35c');tick(t,T.s2+A+.85);return}
 if(t<T.s4){const u=t-T.s3,K=.7,A=.84,P=1.9,Hh=2.12;const str=u>A?out(seg(u,A,A+.35)):0,rel=seg(u,P,P+.14);const pull=str*(1-rel);
  const sh=u>K&&u<A+.6?22*(1-(u-K)/.75):u>Hh&&u<Hh+.3?16*(1-(u-Hh)/.3):0;c.save();cam(1.06+.12*pull,540+pull*230,1010+pull*110,sh,t);bg(t);goal(pull*1.0);if(u<A||u>P)post();
  const wk=sm(seg(u,.1,.55)),oops=u>Hh;const fall=out(seg(u,Hh,Hh+.4));
  shadow(BX,G+6,170);
  baba(BX-fall*40,G,u<K-.08?{...windPose(wk),rot:Math.sin(u*60)*.012*wk}:!oops?{...kickPose(back(seg(u,K-.08,K+.06))*(1-sm(seg(u,1.2,1.5)))),m:u>1.3?'grin':'teeth'}:{rot:-.3*Math.sin(cl((u-Hh)/.9)*Math.PI),m:'teeth',brow:-1,ex:Math.cos(u*20)*.8,ey:Math.sin(u*20)*.8,pr:.3,hl:[-230,-420],hr:[200,-430]});
  const mx=MX-20+pull*250-rel*(1-seg(u,P+.14,P+.5))*30,my=G-pull*90;shadow(Math.min(mx,1000),G+6,100);
  const j=pull>.9?Math.sin(u*80)*5:0;
  minik(mx+j,my,u<A?{ex:-.9,m:'worry',brow:-.5,gl:[-150,-150],gr:[-52,-96],glr:-.5,grr:-.3,duck:.4,sp:52}:u<P+.14?{ex:-.5,m:'scream',brow:-1,pr:.28,gl:[-126,-120],gr:[-62,-80],glr:-.8,grr:.2,sx:.88,sy:1.06,rot:.3*pull,hair:1,sp:58}:{m:'grin',ex:-.8,gl:[-160,-210],gr:[160,-240],glr:-.4,grr:.4,sy:1+.08*Math.sin((u-P)*18)*Math.exp(-(u-P)*4)});
  if(u<K)ball(BX+165,G-BR+8,BR);else if(u<A){const k=seg(u,K,A),bx=lerp(BX+190,MX-120,k);flame(bx,G-175,240,48,t,['#fff','#c9efff','#fff']);ball(bx,G-175,BR,k*20,1.35,.76)}
  else if(u<P)ball(mx+j-128,my-150,BR,4,.76,1.1);
  else{const k=seg(u,P,Hh);if(u<Hh){const bx=lerp(MX-60,BX+110,k),by=lerp(G-180,G-545,k);ball(bx,by,BR,-k*20,1.25,.82,.6)}else{const q=u-Hh;ball(BX+120+q*230,Math.min(G-BR+8,G-600-q*620+q*q*1900),BR,q*8)}}
  if(u>=A&&u<P){post()}
  burst(MX-110,G-180,240,seg(u,A,A+.26));burst(BX+90,G-560,190,seg(u,Hh,Hh+.26),'#fff');puff(BX+190,G,seg(u,K,K+.5),9,1,7);
  if(oops)for(let i=0;i<4;i++){const a=u*6+i*1.57;text('★',BX-30+Math.cos(a)*135,G-705+Math.sin(a)*30,62,'#ffe35c')}
  c.restore();label('1.000',t,T.s3,'#ff9a1f');tick(t,T.s3+P+.12);return}
 if(t<T.globe||t>=T.back){ // 10.000
  const A=t<T.k4;
  if(t>=T.k4&&t<T.pass-.28){const k=seg(t,T.k4,T.k4+.75);frozen(t,out(k));label('10.000',t,T.s4,'#ff4b2b');const f=1-seg(t,T.k4,T.k4+.1);if(f>0){c.fillStyle=`rgba(255,255,255,${f})`;c.fillRect(0,0,W,H)}return}
  const u=t-T.s4,ch=seg(t,T.s4+.15,T.k4);const end=t>=T.back,e=t-T.back;const hs=end&&t>T.hit?18*Math.exp(-(t-T.hit)*7):0;
  const esc=!end&&!A;const zz=esc?1.08:end?lerp(1.06,1.2,sm(seg(t,T.catch,T.catch+.5))):lerp(1.06,1.2,sm(ch)),fx=esc?575:end?lerp(540,610,sm(seg(t,T.catch,T.catch+.5))):lerp(540,430,sm(ch)),fy=esc?1040:end?lerp(1010,1040,sm(seg(t,T.catch,T.catch+.5))):lerp(1010,1080,sm(ch));
  c.save();cam(zz,fx,fy,A?ch*16:t<T.back?20:hs,t);bg(t);goal(0,t>=T.pass-.05);post();
  if(A&&ch>.1){c.globalAlpha=ch*.55;c.fillStyle='#ff4b1f';for(let i=0;i<12;i++){const a=i*.5236+t*.6;c.beginPath();c.moveTo(BX,G-330);c.lineTo(BX+Math.cos(a)*1700,G-330+Math.sin(a)*1700);c.lineTo(BX+Math.cos(a+.2)*1700,G-330+Math.sin(a+.2)*1700);c.fill()}c.globalAlpha=1}
  if(A){shadow(BX,G+6,170);baba(BX+Math.sin(t*80)*6*ch,G,{...windPose(back(seg(u,.1,.5))),belly:ch,brow:1.4,pr:.3});shadow(BX+175,G+8,42);ball(BX+175,G-BR+8,BR,0);for(let i=0;i<9;i++){const q=(t*1.6+rnd(i))%1;c.globalAlpha=ch*(1-q);shape(()=>c.roundRect(BX-190+rnd(i+4)*460,G-q*420,24,22,5),'#8a6a3d',5);c.globalAlpha=1}
   shadow(MX,G+6,100);minik(MX,G,{ex:-.9,m:ch>.45?'scream':'worry',brow:-.9,pr:lerp(.42,.25,ch),gl:[-160,-190+Math.sin(t*50)*8*ch],gr:[160,-210-Math.sin(t*50)*8*ch],sp:44,hair:ch*.5,duck:.15,rot:Math.sin(t*60)*.02*ch})}
  else if(!end){const d=back(seg(t,T.pass-.28,T.pass-.12)),k=seg(t,T.pass-.12,T.pass+.08),bx=lerp(HB[0],1500,inn(k));shadow(BX,G+6,170);baba(BX,G,{...kickPose(1-sm(seg(t,T.pass,T.pass+.25))),slipR:false,m:'o',brow:-.6});
   shadow(MX,G+6,110);minik(MX,G,{duck:1,sy:lerp(1,.6,d),sx:lerp(1,1.16,d),m:'teeth',brow:-1,lid:.95,gl:[-62,-330],gr:[62,-330],glr:.5,grr:-.5,sp:62});flame(bx,HB[1]-60*d,470,82,t);ball(bx,HB[1]-60*d,58,t*20,1.12,.92);burst(965,G-205,230,seg(t,T.pass-.02,T.pass+.25))}
  else{ // dönüş: top babayı arkadan vurur, Minik babayı yakalar
   const k=seg(t,T.back,T.hit),f=seg(t,T.hit,T.catch),got=t>=T.catch,g=t-T.catch;const cx=MX-10,cy=G+Math.max(0,Math.sin(cl(g/.35)*Math.PI))*0;
   const sq=got?Math.exp(-g*5)*Math.cos(g*22):0;
   if(!got){shadow(cx,G+6,100);minik(cx,G,{ex:-.9,ey:lerp(0,-.5,f),m:f>0?'o':'flat',brow:-.4,gl:[lerp(-150,-140,f),lerp(-150,-400,f)],gr:[lerp(150,130,f),lerp(-150,-400,f)],glr:-.2,grr:.2,sp:46});
    if(k<1){shadow(BX,G+6,170);baba(BX,G,{slipR:false,ex:k>.35?-.9:.8,m:k>.35?'scream':'flat',brow:-.7,pr:k>.35?.28:.45,hl:[-170,-230],hr:[k>.35?170:86,k>.35?-300:-600]});flame(lerp(-500,BX-190,k),G-240,430,74,t);ball(lerp(-500,BX-190,k),G-240,56,t*20,1.12,.92)}
    else{const X=lerp(BX,cx-370,sm(f)),Y=lerp(G-40,G-545,f)-Math.sin(f*Math.PI)*170;shadow(X,G+6,150,.15);baba(X,Y,{rot:lerp(.3,1.5708,sm(f)),slipR:false,m:'scream',brow:-1.2,pr:.26,ex:.5,hl:[-240,-480],hr:[230,-470],fl:[-110,0],fr:[120,-20]});burst(BX-120,G-240,280,seg(t,T.hit,T.hit+.28));const q=t-T.hit;ball(BX-190-q*260,G-240-q*700+q*q*1700,BR,q*9)}}
   else{shadow(cx,G+6,200,.28);const L=1-.12*sq;burst(cx-60,G-560,430,seg(t,T.catch,T.catch+.25));
    minik(cx,G,{sy:L,sx:2-L,m:'grin',brow:.1,ex:0,ey:g>.75?0:-.4,gl:[-140,-400],gr:[130,-400],glr:-.15,grr:.15,sp:54});
    baba(cx-370,G-545*L,{rot:1.5708,slipR:false,m:'grin',brow:-.5,ex:g>.55?.2:-.6,ey:.1,hl:[-230,-420],hr:[205,-470],fl:[-52,18],fr:[70,34+Math.sin(g*14)*16],lean:.05});
    puff(cx,G,seg(t,T.catch,T.catch+.6),9,1.1,2);
    for(let i=0;i<26;i++){const q=g-.02;if(q<0)break;const x=cx-60+(rnd(i)-.5)*900*out(q*1.6),y=G-420-rnd(i+7)*620*out(q*2.4)+q*q*420;at(x,y,q*8+i,1,1,()=>shape(()=>c.rect(-12,-8,24,16),['#ff4b2b','#ffe35c','#27c25b','#2463eb'][i%4],0))}}
  }
  c.restore();
  if(!end)label('10.000',t,T.s4,'#ff4b2b');else if(t>=T.catch){const k=back(seg(t,T.catch+.05,T.catch+.27));text('BABAYI',W/2,280,150,'#fff',k,-.03);text('TUTTU!',W/2,445,205,'#ffe35c',k,-.03)}
  const fl=t>T.pass-.02&&t<T.pass+.12?1-seg(t,T.pass-.02,T.pass+.12):0;if(fl>0){c.fillStyle=`rgba(255,255,255,${fl})`;c.fillRect(0,0,W,H)}
  return}
 // dünya turu
 {const u=t-T.globe,D=T.back-T.globe;const g=c.createRadialGradient(540,1000,100,540,1000,1200);g.addColorStop(0,'#2b2f77');g.addColorStop(1,'#0a0a22');c.fillStyle=g;c.fillRect(0,0,W,H);
 for(let i=0;i<90;i++){c.fillStyle=`rgba(255,255,255,${.35+.6*Math.abs(Math.sin(t*4+i))})`;c.beginPath();el(rnd(i)*W,rnd(i+200)*H,2+rnd(i+30)*4,2+rnd(i+30)*4);c.fill()}
 const R=330,z=lerp(.6,1,back(seg(u,0,.25))),a=-2.2+sm(u/D)*6.9;const px=Math.cos(a)*(R+120),py=Math.sin(a)*150,front=Math.sin(a)>-0.05;
 at(540,1030,-.32,z,z,()=>{const drawB=()=>{for(let i=26;i>0;i--){const b=a-i*.05;if((Math.sin(b)>-0.05)!=front)continue;c.globalAlpha=1-i/27;c.fillStyle=i%2?'#ff9a1f':'#ffe35c';c.beginPath();const r=34*(1-i/30)*(1+.35*Math.sin(b));el(Math.cos(b)*(R+120),Math.sin(b)*150,r,r);c.fill()}c.globalAlpha=1;ball(px,py,40*(1+.35*Math.sin(a)),t*15)};
  if(!front)drawB();shape(()=>el(0,0,R,R),'#2f8fe8',10);c.save();c.beginPath();el(0,0,R-5,R-5);c.clip();const o=(u*420)%1000;for(const dx of [-1000,0,1000]){const q=dx+o-200;for(const [x,y,w,h] of [[-120,-120,130,90],[-60,60,90,130],[170,-150,150,80],[230,20,110,150],[450,-60,160,120],[560,150,90,60],[700,-170,120,60]]){c.fillStyle='#4fc257';c.beginPath();el(x+q,y,w,h,.3);c.fill();c.beginPath();el(x+q+w*.6,y+h*.4,w*.6,h*.5);c.fill()}}
  c.fillStyle='rgba(10,10,50,.28)';c.beginPath();c.rect(-R,-R,2*R,2*R);el(-70,-70,R*1.05,R*1.05);c.fill('evenodd');c.restore();
  for(const s of [-1,1]){eye(s*84,-20,54,cl(px/300,-1,1),cl(py/150,-1,1),0)}mouth(0,95,'o',1.2);if(front)drawB()});
 text('DÜNYAYI',W/2,290,140,'#fff',back(seg(u,.1,.32)));text('DOLAŞTI!',W/2,440,165,'#ffe35c',back(seg(u,.2,.42)))}
}
function minikGloveTop(bx){glove(bx+4,G-104,3.14,.95)}
