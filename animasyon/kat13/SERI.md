# 13. KAT: seçimli 3D gerilim serisi

**Tek cümle:** 12 katlı binada asansör 13. katta durur; kapıda sen varsındır. İzleyici her bölümde iki seçenekten birini seçer.

- Türkçe, 35-40 saniye, dikey. Anlatıcı izleyiciye "sen" der. Aile dostu gerilim: kan yok, şiddet yok.
- 3D modeller, ışık, kamera ve efekt sesleri kodla yapılır. Anlatım ElevenLabs: anlatıcı Can Celikay, ikiz ve mesaj Yunus Demir (ElevenLabs v3, `oyun.py`). Bütün bölüm tek seferde, `oyun.json` içindeki duygu işaretleriyle oynatılır; cümleler ayrı ayrı okutulmaz, yapmacık çıkar. Görüntü sese göre zamanlanır (`zamanla.py`).
- Başlıkta bölüm numarası yerine olay yazılır. Yeni izleyici önceki bölümü bilmeden de anlamalı.

## Gizli gerçek (izleyiciye 5. bölüme kadar söylenmez)
13. kat, aynanın öbür tarafı. Orada her şey terstir. Kapıdaki kişi senin yansıman ve dışarı çıkmak için seninle yer değiştirmesi gerekiyor. Mesajları atan ise bu asansöre daha önce binip 13. katta kalmış olan sensin.

**Gizli ipuçları:** yara bandı sende sol yanakta, ikizde sağ yanakta. Göz renkleri farklı. Asansör aynasındaki yansıma 3. bölümde geç hareket eder. Son saniyede ikiz gülümser.

## Bölüm 1: Kapıda Sen Vardın (hazır)
| Süre | Anlatım | Görüntü |
|---|---|---|
| 0-3 | Kapı açıldı. Karşında, sen vardın. | **En heyecanlı an başta:** kırmızı koridor, ıslak ikizin |
| 3-6 | Üç dakika önce. Gece yarısı eve dönüyorsun. | Sıcak ışıklı giriş, asansöre biniş |
| 6-9 | Asansöre bindin. Yediye bastın. | Parmak 7'ye basar |
| 9-11 | Ama asansör, yedide durmadı. | Göstergede 5, 6, 7, 8 |
| 11-15 | On. On bir. On iki. Bu bina, on iki katlı. | Yüz giderek korkar, düğmeler 12'de biter |
| 15-18 | On üç. | Işıklar kırmızıya döner |
| 18-21 | Kapı açıldı. Karşında, sen vardın. | Açılışa döneriz |
| 21-23 | "Çabuk in! Asansör düşecek!" | İkiz bağırır |
| 23-30 | Mesaj, kendi numarandan: "Sakın inme. O, ben değilim." | Telefon |
| 30-32 | Halat kopuyor. Kapı kapanıyor. | Tel tel kopan halat |
| 32-38 | İner misin? Yoksa kalır mısın? | 1 İN / 2 KAL, geri sayım. Son an: ikiz gülümser |

## Bölüm 2: oylamaya göre
- **İN kazanırsa:** İnersin, ikizin içeri geçer, kapı kapanır. Asansör düşmez, aşağı iner. Koridordaki kapıların hepsinde senin adın yazar. Bir kapıdan annenin sesi gelir, telefon "açma" der. **AÇ / KAÇ**
- **KAL kazanırsa:** Kapı kapanır, halat dayanır, 7'de inersin. Evin kapısını açarsın: ikizin masada annenle yemek yiyor. Annen "bu kim?" der. **GİR / SAKLAN**

## Sonraki duraklar
3. Asansör aynasındaki yansıma yarım saniye geç hareket eder. **AYNAYI KIR / KONUŞ**
4. Mesaj atan kişi yerini söyler: bodrum. İkizin seni bekliyor. **GÜVEN / TERK ET**
5. Final: Yalnızca biriniz çıkabilir. Son kare ilk karenin aynısı, ama bu kez kapıda duran sensin.

## Kurallar
- İlk karede olayın ortasındayız, sakin sahneye 3. saniyede döneriz.
- 2-3 saniyede bir yeni çekim. İki seçeneğin de bir bedeli olur.
- Kazananı yorum sayısı belirler, sonuç bir sonraki bölümün açıklamasında dürüstçe yazılır.
- Karakterler ve mekânlar `dunya.js` içinde hazır; yeni bölüm için `bolumN/` altında replikler, zaman ve sahne yazılır.

## Üretim
`THREE_DIR=<three+esbuild klasörü> node render.js bolum1 KARELER` (24 fps, ~25 dk) · `python3 oyun.py bolum1 SES`, dökümü `SES/stt.json` olarak al, `python3 bolum1/zamanla.py SES`, sonra çizim · `python3 bolum1/ses.py SES ses.wav` · ffmpeg ile birleştir.
