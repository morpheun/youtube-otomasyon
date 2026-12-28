// node render.js <sahne.js> <çıktı klasörü> [saniye saniye ...]  -> kareleri JPEG olarak yazar
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const [,,sc,outd,...ts]=process.argv;fs.mkdirSync(outd,{recursive:true});const b=await chromium.launch();const FPS=30,N=4;
const js=['cizim.js',sc].map(f=>fs.readFileSync(path.join(__dirname,f),'utf8')).join('\n');
const mk=async()=>{const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.setContent('<canvas id=k width=1080 height=1920></canvas>');await p.addScriptTag({content:js+';window.go=t=>{const k=document.getElementById("k");draw(k.getContext("2d"),t);return k.toDataURL("image/jpeg",.93)};window.dur=DUR'});return p};
const ps=await Promise.all([...Array(N)].map(mk));const D=await ps[0].evaluate(()=>dur);
const list=ts.length?ts.map((t,i)=>[i,+t]):[...Array(Math.round(D*FPS))].map((_,i)=>[i,i/FPS]);let n=0;
await Promise.all(ps.map(async p=>{while(n<list.length){const [i,t]=list[n++];const d=await p.evaluate(t=>go(t),t);fs.writeFileSync(`${outd}/${String(i).padStart(5,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}}));await b.close();console.log(list.length,'kare')})();
