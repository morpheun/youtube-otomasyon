// BİLET: 3D örnek sahne (çay ocağı, yılbaşı gecesi)
import * as T from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js';
import {GTAOPass} from 'three/examples/jsm/postprocessing/GTAOPass.js';
import {UnrealBloomPass} from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';
import * as D from '../../kat13/dunya.js';
import {katman} from './katman.js';
import Z from './zaman.json';
const {V,cl,lerp,sm,out,seg,rnd,std,mesh,box,tex}=D,W=1080,H=1920,RW=720,RH=1280;
const rn=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});rn.setSize(RW,RH,false);rn.shadowMap.enabled=true;rn.shadowMap.type=T.PCFSoftShadowMap;rn.toneMapping=T.ACESFilmicToneMapping;rn.toneMappingExposure=1;
const sc=new T.Scene(),cam=new T.PerspectiveCamera(45,W/H,.03,40);sc.environment=new T.PMREMGenerator(rn).fromScene(new RoomEnvironment(),.04).texture;sc.environmentIntensity=.26;sc.background=new T.Color('#0a0c14');
// ---- çay ocağı ----
const R=new T.Group();sc.add(R);const X=1.9,Zb=-1.9,Zf=2.3,HH=2.7;
const wall=tex(1024,1024,(x,w,h)=>{x.fillStyle='#2f7f7a';x.fillRect(0,0,w,h);for(let i=0;i<900;i++){x.fillStyle=`rgba(${rnd(i)>.5?'255,240,200':'0,20,30'},.035)`;x.fillRect(rnd(i+1)*w,rnd(i+2)*h,20+rnd(i+4)*90,10+rnd(i+6)*40)}x.fillStyle='#8a4d2a';x.fillRect(0,h*.62,w,h*.38);x.fillStyle='#a8623a';x.fillRect(0,h*.62,w,16);for(let i=0;i<9;i++){x.fillStyle='#6f3b1f';x.fillRect(i*114,h*.64,7,h*.36)}});
const wm=std('#fff',.85,{map:wall});const pl=(w,h,x,y,z,ry)=>{const m=mesh(new T.PlaneGeometry(w,h),wm,x,y,z,R);m.rotation.y=ry;return m};
pl(X*2,HH,0,HH/2,Zb,0);pl(X*2,HH,0,HH/2,Zf,Math.PI);pl(Zf-Zb,HH,-X,HH/2,(Zf+Zb)/2,Math.PI/2);pl(Zf-Zb,HH,X,HH/2,(Zf+Zb)/2,-Math.PI/2);
const fl=tex(512,512,x=>{for(let i=0;i<4;i++)for(let j=0;j<4;j++){x.fillStyle=(i+j)%2?'#b4553b':'#e6d2ab';x.fillRect(i*128,j*128,128,128)}});fl.wrapS=fl.wrapT=T.RepeatWrapping;fl.repeat.set(3,3);box(X*2,.05,Zf-Zb,std('#fff',.4,{map:fl}),0,-.03,(Zf+Zb)/2,R,0);box(X*2,.05,Zf-Zb,std('#3b2a22',.9),0,HH,(Zf+Zb)/2,R,0);
// pencere: karlı gece
const win=tex(512,640,()=>{});const drawWin=t=>win.redraw((x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#0b1740');g.addColorStop(1,'#3a5fa8');x.fillStyle=g;x.fillRect(0,0,w,h);for(let i=0;i<7;i++){const X=i*84-20,q=170+rnd(i)*190;x.fillStyle='#0a1130';x.fillRect(X,h-q,78,q);for(let a=0;a<3;a++)for(let b=0;b<6;b++)if(rnd(i*31+a*7+b)>.45){x.fillStyle='#ffcf6b';x.fillRect(X+10+a*22,h-q+16+b*38,13,18)}}x.fillStyle='#fff';for(let i=0;i<90;i++){const y=(rnd(i)*h+t*(50+rnd(i+3)*60))%h;x.globalAlpha=.5+rnd(i+2)*.5;x.beginPath();x.arc((rnd(i+9)*w+Math.sin(t+i)*14+w)%w,y,2+rnd(i+5)*4,0,7);x.fill()}x.globalAlpha=1});
const wood=std('#6d3a1e',.5);const wn=new T.Group();wn.position.set(-.72,1.62,Zb+.03);R.add(wn);const wp=mesh(new T.PlaneGeometry(1.1,1.3),new T.MeshBasicMaterial({map:win}),0,0,.01,wn);wp.castShadow=false;for(const s of[-1,1]){box(.08,1.42,.08,wood,s*.57,0,.03,wn);box(1.22,.08,.08,wood,0,s*.67,.03,wn)}box(.04,1.3,.05,wood,0,0,.03,wn);box(1.1,.04,.05,wood,0,.1,.03,wn);box(1.34,.05,.2,wood,0,-.73,.08,wn);
// ışık zinciri
const bulbs=[];const bc=['#ff4b3a','#ffd23a','#4bd06a','#4aa8ff','#ff7ad0'];const garland=(z,s)=>{const P=[];for(let i=0;i<=34;i++){const u=i/34;P.push(V(lerp(-X+.05,X-.05,u),2.42-Math.abs(Math.sin(u*Math.PI*3))*.2,z))}mesh(new T.TubeGeometry(new T.CatmullRomCurve3(P),120,.006,6),std('#16351f',.8),0,0,0,R);for(let i=1;i<34;i+=1.5|0||1){if(i%2)continue;const m=new T.MeshStandardMaterial({color:bc[(i/2)%5],emissive:bc[(i/2)%5],emissiveIntensity:2});const b=mesh(new T.SphereGeometry(.034,16,12),m,P[i].x,P[i].y-.035,P[i].z+s*.02,R);b.castShadow=false;b.scale.y=1.3;bulbs.push(m)}};garland(Zb+.08,1);garland(Zf-.08,-1);
// çerçeveler
const frame=(x,y,z,ry,w,h,f)=>{const g=new T.Group();g.position.set(x,y,z);g.rotation.y=ry;R.add(g);box(w+.08,h+.08,.04,std('#c79a4b',.35,{metalness:.7}),0,0,0,g);mesh(new T.PlaneGeometry(w,h),std('#fff',.6,{map:tex(400,400*h/w|0,f)}),0,0,.024,g)};
frame(.62,1.72,Zb+.03,0,.5,.62,(x,w,h)=>{x.fillStyle='#f3dfb5';x.fillRect(0,0,w,h);x.fillStyle='#b7352c';x.textAlign='center';x.font='900 200px "Inter Display","Inter"';x.fillText('31',w/2,h*.6);x.font='800 58px "Inter"';x.fillText('ARALIK',w/2,h*.82);x.fillRect(0,0,w,70)});
frame(1.36,1.78,Zb+.03,0,.42,.42,(x,w,h)=>{x.fillStyle='#e8f0ea';x.fillRect(0,0,w,h);x.fillStyle='#2b6b74';x.beginPath();x.moveTo(0,h);x.lineTo(w*.4,h*.35);x.lineTo(w*.65,h*.65);x.lineTo(w*.8,h*.5);x.lineTo(w,h);x.fill();x.fillStyle='#f0a53a';x.beginPath();x.arc(w*.75,h*.25,40,0,7);x.fill()});
// ocak tezgâhı (karşı duvar)
const ct=new T.Group();ct.position.set(0,0,Zf-.35);ct.rotation.y=Math.PI;R.add(ct);box(3.4,.95,.55,std('#7d4323',.5),0,.475,0,ct,.02);box(3.5,.06,.65,std('#d9c7a2',.3),0,.98,.02,ct,.02);for(let i=0;i<6;i++)box(.46,.7,.03,std('#94542d',.5),-1.4+i*.56,.48,.28,ct,.015);
const chrome=std('#d6dbe0',.18,{metalness:.95}),cop=std('#c9713a',.28,{metalness:.9});
const pot=(x,y,s,m)=>{const g=new T.Group();g.position.set(x,y,0);g.scale.setScalar(s);ct.add(g);const pr=[[.001,0],[.13,0],[.16,.05],[.155,.13],[.11,.2],[.07,.215],[.001,.22]].map(p=>new T.Vector2(...p));mesh(new T.LatheGeometry(new T.SplineCurve(pr).getPoints(40),40),m,0,0,0,g);mesh(new T.SphereGeometry(.022,16,12),std('#1c1c20',.4),0,.24,0,g);const sp=mesh(new T.CylinderGeometry(.014,.03,.17,16),m,.19,.13,0,g);sp.rotation.z=-.8;const h=mesh(new T.TorusGeometry(.07,.013,10,24,3.6),std('#1c1c20',.4),-.15,.12,0,g);h.rotation.z=1.3};
box(.62,.42,.4,chrome,-.95,1.22,0,ct,.03);pot(-1.08,1.43,.8,cop);pot(-.76,1.43,.8,chrome);pot(-1.08,1.6,.55,cop);
for(const y of[1.55,1.95]){box(1.6,.035,.24,wood,.75,y,-.2,ct);for(let i=0;i<9;i++){const g=mesh(new T.CylinderGeometry(.035,.03,.1,20),std(['#e6543f','#f0b83a','#4a9fc4','#f3ead8'][(i+(y>1.6?1:0))%4],.5),.06+i*.175,y+.07,-.2,ct)}}
// masa
const TB=new T.Group();sc.add(TB);const TY=.72,TR=.6;const cl2=tex(1024,1024,(x,w)=>{const n=20,q=w/n;for(let i=0;i<n;i++)for(let j=0;j<n;j++){x.fillStyle=['#fbf3e4','#ec8a7d','#d8342f'][(i%2)+(j%2)];x.fillRect(i*q,j*q,q+1,q+1)}});
mesh(new T.CylinderGeometry(TR,TR,.035,72),[std('#c8302c',.85),std('#fff',.85,{map:cl2}),std('#8a4d2a',.8)],0,TY-.018,0,TB);const sk=mesh(new T.CylinderGeometry(TR,TR+.07,.3,120,1,true),std('#d8433b',.9,{side:T.DoubleSide}),0,TY-.18,0,TB);{const p=sk.geometry.attributes.position;for(let i=0;i<p.count;i++)if(p.getY(i)<0){const a=Math.atan2(p.getZ(i),p.getX(i)),r=TR+.05+Math.sin(a*18)*.028;p.setX(i,Math.cos(a)*r);p.setZ(i,Math.sin(a)*r)}sk.geometry.computeVertexNormals()}
mesh(new T.CylinderGeometry(.05,.07,TY,24),wood,0,TY/2,0,TB);
const glassM=new T.MeshPhysicalMaterial({color:'#fff',roughness:.05,transparent:true,opacity:.1,clearcoat:1,side:T.DoubleSide,depthWrite:false}),teaM=std('#b5340c',.12,{emissive:'#7a1c04',emissiveIntensity:.55,transparent:true,opacity:.94});const steam=[];const stT=tex(64,64,x=>{const g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,255,.5)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,64,64)});
const tea=(x,z)=>{const g=new T.Group();g.position.set(x,TY,z);TB.add(g);mesh(new T.LatheGeometry([[.001,.004],[.05,.004],[.072,.016],[.074,.02],[.05,.012],[.001,.01]].map(p=>new T.Vector2(...p)),40),std('#f6efe2',.25),0,0,0,g);mesh(new T.TorusGeometry(.066,.003,8,40),std('#d8322f',.4),0,.0175,0,g).rotation.x=1.57;const pr=[[.026,.014],[.036,.03],[.037,.05],[.028,.075],[.027,.085],[.036,.118]].map(p=>new T.Vector2(...p));const c=new T.SplineCurve(pr).getPoints(30);const gl=mesh(new T.LatheGeometry(c,40),glassM,0,0,0,g);gl.castShadow=false;gl.renderOrder=3;const ti=c.filter(p=>p.y<.1).map(p=>new T.Vector2(p.x-.002,p.y));mesh(new T.LatheGeometry([new T.Vector2(.001,.015),...ti,new T.Vector2(.001,.1)],40),teaM,0,0,0,g);mesh(new T.TorusGeometry(.036,.0012,6,40),std('#fff',.1),0,.118,0,g).rotation.x=1.57;
 const sp=mesh(new T.CapsuleGeometry(.004,.09,4,8),chrome,.058,.024,0,g);sp.rotation.set(1.57,0,.3);for(let i=0;i<5;i++){const s=new T.Sprite(new T.SpriteMaterial({map:stT,transparent:true,depthWrite:false,opacity:0}));g.add(s);steam.push([s,i/5,x])}};
