# Gediz Perakende kamuya açık raporları (toplulaştırılmış)

Bu klasördeki sayılar Gediz Perakende'nin internet sitesinde yayımladığı raporlardan, 9 Aralık 2026'da kullanıcının bilgisayarındaki tarayıcıyla okunarak toplulaştırıldı. **Kişisel veri içermez**; kaynak dosyalardaki kişi düzeyindeki satırlar (11-A) indirilmedi, saklanmadı, kullanılmadı.

- `ticari_kalite_12B_aylik.csv`: Ticari Kalite Göstergeleri, 12-B aylık dosyaları (2021–2025): Tüketici Hizmetleri Merkezine yapılan başvurular, Fatura Ödeme İtirazları 1 ve 2. Kaynak: https://www.gedizperakende.com.tr/bilgi/ticari-kalite-gostergeleri
- `sikayet_ozet_aylik.csv`: Tüketicilerden Gelen Şikâyetler Özet Raporu, aylık (Ocak 2022 – Ekim 2026): toplam şikâyet, raporun kapsadığı tüketici sayısı, K2 (fatura tutarı) ve K10 (ikili anlaşma kurma süreci). Kaynak: https://www.gedizperakende.com.tr/bilgi/tu-keticilerden-gelen-s-ikayetler-o-zet-raporu

Veri notları: 2021'de 4, 6 ve 10. aylar dosyada yok. 2023 ve 2025 Mart'ta başvuru sayısı boş. Fatura Ödeme İtirazları 1 Ekim 2024'te ~1.500'den ~450'ye düşüyor; tanım ya da süreç değişikliği olabilir, ay ay kıyaslar bu kırılmanın iki yanında ayrı yapılmalı. Sitedeki "11-A 2025" arşivi 2022–2023 kayıtlarını, 12-B 2025 "Yılı Özeti" dosyası 2023 değerlerini içeriyor; bu yüzden yalnız aylık 12-B dosyaları kullanıldı. Şikâyet raporundaki tüketici sayısı (2024'te ~5.500, Ekim 2026'da 85.608) Gediz'in toplam görevli abone sayısı değil; raporun kapsadığı tüketici kümesi.
