# Varsayım kaydı ve başarısızlık ölçütleri

MetrOtoM'un tuttuğunu söyleyebilmesi için doğru çıkması gereken varsayımlar. Her biri için bugünkü kanıt, pilotta nasıl sınanacağı, geçme eşiği ve tutmazsa ne yapacağımız. Eşikler bizim önceden koyduğumuz ölçütlerdir; pilot sonucuna göre değiştirilmez, yalnız gerekçesiyle güncellenir.

Durum: **Kanıt var** (gerçek veriyle geriye dönük), **Kısmen** (dolaylı ya da literatür), **Kanıt yok** (henüz sınanmadı).

| Kod | Varsayım | Durum | Bugünkü kanıt | Pilotta sınama | Geçme eşiği | Tutmazsa |
|---|---|---|---|---|---|---|
| **T1** | Hava, perakendecinin tüketim tahmin hatasını büyütüyor ve 2 gün önceki tahminle bu hata düşürülebiliyor | Kanıt var (Türkiye geneli) | İki yıl, gerçek tahminle: yaz dengesizliği 2024 −%13,5, 2025 −%21,9; en sıcak günler −%14 ve −%31 [27] | Aydem/Gediz saatlik ölçülen portföyünde aynı geriye dönük test, 4 hafta, canlı entegrasyon yok | Yaz dengesizlik maliyetinde şirketin mevcut tahminine göre en az −%5 | Perakendeci tarafını bırakır, abone tarafına ve sulamaya odaklanırız |
| **T2** | Etki Ege'de Türkiye ortalamasından zayıf değil | Kısmen (aylık veri) | Nisan → Temmuz tüketim artışı Türkiye %37, Ege'nin 5 ili %48 [13]; il ve segment modeli 2026'da görmediği veride havanın açıkladığı pay mesken 0,74–0,80 [18] | Aynı test, Ege portföyünde | T1 eşiği Ege portföyünde de geçilir | Bölgesel öznitelikleri (beş nokta, ısı adası, sulama) yeniden kurar, eşik tutmazsa T1'in "tutmazsa" kolonuna geçeriz |
| **V1** | Aydem/Gediz pilot için anonim, toplulaştırılmış saatlik tüketim paylaşır | Kanıt yok | Kamp tarafı Gediz verisini istedi, henüz yanıt yok | [Pilot veri talebi](pilot-veri-talebi.md); veri protokolü | Pilotun ilk 4 haftasında saatlik veri | EPİAŞ il bazlı aylık veriyi havayla saatlere ayrıştırırız; yöntem ulusal saatlik veride sınandı: yazın saatlik hata %3,3, sıcak günlerde %2,6 [29] |
| **A1** | Bildirim mesken abonelerinin en az %20'sine ulaşır (uygulama ve izin) | Kanıt yok | Varsayım; literatürde uygulama kullanımı %56 (ABD), eski ölçümde indirme %4–7 [23] | `/bildirim/olay` şemasında "gönderildi → ulaştı" oranı | Pilot grubunda ulaşma ≥ %20 | SMS yedek kanalı ve fatura ekranı; sunumdaki abone kazancı erişimle orantılı küçülür |
| **A2** (H3) | Uyarı alan abone 18–22 tüketimini azaltır | Kısmen (literatür) | Kontrol gruplu çalışmada bildirim alanlarda %3,8 (Brandon ve ark. 2019, 13–18 için); sunumdaki %3 katılım senaryosu literatürün ihtiyatlı ucunda [23] | Kontrol gruplu deney (`deney_kolu`), OSOS'lu abonede ölçülen kayma | Kontrol grubuna göre istatistiksel olarak anlamlı düşüş | Mesajı ve saati değiştiririz; yine yoksa abone tarafını bildirimden fatura tahmini ekranına indiririz |
| **A3** | Dinamik bütçe bildirim yorgunluğunu önler | Kısmen (sentetik) | Dinamik bütçe bildirimleri %69–72 azaltıyor, sıcak blokların %99–100'ünü yakalıyor; aboneler sentetik [24] | "izin geri alındı" ve "kapattı" olayları | Aylık izin geri alma ≤ %5 | Bütçeyi daraltırız (haftada 1); yalnız 3.000 kWh sınırına yaklaşan abonelere göndeririz |
| **A4** | "Yaptım" düğmesi güvenilir bir katılım ölçüsü | Kanıt yok | Olay kalitesi kuralları hazır (`canli/olay_kalite.py`) | Bayraklı olay oranı; OSOS'lu abonede "yaptım" ile ölçülen kaymanın uyumu | Bayraklı olay < %10 | Katılımı yalnız sayaçla ölçülen kaymadan hesaplarız |
| **P1** | Abone tarafı perakendeciye itiraz ve çağrı yükünde değer yaratır | Kısmen | Yazın itirazların ~%15'i fazla; uyarılar yüksek fatura çağrılarını kontrol gruplu çalışmada %15 azaltmış; %20 erişimle yılda ~530–780 itiraz önlenir [22] | Pilot bölgede yaz itiraz ve çağrı sayısı, benzer bir kontrol bölgesine göre | Kontrol bölgesine göre itirazlarda düşüş | Bu kalemi satış argümanından çıkarırız; çağrı tasarrufu zaten küçük |
| **P2** | Perakendeci lisans için ödeme yapar | Kanıt yok | Henüz müşteri görüşmesi yok | Aydem/Gediz portföy ve müşteri ilişkileri ekipleriyle görüşme; son soru: "Siz bize nasıl katkı sağlarsınız?" | Pilot için veri protokolü imzası ya da niyet mektubu | Sonuca bağlı fiyata geçeriz: kazanılan dengesizlik bedelinden pay |

## Projeyi neden durdururduk?

- **T1 Aydem/Gediz portföyünde de tutmazsa ve P2'de niyet yoksa:** Perakendeci tarafı yok demektir. Abone tarafı tek başına bir iş modeli taşımaz.
- **V1 bir yıl içinde sağlanamazsa:** Bölgesel doğrulama yapılamaz. Yalnız kamuya açık veriyle danışmanlık ve araştırma ölçeğinde kalırız.

## En riskli üç varsayım

1. **P2 ödeme isteği:** Hiç kanıtımız yok, en ucuz sınama müşteri görüşmesi.
2. **A1 erişim:** Abone tarafının bütün kazancı bununla orantılı.
3. **V1 veri:** Pilotun ilk adımı buna bağlı.

T1 ise en sağlam varsayımımız: iki yıl gerçek veriyle sınandı.

Köşeli parantezdeki sayılar README'deki analiz numaralarıdır.
