# Pilot veri talep listesi

10 Aralık mentörlük oturumunda ve pilot görüşmelerinde Aydem Perakende ve Gediz Perakende'den isteyeceğimiz veriler. Liste, ön analizlerde açık veriyle yapamadığımız şeylerden çıktı: bölge bazlı saatlik tüketim açık değil, il bazlı veri yalnızca aylık, abone ve tarife bilgisi hiç yok.

**Kişisel verilerin korunması:** Kişiyi tanımlayan hiçbir bilgi (ad, adres, abone numarası, TC kimlik no) istemiyoruz. Abone düzeyindeki veri anonim bir kimlikle, ilçe düzeyinde konumla ve KVKK'ya uygun bir veri paylaşım sözleşmesiyle alınır. Toplulaştırılmış veri yeterli olan yerde abone düzeyi veri istemiyoruz. Gizlilik sözleşmesi (NDA) imzalamaya hazırız.

## Önce geriye dönük test: 4 haftada, canlı entegrasyon olmadan

Hakemlerin ilk sorusu buydu: ön test Türkiye geneliyle yapıldı; Ege'de tarımsal sulama ve turizmin yük ağırlığı altında aynı kazanç korunur mu? Bunu canlı pilottan önce, şirket için risksiz bir adımla cevaplamayı öneriyoruz.

**Neden kazancın korunmasını, hatta artmasını bekliyoruz:** Ege'nin hava duyarlılığı Türkiye genelinden güçlü. Nisan'dan Temmuz'a günlük tüketim Türkiye'de %37, Ege'nin beş ilinde %48 artıyor (Manisa %68, Muğla %65). İzmir'de Ağustos zirvesi Nisan'ın 1,54 katı, Türkiye'de 1,36 katı. Bu artışı sürükleyen segmentler tarımsal sulama (~6 kat) ve ticarethane (%63) [Analiz 13]. Ama bu bir beklenti; ölçülmedi.

**Protokol (veriyi görmeden önce sabitlenir):**

1. Veri: Öncelik 1 tablosundaki portföy saatlik tüketimi ve gerçekleşen dengesizlik maliyeti, 2024–2025; Open-Meteo'nun 2 gün önceki tahminleri.
2. **Ana karşılaştırma: şirketin bugünkü tahmini.** "Ekibimiz zaten hava verisi kullanıyor" sorusunun cevabı budur; hava girdisiz model (A) yalnız ikincil referanstır. MetrOtoM'un tam modeli ve sade modeli (yalnız sıcaklık; Analiz 11 ve 31'de sıcak günlerde tam modelden iyi) ikisi de raporlanır; hangisinin kullanılacağına veriyi görmeden karar verilmez.
3. Değerlendirme: saatlik; gerçek tüketim, **o anda bilinen net pozisyon** (gün öncesi ve gün içi alım/satım sonrası) ve **döneme uygun uzlaştırma kuralları** (PTF/SMF, tolerans, profil/saatlik uzlaştırma) ile. **Açık ve fazla pozisyon ayrı raporlanır.** Haftalık yeniden eğitim; günlük blok bootstrap ile %95 güven aralığı [Analiz 12].
4. **Tek yayın anı:** her gün sabit bir saatte (örneğin 10:00, gün öncesi teklif kapanışından önce) yayımlanan tahmin kullanılır; hata **1–24 saat** ve **25–48 saat** önden ayrı raporlanır. (Ön testte her saat 2 gün önceki model koşusunun hava tahminini kullandı; bu, tek yayın anındaki 48 saatlik ufku birebir temsil etmez.)
5. **Hedef kitle:** tüm aboneler değil. Bir şirket, bir portföy, tek pilot bölge (öneri: Muğla — elimizde aylık ticarethane sonucu var [Analiz 25]; bölge şirketle birlikte seçilir). Abone bildirimi yalnız bu bölgede, sayaç verisi olan abonelerden rastgele seçilen örneklemle ve kontrol grubuyla. Bölgede ölçüt tutarsa öteki illere genişlenir.
6. Kırılım: toplam portföy, mesken, ticarethane, tarımsal sulama; sıcak hava dalgası günleri ayrı.
7. Başarı ölçütü: şirketin mevcut tahminine göre tüm dönemde dengesizlik maliyetinde en az %10 düşüş ve güven aralığının sıfırı içermemesi. Tutmazsa canlı pilot öncesi model bölge verisiyle yeniden kurulur.

