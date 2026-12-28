# Niş: "Kaç Olursa Tutar?" (28 Aralık 2026, GEÇERLİ PLAN)

**Tek cümle:** Baba sayıyı büyütür (10 → 100 → 1.000 → 10.000), Minik tutmaya çalışır, son sayıda kimsenin beklemediği şey olur.

Türkçe, 2D, 15-20 saniye, her video tek başına anlaşılır. Her şey `animasyon/minik/` içindeki kodla çizilir; video üretim sitesi gerekmez. Yalnızca birkaç kısa replik ElevenLabs sesiyle okunur (video başına ~100 karakter).

## Neden bu niş
- **Merak boşluğu hazır:** 10'u gören 10.000'i bekler. Eski Bir Lira'da izleyici videonun ortalama %46'sını izliyordu.
- **Bizim gücümüz:** büyüyen sayılar, binlerce nesne, patlama ve sakarlık kodla kolay çizilir. Yakın plan duygu ve uzun hikâye zordur.
- **Araştırmayla uyumlu:** iki sabit karakter, tek ilişki, değişmeyen format, 30 saniye altı.
- **Risk:** incelenen viral kapakların çoğu 3D idi. 2D'nin tutacağı kanıtlı değil, 12 videoluk test bunu ölçecek.

## Değişmeyen kalıp
| Süre | Ne olur |
|---|---|
| 0-1,5 | En büyük sayının en kritik anı, donmuş. Dev yazı |
| 1,5-4 | 10: çok kolay, Minik esner |
| 4-7 | 100: zorlanır, tutar |
| 7-10 | 1.000: savrulur, son anda tutar |
| 10-13 | 10.000: açılıştaki ana geri döneriz, bu kez devamını görürüz |
| 13-17 | Ters köşe. Bitince açılış karesi yeniden başlar |

## 12 video
| # | Başlık | Büyüyen şey | Ters köşe |
|---|---|---|---|
| 1 | Babam 10.000 km/sa Şut Çekti 😳 | Şut hızı | Top dünyayı dolaşıp babayı vurur, Minik babayı tutar (HAZIR) |
| 2 | Aynı Anda 10.000 Top Gelirse? | Top sayısı | Toplar kaleyi doldurur, içeri top sığmaz |
| 3 | Annemin Terliği 10.000 km/sa | Terlik hızı | Minik eğilir, terlik babayı köşede bulur |
| 4 | 10.000 Kiloluk Topu Tutabilir mi? | Topun ağırlığı | Top yerin dibine iner, öbür uçtan çıkar |
| 5 | Eldivenim 10.000 Kat Büyürse? | Eldiven boyu | Eldiven Ay'ı tutar, gece olur |
| 6 | Babam 10.000 Acı Biber Yedi 🌶️ | Biber sayısı | Baba roket gibi uçar, Minik yakalar |
| 7 | Kale 10.000 Metre Olursa? | Kale genişliği | Minik kaleyi katlayıp cebine koyar |
| 8 | 10.000 Kat Zıplayan Top | Zıplama | Uzaydan bir uzaylı topu geri atar |
| 9 | Babam 10.000 Kez Hapşırırsa? | Hapşırık gücü | Apartman uçar, içinden anne bakar |
| 10 | 10.000 Kaleciye Karşı 1 Baba | Kaleci sayısı | Top kalabalıkta kaybolur, köpek golü atar |
| 11 | 10.000 Dereceye Isınan Top 🔥 | Sıcaklık | Baba topun üstünde çay demler |
| 12 | Babam 10.000 Kat Küçülürse? | Baba küçülür | Karınca babaya penaltı attırır |

## Yayın ve karar
- Günde 1 video. Bölüm numarası yok.
- **Tuttu eşiği:** 3.300 izlenme (son 20 videonun ortancası 1.096'nın 3 katı). Geçen video olursa aynı türden 5 tane daha.
- **İyi işaret:** ortalama izlenme yüzdesi %90 üstü.
- 12 videoda geçen yoksa ilk 1,5 saniyeyi değiştirip 8 video daha. 20'de hâlâ yoksa fikri bırak.

## Üretim
`cd animasyon/minik && node render.js sut_hizi.js KARELER && python3 ses.py KLIPLER ses.wav`, sonra ffmpeg ile birleştir (30 fps, -14 LUFS). Karakterler `cizim.js` içinde; yeni videoda yalnızca sahne dosyası ve replik listesi yazılır.
