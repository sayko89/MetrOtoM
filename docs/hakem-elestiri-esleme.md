# Hakem eleştirisi → değişiklik → kanıt → pilotta ölçülecek sonuç

Sürüm: 10 Aralık 2026, `sabah-brif-2026-12-10` dalı. Her satırdaki sayı ya kaynaklıdır (Analiz no) ya da "varsayım" etiketlidir. Şirket onayı, veri erişimi, pilot, sözleşme ya da finansman **henüz yok**.

| Hakem eleştirisi | Yaptığımız değişiklik | Eldeki kanıt | Pilotta ölçülecek sonuç |
|---|---|---|---|
| **Ulusal veri / Ege farkı** | Sunumda kanıt slaytı "Türkiye geneli, geriye dönük, hava girdisiz modele karşı" diye etiketlendi; Ege'de elimizde olan ayrı verildi; pilotun ana karşılaştırması şirketin mevcut tahmini oldu | Yaz dengesizlik maliyeti −%13,5 (2024), −%21,9 (2025) [27]. Muğla, **aylık ticarethane**: hata %7,7 → %6,4 (beş hava noktası) [25]. Ege'de Nisan→Temmuz tüketim +%48, Türkiye +%37 [13] | Bir Aydem ya da Gediz portföyünde, şirketin mevcut tahminiyle **aynı karar saatinde** saatlik karşılaştırma. Veri: saatlik tüketim, mevcut tahmin, o anda bilinen net pozisyon, döneme uygun uzlaştırma. Açık ve fazla pozisyon ayrı. Ölçüt: tüm dönemde en az %10 düşüş, %95 güven aralığı |
| **Bildirim etkisi** | Sentetik senaryodaki bildirim azalması "gerçek tasarruf" diye anlatılmıyor; liste "beklenen yüksek fatura riski" oldu; API belgelerindeki "haftada en fazla 2" kotası koddaki dinamik bütçeyle değiştirildi | Dinamik bütçe sentetik abonelerde bildirimi %69–72 azaltıyor, sıcak blokların %99–100'ünü yakalıyor [24] — sentetik | Rastgele gruplar (bildirimsiz / bilgi / tarifeye göre öneri). Puant 17–22 kWh (yük kaydırma), günlük kWh (toplam tasarruf), kapatma oranı (bildirim yorgunluğu), 1.000 abone başına itiraz — ayrı ayrı |
| **Coğrafi uzaklık / entegrasyon** | Sorumlular ve aşamalar tanımlandı; canlı entegrasyon "yapıldı" gibi sunulmuyor | Test API taslağı (`docs/api/`), canlı demo (Türkiye geneli, şirket verisi yok) | Şirkette portföy ve BT/mobil sorumlusu, MetrOtoM'da pilot sorumlusu. Aşama 1: toplulaştırılmış geçmiş veriyle 4 haftalık karşılaştırma → rapor. Aşama 2: test ortamında örnek API ve bildirim akışı → çalışan uç nokta. Haftalık ortak değerlendirme; her aşamanın teslimatı yazılı |

Ayrıca bu sürümde düzeltilenler: 8,8 / 29,6 mn TL ana sunumdan çıktı, ikisi de üst sınır olarak ekte [30]; 1 TL/abone ve 4,7 mn TL "doğrulanmamış fiyat ve satış varsayımı"; kesin rakip iddiası ("aboneye taşıyan yok") kaldırıldı; öznitelik katkısı iki yılla gösterildi (kazancın çoğu sıcaklıktan, termal gecikme tutarsız) [11, 31].

## Yatırımcı ve perakende jürisinin altı zor sorusu

**1. Fiyat: "Neden 1 TL/abone? Bunu kim doğruladı?"**
Kimse doğrulamadı; varsayım. İlk satışta önerimiz sabit bedelli ücretli pilot: alıcı için risk düşük, bizim için ilk gelir ve referans. Lisansı pilotta ölçülen hacme (MWh) göre fiyatlamak istiyoruz, çünkü fayda alım ekibinin dengesizlik maliyetinde; abone sayısı bunu göstermez. Ön testte fayda MWh başına ≈1,8 TL (2025, Türkiye, hava girdisiz modele karşı) [27].

**2. Veri erişimi: "Sayaç ve portföy verisini size kim, nasıl verecek?"**
Henüz kimse vermedi. İlk adım için toplulaştırılmış geçmiş veri yeterli: saatlik portföy tüketimi, şirketin o günkü tahmini, net pozisyon ve uzlaştırma kayıtları. Kişisel veri gerekmiyor; abone düzeyinde veri yalnız bildirim deneyinde, anonim ve KVKK sözleşmesiyle. Liste: `docs/pilot-veri-talebi.md`.

**3. Mevcut şirket tahmini: "Ekibimiz zaten hava verisi kullanıyor, ne kazanırım?"**
Bunu bilmiyoruz; ön testimiz hava girdisiz modele karşı. Bu yüzden 4 haftalık karşılaştırmanın ana kıyası sizin tahmininiz, aynı karar saatinde. Sizi geçemezsek lisans konuşmayız. (Jüri sorusu 49 ile aynı.)

**4. Bildirim etkisi: "Abone gerçekten tüketimini değiştirir mi?"**
Kanıtımız yok; literatür tekrarlanan "tasarruf edin" çağrısının söndüğünü söylüyor [bildirim-tasarimi]. Etkiyi rastgele kontrol grubuyla ölçeceğiz: puant kWh, günlük kWh, kapatma oranı ayrı. Bildirim ikinci aşama; ilk değer alım ekibinde.

**5. Entegrasyon maliyeti: "Bunu sistemimize bağlamak bize kaça mal olur?"**
İlk aşamada sıfır entegrasyon: geçmiş veriyle dosya üzerinden karşılaştırma. İkinci aşamada test ortamında tek bir API uç noktası (günlük 48 saatlik tahmin ve riskli saatler). Sizin tarafınızdaki BT efor tahmini bizde yok; ilk görüşmede BT sorumlusuyla çıkaracağız. Net fayda bu giderden sonra raporlanacak.

**6. İlk satış gecikmesi: "12. ayda imza olmazsa ne olur?"**
1,35 mn TL 12 ay pist veriyor (ayda ~112 bin TL). Satış 6 ay gecikirse ~0,7 mn TL ek kaynak gerekir (112 bin × 6) — kaynak: BİGG devam yatırımı talebi (2026-2 çağrısında 1,35 mn TL'ye kadar), EGİAD Melekleri, Ege Teknopark kuluçka. Aydem ve Gediz'in birlikte alacağını varsaymıyoruz: yalnız Gediz alırsa 2. yıl gider ancak karşılanır (varsayım).