Şirketten istenen yalnız geçmiş veri; sistem entegrasyonu, abone bildirimi ve saha çalışması bu adımda yok. Sonuç canlı pilotun başlayıp başlamayacağına karar vermek için kullanılır.

## Öncelik 1: tahmin motorunu bölge düzeyinde doğrulamak için

| Veri | Ayrıntı ve dönem | Ne için | Hangi sınırlılığı kapatır |
|---|---|---|---|
| Portföy saatlik tüketimi | Görevli tedarik portföyü, il veya dağıtım bölgesi bazında, saatlik, 2024–2026 | Modeli Ege portföyünde eğitmek ve test etmek | Saatlik testimiz Türkiye geneli tüketimle yapıldı |
| Gün öncesi pozisyon ve gerçekleşen dengesizlik | Saatlik GÖP alım miktarı ve dengesizlik maliyeti (TL), aynı dönem, toplulaştırılmış | Tasarrufu gerçek dengesizlik maliyetiyle ölçmek | Maliyeti PTF/SMF ile yaklaşık bir kuralla hesapladık |
| Şirketin mevcut tahmini | Aynı dönem için şirketin gün öncesi kullandığı saatlik tüketim tahmini ve yayın saati | Ana karşılaştırma: MetrOtoM'un şirketin bugünkü tahminine katkısı | Ön testte karşılaştırma hava girdisiz modelle yapıldı |
| Uzlaştırma türü | Portföyün saatlik ölçülen (OSOS/akıllı sayaç) ve profille uzlaştırılan kısımları, segment bazında hacim | Saatlik dengesizlik kazancının hangi hacme uygulanacağını bilmek | Profilli abonede saatlik sapma dengesizliğe doğrudan yansımıyor [Analiz 19] |
| Segment kırılımı | Yukarıdaki tüketimin mesken, ticarethane, tarımsal sulama, sanayi kırılımı | Segment bazlı modeller | İl bazlı segment verisi yalnızca aylık |

## Öncelik 2: abone tarafı senaryoları için

| Veri | Ayrıntı ve dönem | Ne için | Hangi sınırlılığı kapatır |
|---|---|---|---|
| Anonim akıllı sayaç örneği | Birkaç bin abone, saatlik tüketim, 1–2 yıl; anonim kimlik, ilçe, segment, tarife türü, GES var/yok | Abone düzeyi fatura tahmini, kentsel ısı adası düzeltmesinin abone düzeyinde testi | Abone verisi hiç yok |
| Tarife türü dağılımı | Tek zamanlı / üç zamanlı abone sayısı, il ve ilçe bazında | Senaryo 3 ve 4'ün büyüklüğü | Kaç aboneye hangi önerinin gideceğini bilmiyoruz |
| Sınıra yakın abone sayısı | Yıllık 3.000 kWh sınırına yakın (örneğin 2.400–3.000 kWh) ve sınırı aşan mesken abonesi sayısı, il bazında | Senaryo 3'ün hedef kitlesi | |
| Mobil uygulama kullanımı | Uygulamayı aktif kullanan abone sayısı ve bildirim izni veren abone oranı, segment bazında | Bildirimin kaç aboneye ulaşacağını ve SMS ihtiyacını hesaplamak | Uygulama kullanıcı sayısını bilmiyoruz |
| GES'li abone sayısı | Lisanssız GES'i olan abone sayısı ve kurulu güç, segment ve ilçe bazında | Senaryo 5'in büyüklüğü | |

## Öncelik 3: fatura şoku ve müşteri kaybı için

