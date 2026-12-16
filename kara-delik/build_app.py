# index.html -> app/index.html (iPhone'a eklenebilen, internetsiz çalışan sürüm)
import pathlib
d=pathlib.Path(__file__).parent;s=(d/'index.html').read_text()
R=[
('<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">',
 '<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">\n<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="icon-180.png">\n<link rel="icon" href="icon-192.png">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n<meta name="apple-mobile-web-app-title" content="Makyaj Odası">\n<meta name="theme-color" content="#eadcff">'),
('#top{position:fixed;top:0;left:0;right:0;display:flex;align-items:flex-start;justify-content:space-between;padding:10px 12px;',
 '#top{position:fixed;top:0;left:0;right:0;display:flex;align-items:flex-start;justify-content:space-between;padding:calc(10px + env(safe-area-inset-top)) calc(12px + env(safe-area-inset-right)) 10px calc(12px + env(safe-area-inset-left));'),
('#tg{position:fixed;top:84px;','#tg{position:fixed;top:calc(84px + env(safe-area-inset-top));'),
('#toast{position:fixed;left:50%;bottom:28px;','#toast{position:fixed;left:50%;bottom:calc(28px + env(safe-area-inset-bottom));'),
('<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>','<script src="three.min.js"></script>'),
("<button class=\"btn\" data-a=\"start\">Başla</button>${best>1?","<button class=\"btn\" data-a=\"start\">Başla</button>${ios&&!standalone?`<p class=\"hint\" style=\"margin-top:14px\">Uygulama gibi kullanmak için: Safari'de alttaki <b>Paylaş</b> düğmesine dokun, sonra <b>Ana Ekrana Ekle</b>.</p>`:''}${best>1?"),
("const NICE=[","const ios=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),standalone=navigator.standalone||matchMedia('(display-mode: standalone)').matches;\nconst NICE=["),
('</script>\n</body>',"</script>\n<script>if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>\n</body>"),
]
for a,b in R:
    assert s.count(a)==1,a; s=s.replace(a,b)
(d/'app'/'index.html').write_text(s)
print('app/index.html yazıldı')