tea(-.3,-.27);tea(.36,-.2);tea(.27,.33);tea(-.33,.26);
// biletler + peçete
const HAND='"Caveat","Segoe Print","Comic Neue","Inter"';
const ticket=(no,leke)=>tex(640,300,(x,w,h)=>{x.fillStyle='#fff4d6';x.fillRect(0,0,w,h);x.fillStyle='#1f8a5b';x.fillRect(0,0,w,74);x.fillRect(0,h-26,w,26);x.fillStyle='#fff';x.textAlign='center';x.font='900 50px "Inter Display","Inter"';x.fillText('YILBAŞI ÇEKİLİŞİ',w/2,55);x.fillStyle='#c4281f';x.font='900 104px "Inter Display","Inter"';x.fillText(no,w/2,200);x.fillStyle='#1f8a5b';x.font='800 34px "Inter"';x.fillText('BÜYÜK İKRAMİYE',w/2,250);if(leke){x.strokeStyle='rgba(120,60,15,.6)';x.lineWidth=13;x.beginPath();x.arc(w-34,h-30,78,0,7);x.stroke();x.fillStyle='rgba(140,75,20,.28)';x.beginPath();x.arc(w-34,h-30,74,0,7);x.fill();x.beginPath();x.arc(w-138,h-64,11,0,7);x.fill()}});
const tk=(no,leke,x,z,r)=>{const m=mesh(new T.PlaneGeometry(.23,.108),std('#fff',.8,{map:ticket(no,leke),side:T.DoubleSide}),x,TY+.003,z,TB);m.rotation.set(-1.57,0,r);return m};
tk('318 407',0,-.12,-.42,.3);tk('552 193',0,.14,.42,2.9);const tL=tk('704 826',1,.3,.07,-.35);
const nap=mesh(new T.PlaneGeometry(.36,.36),std('#fff',.95,{side:T.DoubleSide,map:tex(1024,1024,(x,w,h)=>{x.fillStyle='#fdfcf7';x.fillRect(0,0,w,h);x.strokeStyle='#e3e0d6';x.lineWidth=3;x.setLineDash([4,12]);x.strokeRect(34,34,w-68,h-68);x.setLineDash([]);x.fillStyle='rgba(0,0,0,.045)';x.fillRect(w/2-3,0,6,h);x.fillRect(0,h/2-3,w,6);x.fillStyle='#1c3f9e';x.textAlign='center';x.save();x.translate(w/2,300);x.rotate(-.04);x.transform(1,0,-.18,1,0,0);x.font='italic 700 112px '+HAND;x.fillText('KİME ÇIKARSA',0,-30);x.font='italic 900 98px '+HAND;x.fillStyle='#c4281f';x.fillText('DÖRDE BÖLERİZ',0,120);x.restore();x.lineWidth=9;x.lineCap='round';const ad=['Kerem','Tako','Selo','Nazlı'],c=['#1c3f9e','#222','#1c3f9e','#b32a6a'];ad.forEach((n,i)=>{const X=270+(i%2)*490,Y=620+(i>>1)*200;x.save();x.translate(X,Y);x.rotate(-.1+rnd(i)*.12);x.transform(1,0,-.25,1,0,0);x.fillStyle=x.strokeStyle=c[i];x.font='italic 700 92px '+HAND;x.fillText(n,0,0);x.beginPath();x.moveTo(-130,34);x.bezierCurveTo(-30,70,40,-6,150,30);x.stroke();x.restore()})})}),0,TY+.002,.02,TB);nap.rotation.set(-1.57,0,.06);
const pen=mesh(new T.CapsuleGeometry(.007,.15,6,14),std('#1c3f9e',.3),-.2,TY+.01,.05,TB);pen.rotation.set(1.57,0,.5);
// radyo
const rd=new T.Group();rd.position.set(-.05,TY,-.0);TB.add(rd);rd.visible=false;
// tepe lambası
const lp=new T.Group();lp.position.set(0,2.2,0);sc.add(lp);mesh(new T.ConeGeometry(.3,.2,48,1,true),std('#1f6d52',.4,{side:T.DoubleSide,metalness:.3}),0,0,0,lp);mesh(new T.CylinderGeometry(.008,.008,.6,8),std('#111',.6),0,.36,0,lp);const lb=mesh(new T.SphereGeometry(.06,20,16),new T.MeshStandardMaterial({color:'#fff',emissive:'#ffdf9e',emissiveIntensity:3}),0,-.06,0,lp);lb.castShadow=false;
// ---- karakterler ----
const K=D.kid({ust:'#f07a1c'}),Ta=D.kid({tip:'bere',ust:'#3f7fd0',sac:'#1d1512',ten:'#e2a27a',bant:false}),Se=D.kid({tip:'duz',ust:'#4d9a5b',sac:'#6a4526',ten:'#f3c3a2',goz:'#3f6a4a',bant:false}),Na=D.kid({tip:'topuz',ust:'#f3ead8',sac:'#4a2413',ten:'#f0b792',goz:'#4d3a20',bant:false});sc.add(K,Ta,Se,Na);
const SY=-.06;const yer=()=>{K.position.set(0,SY,-.83);K.rotation.y=0;Ta.position.set(.72,SY,.44);Ta.rotation.y=-2.15;Na.position.set(0,SY,.88);Na.rotation.y=Math.PI;Se.position.set(-.72,SY,.44);Se.rotation.y=2.15;for(const g of[K,Ta,Se,Na])g.visible=true};
const tH=mesh(new T.PlaneGeometry(.2,.094),std('#fff',.8,{map:ticket('704 826',1),side:T.DoubleSide,emissive:'#fff',emissiveIntensity:.05}),0,0,0,sc);
// ışık
const hemi=new T.HemisphereLight('#ffe9c8','#5a3524',.42);sc.add(hemi);const spot=(c,i,p,q,a,sh=1)=>{const l=new T.SpotLight(c,i,0,a,.75,1.6);l.position.set(...p);l.target.position.set(...q);if(sh){l.castShadow=true;l.shadow.mapSize.set(1536,1536);l.shadow.bias=-.0004;l.shadow.normalBias=.015;l.shadow.radius=5}sc.add(l,l.target);return l};
const key=spot('#ffd9a0',13,[0,2.12,0],[0,0,0],1.32),fil=spot('#ffc890',4,[.8,1.7,1.4],[0,1,-.8],.8),fi2=spot('#ffc890',4.5,[-.5,1.75,-1.3],[0,1,.9],.95);const rimB=new T.PointLight('#5a8dff',4,5,1.6);rimB.position.set(-.9,1.8,-1.6);const rimO=new T.PointLight('#ff9a4a',2.6,5,1.6);rimO.position.set(1.3,1.9,1.9);sc.add(rimB,rimO);
const co=new EffectComposer(rn,new T.WebGLRenderTarget(RW,RH,{type:T.HalfFloatType,samples:4}));co.addPass(new RenderPass(sc,cam));const ao=new GTAOPass(sc,cam,RW,RH);ao.updateGtaoMaterial({radius:.22,distanceExponent:1.4,thickness:1,scale:1.15,samples:8});ao.updatePdMaterial({lumaPhi:10,depthPhi:2,normalPhi:3,radius:5,rings:2,samples:8});co.addPass(ao);co.addPass(new UnrealBloomPass(new T.Vector2(RW/2,RH/2),.3,.55,.88));co.addPass(new OutputPass());
const mix=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));const look=(p,q,f,r=0)=>{cam.position.set(...p);cam.up.set(Math.sin(r),Math.cos(r),0);cam.lookAt(...q);cam.fov=f;cam.updateProjectionMatrix()};
const blink=(t,o=0)=>{const q=(t*.4+o)%1;return q>.95?Math.sin((q-.95)/.05*Math.PI):0};const talk=t=>Math.abs(Math.sin(t*15))*.6+.4*Math.abs(Math.sin(t*23+1));
const ELL={L:[-.17,.74,.3],Rr:[.17,.74,.3],Lr:[1.7,0,.2],Rrr:[1.7,0,-.2]};
const KOR={lid:.02,low:0,bry:1.25,brr:-.6,pup:.68};
function ciz(t){yer();tL.visible=t>=Z.pecete[0]&&t<Z.pecete[1];drawWin(t);TB.visible=true;tH.visible=false;lp.visible=true;wn.visible=true;lp.rotation.z=Math.sin(t*1.3)*.03;bulbs.forEach((m,i)=>m.emissiveIntensity=(Math.floor(t*2.5)+i)%3?1.6:.35);
 steam.forEach(([s,o,x])=>{const q=(t*.42+o+Math.abs(x))%1;s.position.set(Math.sin(q*5+o*9)*.018,.13+q*.2,0);s.scale.setScalar(.04+q*.08);s.material.opacity=Math.sin(q*Math.PI)*.3});
 key.intensity=3.4;fil.intensity=3.4;fi2.intensity=4.2;rimB.intensity=4;hemi.intensity=.42;
 const is=k=>t>=Z[k][0]&&t<Z[k][1],q=k=>(t-Z[k][0])/(Z[k][1]-Z[k][0]);
 Ta.pose({...ELL,lid:.15+.8*blink(t,.2),mc:1.2});Na.pose({...ELL,lid:.18+.8*blink(t,.5),mc:.9});Se.pose({...ELL,lid:.2+.8*blink(t,.8),mc:.5});
 if(is('cep')){const k=q('cep'),u=t;const gl=sm(seg(u,.2,.7))-sm(seg(u,1.35,1.8));Ta.visible=Na.visible=Se.visible=false;
  K.pose({...KOR,gx:gl*.9*Math.sin(u*2.2),gy:-.15,hx:.1,hy:Math.sin(u*2.1)*.12,mw:.034,mh:.012+talk(t)*.014,L:[-.13,.76,.31],Lh:'tut',Lr:[.5,.3,-.15],Rr:[.17,.82,.3],Rh:'tut',Rrr:[.5,-.3,.15],y:Math.sin(t*9)*.002});
  tH.visible=true;tH.position.set(.015+Math.sin(t*41)*.002,.875,-.44);tH.rotation.set(-.12,0,.05+Math.sin(t*37)*.012);
  look(mix([.2,1.12,.5],[.05,1.12,.3],sm(k)),mix([0,.93,-.8],[0,.94,-.8],sm(k)),lerp(46,44,k),.03)}
 else if(is('tako')){const k=q('tako'),u=t-Z.tako[0];const a=sm(seg(u,.1,.5)),w=Math.sin(u*9)*.05*a;K.visible=false;wn.visible=true;
  Ta.position.set(.34,SY+.2*a,.8);Ta.rotation.y=Math.PI+.2;Ta.pose({lid:.12,low:.35*a,bry:1,brr:.1,mw:.07,mh:.018+talk(t)*.05*a+.01,hx:-.12*a,hz:w*.8,lean:-.08*a,L:[lerp(-.2,-.38,a),lerp(.75,1.2,a)+w,.12],Lh:'dur',Lr:[0,0,.4],Rr:[lerp(.2,.4,a),lerp(.75,1.16,a)-w,.12],Rh:'dur',Rrr:[0,0,-.4]});
  Na.position.set(-.18,SY,.98);Na.rotation.y=Math.PI-.1;Na.pose({...ELL,gx:-.9,gy:.35,hy:-.35,lid:.45,bry:.6,brr:-.1,mc:1.5,mw:.05,hx:-.03});Se.position.set(-.66,SY,.62);Se.rotation.y=2.6;Se.pose({...ELL,gx:-.8,gy:.4,hy:-.3,lid:.25,mw:.05,mh:.018,bry:.9});
  look(mix([-.12,1.28,-1.2],[.02,1.25,-.92],sm(k)),mix([.02,1.08,.8],[.12,1.17,.8],sm(k)),lerp(52,48,k),-.02+Math.sin(t*2)*.008)}
 else if(is('pecete')){const k=q('pecete');K.visible=false;Ta.visible=Na.visible=Se.visible=false;lp.visible=false;key.intensity=1.15;fil.intensity=fi2.intensity=.5;hemi.intensity=.2;look(mix([.02,1.66,.3],[.03,1.5,.24],sm(k)),mix([.02,TY,.08],[.03,TY,.07],sm(k)),40,lerp(-.1,-.02,k))}
 else if(is('soru')){const k=q('soru'),u=t-Z.soru[0];const a=sm(seg(u,.15,.8));K.visible=false;
  const st={lid:.02,bry:.2,brr:.35,pup:.8,mc:-.4,gy:.05,lean:.16*a,hx:-.1*a};Ta.position.set(.43,SY,.78);Ta.rotation.y=-2.72;Ta.pose({...ELL,...st,lean:.26*a,mw:.04,mh:u>.3&&u<1.8?.01+talk(t)*.028:0});Na.position.set(.0,SY+.05,1.12);Na.pose({...ELL,...st});Se.position.set(-.43,SY,.78);Se.rotation.y=2.72;Se.pose({...ELL,...st,brr:-.3});rimB.intensity=7;key.intensity=lerp(3.2,2.2,a);
  look(mix([.0,1.3,-1.45],[0,1.22,-1.0],sm(k)),mix([0,1.06,.7],[.0,1.08,.7],sm(k)),lerp(56,54,k),.02)}
 else{const u=t-Z.bos[0],k=q('bos');Ta.visible=Na.visible=Se.visible=false;key.intensity=2.6;rimB.intensity=8;const s=cl(u/.4);
  const y=u>1.35,z=sm(seg(u,1.7,2.0));K.pose({...KOR,pup:y?.75:.5,gx:y?lerp(0,-.8,sm(seg(u,2.3,2.5))):Math.sin(u*4.6)*.75,gy:.0,hy:y?0:Math.sin(u*4.6)*.08,hx:.02,mw:y?lerp(.034,.075,z):.04,mh:y&&u<1.7?.026:0,mc:y?1.9:-.9,bry:y?1.0:1.25,brr:y?-.3:-.6,low:y?.3*z:0,...ELL,Lh:'yumruk',Rh:'yumruk',y:Math.sin(t*30)*.0015});look(mix([0,1.22,.62],[0,1.2,.34],sm(k)),mix([0,.98,-.8],[0,.97,-.8],sm(k)),44,Math.sin(t*1.5)*.012)}
 steam.forEach(([s])=>{s.visible=s.getWorldPosition(V(0,0,0)).distanceTo(cam.position)>.75}); // yakın buhar AO'da siyah kutu olur
 co.render()}
const ust=katman(Z);const cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d');
window.DUR=Z.bos[1];window.go=t=>{ciz(t);x.imageSmoothingQuality='high';x.drawImage(rn.domElement,0,0,W,H);const g=x.createRadialGradient(W/2,H*.48,W*.5,W/2,H*.5,H*.64);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(10,4,0,.55)');x.fillStyle=g;x.fillRect(0,0,W,H);ust(x,t);return cv.toDataURL('image/jpeg',.94)};window.ready=1;
