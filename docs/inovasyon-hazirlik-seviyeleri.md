# İnovasyon hazırlık seviyeleri: dürüst öz değerlendirme (10 Aralık 2026)

KTH Innovation Readiness Level modeliyle, altı boyutta 1–9 arası. Her seviye için KTH'nin tanımını, bizim kanıtımızı ve bir üst seviyeye geçmek için gereken işi yazdık. Bir boyutta seviye, ancak o seviyenin tanımı tamamen karşılanıyorsa verildi; kısmen karşılanan üst seviye ayrıca belirtildi. Tarihli tutulur, her dönüm noktasında yeniden yapılır.

Kaynak: KTH Innovation Readiness Level™ (KTH Innovation), seviye tanımları resmî belgeden çevrildi.

| Boyut | Seviye | KTH tanımı (bizim seviyemiz) | Kanıtımız | Bir üst seviye için |
|---|---|---|---|---|
| **Teknoloji (TRL)** | **4** | Teknolojinin laboratuvarda doğrulanması | İki yıl (2024–2025) Türkiye geneli gerçek saatlik tüketimle, 2 gün önceki gerçek hava tahminiyle geriye dönük test: yaz dengesizliği −%13,5 ve −%21,9 [27]. Çalışan canlı demo, tarayıcıda çalışan model, API sözleşmesi, testler | **TRL 5, ilgili ortamda doğrulama:** Aydem ya da Gediz'in kendi portföy verisiyle aynı test (4 haftalık geriye dönük pilot, [varsayım T1](varsayim-kaydi.md)) |
| **Müşteri (CRL)** | **2** | Pazarda belirli ihtiyaçların tanımlanması | İhtiyaç kamuya açık veriyle tanımlandı: yaz itiraz zirvesi, 2025'te 17.818 itiraz [17, 22]; profil şablonunun sıcağı taşımaması [19]; 2027 3.000 kWh sınırı. Kamp koçu ve hakem geri bildirimi var, ama müşteriden değil | **CRL 3, ilk pazar geri bildirimi:** Aydem/Gediz portföy ve müşteri ilişkileri ekipleriyle ilk görüşmeler ([müşteri görüşmesi şablonu](musteri-gorusmesi-sablonu.md)) ve 8–10 abone görüşmesi |
| **İş modeli (BRL)** | **4** (kâğıt üzerinde) | Gelir ve gideri içeren ilk tam iş modeli; ekonomik uygulanabilirliği gösteren ilk projeksiyonlar | Abone sayısına göre yıllık lisans; ikinci yıl gider 3, gelir 4,7 mn TL (sunum, finans slaytı); pazar 16,7 TWh görevli portföy [20]; rakip karşılaştırması; [değer önerisi kanvası](deger-onerisi-kanvasi.md) | **BRL 5:** İş modelinin parçalarını pazarda sınamak; fiyat hipotezini ilk görüşmelerde sormak ([varsayım P2](varsayim-kaydi.md)). Hiçbir parçası henüz müşteriyle sınanmadı |
| **Fikri mülkiyet (IPRL)** | **2** | Olası fikri mülkiyet biçimlerinin belirlenmesi; sahipliğin netleşmesi | Kod ve dokümanlar MIT lisanslı, telif sahibi dört ekip üyesi (LICENSE). Korunacak değerin kod değil, aşağıdaki "açık çekirdek" bölümündekiler olduğu belirlendi | **IPRL 3:** Korunacak bilgi birikiminin ayrıntılı tanımı (aşağıda taslağı var), marka ön araştırması, ekip içi sahiplik anlaşması |
| **Ekip (TMRL)** | **4** | Bir öncü var; gereken yetkinliklerin birçoğu mevcut; eksikleri tamamlama planı başlatıldı | Üç meteoroloji mühendisi, bir yazılım mühendisi; roller ("şapkalar") tanımlı; mentorlar (Elif Tunalı Çalışkan, Murat Ödemiş, kamp koçu) | **TMRL 5:** Kurucu ekibin sahiplik ve rollerde anlaşması (yazılı). Eksik yetkinlik: enerji piyasası ve kurumsal satış deneyimi, danışman ya da ekip üyesiyle |
| **Finansman (FRL)** | **2** | İş fikrinin tanımı; ilk dönüm noktaları için finansman ihtiyacı ve seçenekleri | Finansman yolu: BİGG ile şirketleşme → Ege Teknopark kuluçka → EGİAD Melekleri → TÜBİTAK 1507. Pitch ve sunum hazır (FRL 4'ün bir kısmı) | **FRL 3:** İlk küçük hibe ya da ödül (kamp, BİGG) |

## Okuma

- **En ileride teknoloji, en geride müşteri.** KTH'ye göre müşteri ve iş modeli ürünü yönlendirmeli; aradaki fark (TRL 4, CRL 2) bize sırayı söylüyor: bir sonraki teknik iş değil, müşteri görüşmesi.
- **İş modeli kâğıt üzerinde 4, ama sınanmamış.** Gelir projeksiyonumuz var; fiyat ve ödeme isteği hakkında tek bir müşteri cevabı yok. Bu yüzden 5 değil.
- **Fikri mülkiyet bilinçli olarak düşük.** Analiz ve demo kodunu açık tuttuk, çünkü kamp ve jüri için kanıtın tekrar üretilebilir olması koruma kaygısından daha değerli. Bu bir eksik değil, bir tercih; ama tercihin sınırı aşağıda.

## Açık çekirdek: neyi açık tutuyoruz, neyi koruyacağız

| Açık (MIT, bu depoda) | Korunacak (pilotla birlikte, depoya girmez) |
|---|---|
| Kamuya açık veriyle yapılan bütün analizler, demo, API sözleşmesi, bildirim kuralları | Şirkete özel eğitilmiş modeller ve ağırlıkları |
| Yöntemin kendisi (öznitelikler, geriye dönük test protokolü) | Şirket verisiyle kalibre edilen öznitelik ayarları ve eşikler |
| | Şirketin sistemlerine veri entegrasyonu (bağlayıcılar, veri hattı) |
| | Pilotta toplanan olay verisi ve ondan öğrenilen bildirim davranışı |
| | Marka: "MetrOtoM" (tescil için ön araştırma yapılacak) |

Neden yeterli: Rakibin elinde aynı kod olsa da şirkete özel veri anlaşması, o veriyle kalibre edilmiş model ve meteoroloji bilgisi olmaz. Korumamız gizli kod değil, veri ilişkisi ve uzmanlık. Ayrıca Türkiye'de bilgisayar programı tek başına patentlenemiyor (Sınai Mülkiyet Kanunu); bu tür bir yazılımda koruma, telif, ticari sır ve sözleşmeyle sağlanır. **Varsayım:** Bu değerlendirmeyi bir patent vekili ya da üniversite teknoloji transfer ofisiyle doğrulamadık.

## Bir sonraki değerlendirme

Kamp finalinden sonra (21 Aralık) ya da ilk müşteri görüşmeleri bitince. Beklenen değişim: CRL 2 → 3; diğerleri aynı kalır.
