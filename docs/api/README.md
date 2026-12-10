# MetrOtoM API (taslak)

Hakem görüşü: ekip Ege dışında; Ege'deki saha doğrulaması ve mobil uygulama API entegrasyonu yakın koordinasyon istiyor. Entegrasyonun büyük kısmı uzaktan yapılabilir. Bu klasör, şirketin sistemleriyle nasıl bağlanacağımızı bugünden tanımlar.

- [`openapi.yaml`](openapi.yaml): API sözleşmesi (OpenAPI 3.0). Swagger Editor'e (https://editor.swagger.io) yapıştırarak okunabilir.
- [`ornek-tahmin.json`](ornek-tahmin.json): `/portfoy/tahmin` için örnek çıktı (canlı modelle, 16–17 Temmuz 2025 havası).

| Uç | Ne verir | Kim kullanır |
|---|---|---|
| `GET /portfoy/tahmin` | 48 saatlik tahmin, normal havaya göre hava etkisi, riskli saat | Tahmin ve portföy ekibi |
| `GET /portfoy/riskli-saatler` | Ardışık risk aralıkları ve tahmini TL etkisi | Enerji ticareti |
| `POST /abone/bildirim-adaylari` | Anonim abone listesinden bildirim önerisi; dinamik bildirim bütçesi (48 saat kuralı, 3 sessiz uyarıda soğuma; sabit haftalık kota yok) ve kontrol grubu işareti | Mobil uygulama ekibi |
| `GET /sulama/et0` | FAO-56 bitki su ihtiyacı, gün gün | Tarımsal sulama abonelerine bildirim |
| Webhook `riskOlustu` | Yeni risk aralığı oluşunca şirketin adresine bildirim | Entegrasyon |

**Uzaktan çalışma planı:** test ortamında (sandbox) bağlantı ve sözleşme testleri; haftalık çevrim içi ilerleme toplantısı ve rapor; pilot başında ve yaz öncesi saha ziyareti; Ege Teknopark kuluçkası ile İzmir'de çalışma alanı. Kişisel veri MetrOtoM'a gelmez; abone kimlikleri şirket tarafında anonimleştirilir.
