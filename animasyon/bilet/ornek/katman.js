// İki örneğin ortak yazı katmanı (2D ve 3D aynı yazıyı kullanır)
export const katman=Z=>{const W=1080,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),Y='#ffd83d',R='#ff4a36';
const pop=(t,a)=>{const q=cl((t-a)/.16);return q<=0?0:1+.18*Math.sin(q*Math.PI)-(1-q)*.5};
const C=[[0,1.2,[['CEBİMDE'],['400 MİLYON VAR.',Y]]],[1.2,2.4,[['VE KİMSE'],['BİLMİYOR.',R]]],[2.4,3.7,[['“BANA ÇIKSA'],['HEPİNİZE']]],[3.7,4.9,[['EV ALIRIM!',Y],['EV!”',Y]]],[4.9,6.1,[['KİME ÇIKARSA']]],[6.1,7.3,[['DÖRDE BÖLERİZ.',Y]]],[7.3,8.2,[['“KEREM...']]],[8.2,9.5,[['SENDE NE VAR?”',Y]]]];
return(x,t)=>{const txt=(s,px,py,z,col='#fff',k=1)=>{if(k<=0)return;x.save();x.translate(px,py);x.scale(k,k);x.font=`900 ${z}px "Inter Display","Inter"`;x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.strokeStyle='rgba(8,6,10,.95)';x.lineWidth=z*.2;x.strokeText(s,0,0);x.fillStyle=col;x.fillText(s,0,0);x.restore()};
 for(const[a,b,l]of C)if(t>=a&&t<b){const k=t<.2?1:pop(t,a);l.forEach((q,i)=>txt(q[0],W/2,1455+(i-(l.length-1)/2)*122,q[0].length>13?92:106,q[1],k))}
 const a=Z.bos[0]+1.35;if(t>=a)txt('“BOŞ.”',W/2,1440,230,R,pop(t,a))}};