**Kamuya açık başlangıç çizgisi (Analiz 17):** Gediz ve Aydem Perakende fatura ödeme itirazlarını, Tüketici Hizmetleri Merkezi başvurularını ve şikâyetleri her ay yayımlıyor. 2025'te iki şirkette de itirazlar Ağustos'ta zirve yapıyor; fatura tutarı şikâyeti Ağustos 2025'te 1.000 tüketicide Gediz'de 5,9, Aydem'de 4,2. 2025 aylık itiraz ile bölgenin mesken tüketimi arasındaki korelasyon Gediz'de 0,92, Aydem'de 0,89 (EPİAŞ il verisi). Pilotta bu yayımlanmış seriler kontrol grubu verisinin yanında başlangıç çizgisi olarak kullanılabilir. Aşağıdaki veriler bunu abone ve il düzeyine indirmek için gerekiyor.

| Veri | Ayrıntı ve dönem | Ne için | Hangi sınırlılığı kapatır |
|---|---|---|---|
| Sayaç okuma takvimi | Mesken sayaçlarının okunduğu günlerin dağılımı | Mesken zirvesinin neden en sıcak aydan bir ay sonra geldiğini doğrulamak | "Sayaç okuma dönemi" açıklaması şu an bir hipotez |
| Fatura kaynaklı çağrılar | Aylık çağrı sayısı, konu kodu "yüksek fatura" olanlar, il bazında, 2024–2026 | Fatura şoku ile hava arasındaki ilişkiyi ölçmek | Çağrı etkisini hiç ölçmedik |
| Geç ödeme oranı | Aylık, segment bazında | Sıcak aylardan sonra tahsilat etkisi | |
| Tedarikçi değiştiren abone sayısı | Aylık, segment ve il bazında; mümkünse anonim abone düzeyinde geçiş etiketi | İleride müşteri kaybı tahmini için gerçek etiket ve doğrulama. İlk sürümde liste yalnız "beklenen yüksek fatura riski"dir; tedarikçi değiştirme tahmini yapılmaz | Müşteri kaybı verisi yok |

**Bildirimin etkisi nasıl ölçülür:** rastgele kontrol grubu (bildirim almayan aboneler). Göstergeler: 1.000 abone başına fatura itirazı ve yüksek fatura şikâyeti; sayaç verisi olan grupta bildirim günü ve sonrasındaki kWh değişimi (puant 17–22 ayrı).

## Mentörlere soracağımız sorular

1. Görevli tedarik portföyünde dengesizlik maliyeti nasıl hesaplanıyor ve ne kadarı tarifeye yansıyor? Tasarrufu hangi göstergeyle ölçmemizi istersiniz?
2. Bugün talep tahmininde hangi hava verisini kullanıyorsunuz, tahmin kaç saat önceden yapılıyor? MetrOtoM'un çıktısı mevcut sürece nasıl girmeli?
3. Mevcut mobil uygulamaya bildirim göndermek için bir API veya entegrasyon yolu var mı? Bildirim izinleri ve uygulamayı kullanmayan aboneler için SMS süreci nasıl işliyor?
4. Kaydırma yapan aboneye kampanya veya puan vermek düzenleme açısından mümkün mü?
5. Pilot için hangi il veya ilçe uygun olur? Bizim önerimiz: İzmir kent merkezi (ısı adası) ve Manisa (tarımsal sulama).
6. Portföyünüzün yüzde kaçı saatlik ölçümle, yüzde kaçı profille uzlaştırılıyor? Profilli abonede dengesizliği asıl ay toplamındaki hata mı belirliyor? (Analiz 19: GDZ ve ADM profil katsayıları sıcaklıkla ilişkisiz.)

## Veriyi aldığımızda ilk işler

- Saatlik ön testi Ege portföyü üzerinde tekrarlamak ve gerçek dengesizlik maliyetiyle tasarrufu ölçmek.
- Şirketin kendi portföyünde TL/MWh farkını ölçmek; ölçekleme senaryolarını (8,8 ve 29,6 mn TL/yıl, ikisi de üst sınır, **varsayım**, Analiz 30) gerçek veriyle değiştirmek: saatlik uzlaştırılan hacmin payı ve profilli meskende aylık hacim tahmininin değeri belirleyici.
- Sayaç okuma takvimiyle Ağustos kaymasını test etmek.
- Fatura kaynaklı çağrılar ile sıcak dönemler arasındaki ilişkiyi ölçmek.
