# KAPTAN: interaktif hikâye serisi (Shorts)

İkinci tekil şahısla anlatılan ("sen") çizgi film tarzı ikilem hikâyesi. Her bölüm bir kararla biter.
İzleyici yorumlarda seçer, en çok seçilen cevapla sonraki bölüm gelir.

- Kanal: YouTube @morpheunn (vidIQ'da bağlı, platformAccountId `UCA2qlhOEhbyMChG1QjBVXpg`). Instagram vidIQ'ya bağlı değil.
- Yayın saati: her gün 13:00 (Europe/Istanbul).
- Format: 720x1280, 30fps, 55-80 sn, ses -14 LUFS.
- Kurgudur. YouTube'da "Değiştirilmiş/sentetik içerik" = Evet. Açıklamada "Bu hikâye kurgudur. Seslendirmeler yapay zekâ ile üretilmiştir."
- Aile dostu. Şiddet, küfür ve gerçek kulüp/oyuncu adı yok (forma siyah-beyaz çizgili, tribünde "1903" var, takım adı geçmez).
- Kanal sesi: `.claude/youtube/voice.md` (abartı sıfatlar yok, tek kısa CTA).

## Karakterler ve sesler (ElevenLabs, `story/tts.py`)
| Rol | Karakter | Ses | voice_id |
|---|---|---|---|
| anlatici | Anlatıcı, "sen" = kaptan | Can Celikay | vegUHi0I1NqMhkd4JDYi |
| emre | Emre, kaleci, çocukluk arkadaşın (7 yaşından beri) | Yunus Demir | 33iogtsm4mmnKNXaL3Yu |
| hoca | Teknik direktör, kel, sert | Recep Sağlık | QAABwpMjK3YR9pYW5FDO |

Müfettiş (6. bölüm, federasyon disiplin kurulu): gri saç, gözlük, gri takım ve kırmızı kravat (`ep6.inspector`). Kendi sesi yok, sözleri mesaj olarak gösterilip anlatıcı tarafından okunuyor.

Sesleri değiştirme. Yeni bir karakter gerekirse hesaptaki Türkçe seslerden seç ve bu tabloya ekle.

## Bölümler
1. **Derbiye 10 dakika** (61.7 sn): Kaptansın. Emre'nin telefonda "İlk yarı 2 gol yiyeceğim" dediğini duyuyorsun. Annesinin ameliyatı için borçlu (fatura 480.000 ₺). Karar: **SÖYLE / SUS**. Kazanan: **SUS**.
2. **Sustun** (56.2 sn): 12' ve 38' goller, 0-2. Devre arası Emre ağlıyor. Bilinmeyen numaradan mesaj: "Koridorda seni de gördük. Konuşursan, sen de batarsın." Hoca hesap soruyor, takım sana dönüyor. Karar: **GERÇEĞİ SÖYLE / EMRE'Yİ KORU**. Kazanan: **EMRE'Yİ KORU**.
3. **Suçu Üstlendin** (75.8 sn): "Suç bende hocam." Emre ikinci yarıda 52' ve 67' kurtarışlar yapıyor. 74' senin kafa golün, 88' Emre'nin uzun topuyla 2-2, 90+3' Emre penaltı kurtarıyor. Maç sonu Emre'ye mesaj geliyor: "Maçı sen bozdun. Parayı yarın akşama kadar getir." Para ameliyata gitmiş. Senin derbi primin yatıyor: 480.000 ₺, borçla birebir aynı. Karar: **PRİMİNİ VER / POLİSE GİT**. Kazanan: **PRİMİNİ VER** (vidIQ kredisi yetmediği için kullanıcı bildirdi).
4. **Primini Verdin** (58.4 sn): Gece otoparkta primi Emre'ye veriyorsun, karanlıktaki bir arabadan flaş patlıyor. Ertesi gece Emre parayı siyah bir arabaya teslim ediyor: "Borç kapandı. Ama artık iki oyuncumuz var." Üç gün sonra antrenmanda telefonuna bir fotoğraf geliyor: zarfı Emre'ye verirken sen. Altında "Pazar günü ikiniz de kaybedeceksiniz." yazıyor. Hoca: "Pazar günü kazanmazsak küme düşüyoruz! Kaptan sensin!" Karar: **OYUNA GEL / İTİRAF ET** (oyuna gelirsen takım küme düşer, itiraf edersen sen ve Emre futbolu bırakırsınız). Kazanan: **İTİRAF ET** (kullanıcı kazanan yazmadı, vidIQ kredisi yorum okumaya yetmedi; hikâye gereği seçildi, açıklamada oy iddiası yok)
5. **Ses Kaydı** (51.2 sn): Cumartesi sabahı itiraf etmek için federasyonun kapısındasın. Emre koşarak geliyor: o gece arabada telefonu kayıttaymış, sesler ve plaka (34 KPT 1903) elinde. Kayıt adamları yakalatır ama Emre'nin suçunu da ortaya çıkarır. Emre: "Abi, bu sefer beni koruma. Ne karar verirsen arkandayım." Telefona mesaj: "Federasyonun kapısındasın, kaptan. Seni görüyoruz." Siyah araba sokağın başında selektör yapıyor. Karar: **TESLİM ET / KOZ YAP** (teslim edersen adamlar yakalanır ama Emre de ceza alır; koz yaparsan Emre kurtulur ama artık onlarla pazarlık ediyorsun). Kazanan: **TESLİM ET** (kullanıcı kazanan yazmadı, vidIQ'da 3 kredi vardı, yorum okumak 5 kredi; hikâye yayına göre seçildi, açıklamada oy iddiası yok. Sonradan görülen: Bölüm 5'te tek yorum "Kaydı teslim et" demişti)
6. **Kaydı Teslim Ettin** (56.9 sn): Müfettiş kaydı iki kez dinliyor, plaka 11 şüpheli maçla ve 3 kulüple eşleşiyor. O gece siyah araba durduruluyor, 3 kişi gözaltına alınıyor. Emre bir sezon men cezası alıyor: "Ama yıllardır ilk kez rahat uyuyacağım. Sen benim için yeterince yaptın abi." Müfettişten mesaj: "Derbi günü şikeyi biliyor muydun?" Biliyordun (1. bölümde koridorda duyup sustun). Hoca: "Kaptan, yarın küme maçı var! Seni sahada istiyorum!" Karar: **HER ŞEYİ ANLAT / SIRRI SAKLA** (anlatırsan sen de ceza alırsın ve yarın sahaya çıkamazsın; saklarsan Emre tek başına yanar ve sır seninle kalır). Kazanan: **SIRRI SAKLA** (vidIQ yorum sayımı: Bölüm 6 videosunda 1 oy, "Sakla"; rakip seçenek 0)
7. **Sırrı Sakladın** (57.1 sn): Müfettişe "Hayır, bilmiyordum." yazıyorsun. Pazar akşamı küme maçı: kalede Emre yok, yerine 18 yaşında bir çocuk. 90 dakika 0-0, 90+3'te golü sen atıyorsun, 1-0, takım ligde kalıyor. Soyunma odasında omuzlarda taşınıyorsun ama sevinemiyorsun. Gece yarısı Emre arıyor: "Müfettiş beni yarın çağırdı. Senin bilip bilmediğini soracak. Yalan söylersem cezam iki sezona çıkar. Ne dersen onu yapacağım abi." Karar: **DOĞRUYU SÖYLE / BENİ KORU** (Emre'ye doğruyu söyle dersen sen de ceza alırsın ve golün tartışılır; beni koru dersen Emre iki sezon oynayamaz ve senin için yalan söylemiş olur). Kazanan: **BENİ KORU** (vidIQ yorum sayımı: Bölüm 7 videosunda 2 oy "Korusun"; rakip seçenek 0)
8. **FİNAL – Doğruyu Söyledin** (45.0 sn, `ep8f.py`; ilk taslak `ep8.py` 'Beni Koru Dedin' yayınlanmadı, kullanıcı bu bölümü final yapmak istedi): Emre ifadede "Kaptan hiçbir şey bilmiyordu." diyor, senin için yalan söylüyor; cezası iki sezona çıkıyor. Akşam müfettişten koridor kamerası fotoğrafı (derbi günü 19:42, sen): "Emre yalan söylediyse ömür boyu men. Kendin gelirsen Emre'ye yardımı olur." Salı sabah 9'da müfettişin kapısındasın, her şeyi anlatıyorsun (koridor, zarf, sessizlik). Emre ömür boyu men yemiyor (İPTAL damgası), sen bir sezon men alıp kaptanlık bandını bırakıyorsun. İki sezon sonra ikiniz de sahadasınız. Emre: "Kaptan her şeyi biliyordu. Ama sonunda doğruyu söyledi." (ilk cümleye loop). Son kart: KAPTAN FİNAL, "Sen olsan ne yapardın?", "yeni seri çok yakında". Yayın: https://www.youtube.com/watch?v=yc0BWbGZIck (13 Aralık 17:00). **Seri bitti; günlük zamanlanmış görev durduruldu.**

