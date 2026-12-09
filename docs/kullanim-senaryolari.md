# Kullanım senaryoları

MetrOtoM'u kimin, hangi anda, nasıl kullanacağını altı senaryoda anlatıyoruz; senaryo 0 aynı günü iki taraftan gösterir. İlk ikisi perakende şirketinin içinde, kalan dördü abone tarafında. Ayrı bir arayüz geliştirmiyoruz: çıktılar REST API ile şirketin iç sistemlerine ve Aydem/Gediz Perakende'nin mevcut mobil uygulamalarına aktarılır; demo bildirim akışı da bu senaryolardan çıkacak.

Bu senaryoların üçü canlı demoda ekran olarak çalışıyor: [sayko89.github.io/MetrOtoM](https://sayko89.github.io/MetrOtoM/) → "Kim için?" (perakende şirketi: senaryo 1; abone: senaryo 3 ve 5'in şebekeden beslenen bir bağ üreticisi için uyarlaması). Şebekeden beslenen pompada öneri gece tarifesidir; çatı GES'i olan abonede (senaryo 5) güneşli saatlerdir.

Her senaryoda rakamlar ya ön analizlerimizden gelir (köşeli parantezde analiz numarası, ayrıntı `results/` klasöründe) ya da **varsayım** olarak işaretlenir. Bildirim metinleri örnektir.

| # | Kullanıcı | Kanal | Ana çıktı |
|---|---|---|---|
| 0 | Perakendeci ve abone birlikte | API + mevcut mobil uygulama | Aynı sıcak gün için iki karar (gerçek örnek) |
| 1 | Enerji alım uzmanı | Şirketin iç sistemleri (API) | 48 saatlik portföy tahmini ve dengesizlik riski |
| 2 | Müşteri ilişkileri ekibi | Şirketin iç sistemleri (API) | Fatura şoku ve müşteri kaybı risk listesi |
| 3 | Tek zamanlı mesken abonesi | Mevcut mobil uygulama (SMS yedek) | Fatura tahmini, tüketimi azaltma önerisi, 3.000 kWh sınır uyarısı |
| 4 | Üç zamanlı mesken abonesi | Mevcut mobil uygulama (SMS yedek) | Puanttan geceye kaydırma önerisi |
| 5 | GES'li tarımsal sulama abonesi | Mevcut mobil uygulama (SMS yedek) | Pompayı güneşli saatlere alma önerisi |
| 6 | Kent merkezindeki abone (arka planda) | Model düzeltmesi | Kentsel ısı adasına göre düzeltilmiş tahmin |

---

## 0. Tek gün, iki karar: 25–26 Temmuz 2025 (çift kullanım)

Aynı tahmin iki kullanıcıya iki farklı karar olarak gider. Gerçek veriyle, 2 gün önceki gerçek hava tahminiyle; demoda "Geçmişte doğrula → Sıcak hava dalgası · Temmuz 2025 → Cum 25".

| | MetrOtoM olmadan | MetrOtoM ile |
|---|---|---|
| **23 Temmuz (2 gün önce)** | Takvim ve geçmiş tüketime dayalı tahmin; sıcak dalganın büyüklüğü tahmine girmiyor | Hava tahmini İzmir'de 25 Temmuz için 42,8°C gösteriyor (gerçekleşen 41,5°C); tüketim tahmini buna göre yükseltiliyor |
| **Perakendeci, 25–26 Temmuz** | Akşam 18–22'de tüketimi ortalama %6,3 eksik görüyor; günlük ortalama hata %5,4 | Akşam açığı %3,3'e, günlük hata %2,7'ye iniyor. 48 saatlik yanlış tahmin bedeli 46,5 → 22,6 mn TL (**−%51**, Türkiye geneli ölçekte) [27] |
| **Abone, 25 Temmuz 08:30** | Sıcağı bir ay sonra faturada görüyor | Mevcut uygulamadan bildirim: *"Yarın İzmir'de 42°C bekleniyor. 18:00–22:00 arası klimayı 26°C'de tutun, çamaşır ve bulaşığı 22:00'den sonra çalıştırın."* |
| **26 Temmuz 18–22** | Bu saatlerde PTF ve SMF tavanda (3.400 TL/MWh); açık en pahalı saatte kapanıyor | Aboneye uyarının gittiği saatler tam bu saatler: abonenin azalttığı her kWh perakendecinin günün en pahalı saatindeki alımını azaltıyor. (Tavanda PTF ile SMF birleştiği için o saatlerde açığın cezası küçüktür; değer alım fiyatında [28].) |

**Dürüst not:** Aynı haftanın ilk üç günü (22–24 Temmuz) MetrOtoM hava girdisiz modelden kötü; hafta toplamında yanlış tahmin bedeli −%25 [27]. Abonenin ne kadar azaltacağı henüz ölçülmedi (varsayım A2, [varsayım kaydı](varsayim-kaydi.md)); pilotta kontrol grubuyla ölçülecek.

---

## 1. Enerji alım uzmanı: sıcak hava dalgası geliyor

| | |
|---|---|
| **Kullanıcı** | Perakende şirketinde gün öncesi piyasada (GÖP) alım yapan uzman |
| **Durum** | Pazartesi sabahı. Hava tahminleri Çarşamba için Ege'de sıcak hava dalgası gösteriyor. |
| **Sistem ne yapar** | API üzerinden şirketin iç sistemlerine 48 saatlik portföy tahminini belirsizlik aralığıyla (%10–%90) gösterir. Sapma riskinin yüksek olduğu saatleri işaretler: *"Çarşamba 14:00–17:00 arası sapma riski yüksek. Hava girdisiz modele göre tahmin +X MWh; tahmini dengesizlik etkisi Y TL."* |
| **Kullanıcı ne yapar** | Çarşamba için GÖP pozisyonunu günceller. Nihai karar her zaman insanda. |
| **Gösterge** | Tahmin hatası (MAPE), dengesizlik maliyeti (TL/MWh) |
| **Dayanak** | 2 gün önceki gerçek hava tahminiyle yaklaşık dengesizlik maliyeti yazın −%13,5, sıcak hava dalgası günlerinde −%14 [1b]. MWh başına ≈1,77 TL (2025) [27]; Aydem + Gediz için iki hacim varsayımıyla üst sınır senaryoları 8,8 ve 29,6 mn TL/yıl (**varsayım**, gerçek rakam pilotta) [30]. |

## 2. Müşteri ilişkileri ekibi: fatura gelmeden önce harekete geçmek

| | |
|---|---|
| **Kullanıcı** | Müşteri ilişkileri ve çağrı merkezi yöneticisi |
| **Durum** | Temmuz ortası. Sıcak iki hafta sürdü, faturalar henüz kesilmedi. |
| **Sistem ne yapar** | Her abonenin ay sonu fatura tahminini geçmiş aylarla karşılaştırır. Faturası belirgin artacak ve serbest tüketici olabilecek aboneleri öncelik sırasıyla listeler. |
| **Kullanıcı ne yapar** | Listedeki abonelere fatura gelmeden bilgilendirme ve gerekirse kampanya ya da tarife önerisi gönderir; çağrı merkezini olası yoğunluğa göre hazırlar. |
| **Gösterge** | Fatura kaynaklı çağrı sayısı, geç ödeme oranı, başka tedarikçiye geçen abone sayısı |
| **Dayanak** | İzmir'de mesken tüketimi Mayıs'tan Ağustos'a %88 arttı; zirve en sıcak aydan (Temmuz) bir ay sonra geliyor, yani faturanın sıcaktan haftalar sonra gelmesi uyarı için zaman bırakıyor [4]. İzmir dışındaki dört ilde ticarethane tüketiminin %57–73'ü zaten serbest tüketicilerde [3]. Çağrı ve müşteri kaybındaki azalma **henüz ölçülmedi**; pilotta ölçülecek. |

## 3. Tek zamanlı mesken abonesi: sınıra yaklaşıyor

| | |
|---|---|
| **Kullanıcı** | İzmir'de klima kullanan, tek zamanlı tarifedeki bir aile |
| **Durum** | Ağustos. Yıl başından beri tüketimi yıllık 3.000 kWh sınırına yaklaşıyor. 2027'de bu sınırı aşan mesken aboneleri devlet destekli tarifeden çıkıyor. |
| **Sistem ne yapar** | Hava tahminine göre bu ayın faturasını ve yıl sonu toplamını tahmin eder. Tek zamanlı tarifede birim fiyat her saatte aynı olduğu için saat kaydırma önermez; **miktarı azaltma** önerir. |
| **Örnek bildirim** | *"Bu hafta sıcak hava dalgası bekleniyor; bu ayki faturanız normalin üzerinde gelecek. Bu gidişle yıllık 3.000 kWh sınırını Kasım'da aşabilirsiniz. Klimayı 24–26°C'de tutmak ve kullanılmayan odalarda kapatmak sınırın altında kalmanıza yardımcı olur."* |
| **Kullanıcı ne yapar** | Sıcak dönemde tüketimini azaltır; isterse tarife önerisine bakar. |
| **Gösterge** | Sınırı aşan abone sayısı, bildirim sonrası tüketim değişimi |
| **Dayanak** | İzmir'de bir ay boyunca günlük ortalama sıcaklık 22°C'nin 1°C üzerinde kalınca mesken tüketimi yaklaşık %9 artıyor [4]. Bildirimin tüketimi ne kadar azaltacağı **henüz ölçülmedi** (H3). Klima ayar önerisi genel tasarruf önerisidir; etkisi pilotta ölçülecek. |

## 4. Üç zamanlı mesken abonesi: puanttan geceye

| | |
|---|---|
| **Kullanıcı** | Üç zamanlı tarifedeki bir hane |
| **Durum** | Sıcak bir günün akşamı; çamaşır ve bulaşık makinesi genelde 18:00–21:00 arasında çalışıyor. |
| **Sistem ne yapar** | Üç zamanlı tarifede en pahalı dilim puant (17:00–22:00), en ucuz dilim gece (22:00–06:00). Ertelenebilir yükleri geceye kaydırmayı önerir. |
| **Örnek bildirim** | *"Bugün akşam saatleri (17:00–22:00) en pahalı dilim. Çamaşır ve bulaşık makinesini 22:00'den sonra çalıştırırsanız bu ay yaklaşık X TL tasarruf edersiniz."* |
| **Kullanıcı ne yapar** | Makineleri zamanlayıcıyla geceye alır. |
| **Gösterge** | Puant dilimdeki tüketim payı, abonenin faturasındaki değişim |
| **Dayanak** | Tarife dilimleri. Kaydırma miktarı **henüz ölçülmedi** (H3). |

## 5. GES'li tarımsal sulama abonesi: pompayı güneşe göre çalıştırmak

| | |
|---|---|
| **Kullanıcı** | Manisa'da çatısında ya da tarlasında GES olan, elektrikli pompayla sulama yapan çiftçi |
| **Durum** | Yaz. Önümüzdeki iki gün açık ve sıcak; bitkinin su ihtiyacı yüksek. |
| **Sistem ne yapar** | Hava tahmininden FAO-56 yöntemiyle bitkinin günlük su ihtiyacını (ET₀) hesaplar ve GES üretiminin yüksek olacağı saatleri gösterir. Tarımsal sulama aboneleri saatlik mahsuplaşmaya tabi olduğu için pompayı güneşli saatlerde çalıştırmak faturaya doğrudan yansır. |
| **Örnek bildirim** | *"Yarın bitkilerinizin su ihtiyacı yüksek. Paneliniz 10:00–16:00 arasında en yüksek üretimi yapacak; pompayı bu saatlerde çalıştırırsanız şebekeden çekeceğiniz elektrik azalır."* |
| **Kullanıcı ne yapar** | Sulamayı güneşli saatlere planlar. |
| **Gösterge** | Şebekeden çekilen elektrik, öz tüketim oranı |
| **Dayanak** | İzmir dışındaki dört ilde tarımsal sulama tüketimi Nisan'dan Temmuz'a günlük bazda ~6 kat arttı [3]. Saatlik mahsuplaşma kuralı: meskende aylık mahsuplaşma korunurken ticarethane ve tarımsal sulamada saatlik. Tasarruf miktarı **henüz ölçülmedi**; tarımsal sulama segmenti pilot aşamasında (Faz 2) kapsama alınacak. |

## 6. Kent merkezindeki abone: hava verisinin göremediği ısı

| | |
|---|---|
| **Kullanıcı** | Doğrudan bir kullanıcı yok; modelin arka planındaki düzeltme. Konak'taki bir apartman ile Urla'daki bir müstakil ev örneği. |
| **Durum** | Aynı hava tahmini iki abone için de aynı sıcaklığı gösteriyor. |
| **Sistem ne yapar** | MODIS uydu verisiyle ölçülen kentsel ısı adası farkını abonenin konumuna göre ekler. Kent merkezindeki abone için gece soğutma ihtiyacını, dolayısıyla tüketim ve fatura tahminini yukarı düzeltir. |
| **Kullanıcı ne yapar** | Kent merkezindeki abone, 3. ve 4. senaryodaki bildirimleri daha isabetli tahminlerle alır. |
| **Gösterge** | Kent merkezi ve kırsal aboneler için ayrı ayrı tahmin hatası |
| **Dayanak** | İzmir'de yazın kent geceleri kırsaldan ortalama 1,7°C daha sıcak; bu farkı hesaba katınca yaz gecesi soğutma ihtiyacı yaklaşık %38 artıyor [5]. Uydu yüzey sıcaklığını ölçer, hava sıcaklığını değil; abone düzeyindeki etkisi **henüz ölçülmedi**. |

---

## Senaryoların ortak varsayımları

- Abone verisi pilotta **anonimleştirilmiş ve toplulaştırılmış** olarak kullanılır; bildirimler şirketin mevcut mobil uygulamasından API ile gider; uygulamayı kullanmayanlara SMS yedek kanaldır.
- Abonenin tarife türü (tek zamanlı, üç zamanlı) ve GES durumu şirketin kayıtlarından alınır.
- Kaydırma tek zamanlı abonenin faturasını değiştirmez ama perakendecinin alım ve dengesizlik maliyetini düşürür. Bu kazancın bir kısmı kampanya veya puanla aboneyle paylaşılabilir (**varsayım**).
- Bildirimlerin abone davranışını ne kadar değiştireceği (H3) henüz ölçülmedi; pilotta sınırlı bir abone grubunda ölçülecek.
