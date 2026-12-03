# Pilot veri talep listesi

10 Aralık mentörlük oturumunda ve pilot görüşmelerinde Aydem Perakende ve Gediz Perakende'den isteyeceğimiz veriler. Liste, ön analizlerde açık veriyle yapamadığımız şeylerden çıktı: bölge bazlı saatlik tüketim açık değil, il bazlı veri yalnızca aylık, abone ve tarife bilgisi hiç yok.

**Kişisel verilerin korunması:** Kişiyi tanımlayan hiçbir bilgi (ad, adres, abone numarası, TC kimlik no) istemiyoruz. Abone düzeyindeki veri anonim bir kimlikle, ilçe düzeyinde konumla ve KVKK'ya uygun bir veri paylaşım sözleşmesiyle alınır. Toplulaştırılmış veri yeterli olan yerde abone düzeyi veri istemiyoruz. Gizlilik sözleşmesi (NDA) imzalamaya hazırız.

## Öncelik 1: tahmin motorunu bölge düzeyinde doğrulamak için

| Veri | Ayrıntı ve dönem | Ne için | Hangi sınırlılığı kapatır |
|---|---|---|---|
| Portföy saatlik tüketimi | Görevli tedarik portföyü, il veya dağıtım bölgesi bazında, saatlik, 2024–2026 | Modeli Ege portföyünde eğitmek ve test etmek | Saatlik testimiz Türkiye geneli tüketimle yapıldı |
| Gün öncesi pozisyon ve gerçekleşen dengesizlik | Saatlik GÖP alım miktarı ve dengesizlik maliyeti (TL), aynı dönem, toplulaştırılmış | Tasarrufu gerçek dengesizlik maliyetiyle ölçmek | Maliyeti PTF/SMF ile yaklaşık bir kuralla hesapladık |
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

| Veri | Ayrıntı ve dönem | Ne için | Hangi sınırlılığı kapatır |
|---|---|---|---|
| Sayaç okuma takvimi | Mesken sayaçlarının okunduğu günlerin dağılımı | Mesken zirvesinin neden en sıcak aydan bir ay sonra geldiğini doğrulamak | "Sayaç okuma dönemi" açıklaması şu an bir hipotez |
| Fatura kaynaklı çağrılar | Aylık çağrı sayısı, konu kodu "yüksek fatura" olanlar, il bazında, 2024–2026 | Fatura şoku ile hava arasındaki ilişkiyi ölçmek | Çağrı etkisini hiç ölçmedik |
| Geç ödeme oranı | Aylık, segment bazında | Sıcak aylardan sonra tahsilat etkisi | |
| Tedarikçi değiştiren abone sayısı | Aylık, segment ve il bazında | Müşteri kaybı risk skorunu eğitmek ve test etmek | Müşteri kaybı verisi yok |

## Mentörlere soracağımız sorular

1. Görevli tedarik portföyünde dengesizlik maliyeti nasıl hesaplanıyor ve ne kadarı tarifeye yansıyor? Tasarrufu hangi göstergeyle ölçmemizi istersiniz?
2. Bugün talep tahmininde hangi hava verisini kullanıyorsunuz, tahmin kaç saat önceden yapılıyor? MetrOtoM'un çıktısı mevcut sürece nasıl girmeli?
3. Mevcut mobil uygulamaya bildirim göndermek için bir API veya entegrasyon yolu var mı? Bildirim izinleri ve uygulamayı kullanmayan aboneler için SMS süreci nasıl işliyor?
4. Kaydırma yapan aboneye kampanya veya puan vermek düzenleme açısından mümkün mü?
5. Pilot için hangi il veya ilçe uygun olur? Bizim önerimiz: İzmir kent merkezi (ısı adası) ve Manisa (tarımsal sulama).

## Veriyi aldığımızda ilk işler

- Saatlik ön testi Ege portföyü üzerinde tekrarlamak ve gerçek dengesizlik maliyetiyle tasarrufu ölçmek.
- Kaba kazanç tahminini (≈13 milyon TL/yıl, yalnız İzmir, **varsayım**) gerçek veriyle güncellemek.
- Sayaç okuma takvimiyle Ağustos kaymasını test etmek.
- Fatura kaynaklı çağrılar ile sıcak dönemler arasındaki ilişkiyi ölçmek.