Her yeni bölümden sonra bu listeye bir satır ekle (özet, karar, kazanan).

## Bölüm yapısı (kurallar)
- İlk sayfa: önceki kararın sonucuyla başla ("Primini verdin." gibi). İlk 2 saniyede kanca olsun.
- Sahne başına 1-5 altyazı sayfası. Her sayfa tek cümle; anahtar kelime `*kelime*` (lime yeşil), satır kırma `/`.
- Her sayfa bir ses klibi demek: `epN_lines.json` içinde `["sahne|sayfa", ses, metin]`. Son kart için `["end|0", "anlatici", "Sen olsan ne yapardın? X mi, Y mi? Yorumlara yaz."]`.
- Sayılar sesli metinde yazıyla ("Elli ikinci dakikada"), ekranda rakamla.
- Bölüm sonunda yeni ikilem, iki seçenek. İki seçenek de bedelli olmalı, biri "kolay" diğeri "doğru" gibi görünsün. Son kart `end_cardN` ile: "SEN OLSAN NE YAPARDIN?", iki kutu ve "en çok seçilen cevapla N+1. bölüm gelecek".
- Tutma kuralları (reels-retention-rules): ilk karede siyah geçiş yok (`B.FADE_IN = 0`), ilk saniyede büyük hook yazısı, ölü an yok, son cümle ilk cümleye bağlansın, CTA kısa.
- Hikâye yayı: borç/şike baskısı → gerçek ortaya çıkma → Emre'nin kefareti. 8-10. bölüm civarında bir finale bağlanabilir; final bölümünde sonraki seriyi duyur.

## Üretim hattı (story/ klasöründe çalıştır)
1. `epN.py` yaz: `ep3.py`yi kopyala. `SCENES`, `GAP_AFTER`, sahne fonksiyonları, `end_cardN`, `draw_scene`, `vo3` → `voN`. Hazır parçalar: `story.person(...)` (ifadeler: smile/neutral/shock/happy/worried/sad/angry; pozlar: down/phone/hug/armband/paper/face/point; kitler: bjk/keeper/coach/kid_red/kid_blue/mom), `bg_locker/bg_stadium/bg_tunnel/bg_corridor/bg_hospital`, `ep3.keeper_save/scoreboard/phone_screen/blurry_room/confetti/big_text/flash`, `ep2.face_scene/halftime/msg_scene/coach_team`.
2. `epN_lines.json` yaz → `python3 tts.py N` → `python3 cues.py N`.
3. Sesi kontrol et: `curl -s -X POST https://api.elevenlabs.io/v1/speech-to-text -H "xi-api-key: proxy-injected" -F model_id=scribe_v1 -F language_code=tur -F file=@voN/anlatici_44.wav` (emre ve hoca için de). Fazladan hece varsa `timestamps_granularity=word` ile klibe bak, `epN_cut.json` ile kes. Yanlış okunan satırı `python3 tts.py N sahne|sayfa` ile yeniden üret.
4. Önizleme: `python3 epN.py prev --frames ...` ile kilit anları kontak sayfasına dök ve Read ile bak (altyazı bölgesi y≈0.66H; önemli görseller oraya girmesin).
5. Ses: `audioN.py` (`audio3.py`den kopyala, sahne adlarını ve olayları güncelle) → `epN_audio.wav`.
6. Render: `python3 epN.py frN && ffmpeg -y -framerate 30 -i frN/%05d.jpg -i epN_audio.wav -c:v libx264 -crf 20 -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.2:LRA=9" -ar 44100 -c:a aac -b:a 192k -shortest -movflags +faststart ../bolumN_final.mp4`
7. Kapak: `coverN.py` (1080x1920, en fazla 3 kelime, başlığı tekrar etmesin, "BÖLÜM N" rozeti, skor). Başlığı `python3 .claude/skills/yt-package/title.py --title "..." --thumb "..."` ile kontrol et.
8. `pub/paylasim_bolumN.txt`: YouTube başlığı, açıklaması, etiketleri (hikaye, animasyon, masal, shorts, kısa hikaye, futbol, derbi, ikilem, bölüm N), sabit yorum ve Instagram metni.
9. `frN/` klasörünü sil, kaynakları git'e commit et (mp4 ve wav dosyaları gitignore'da).
