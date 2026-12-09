# Mentorluk görüşmesi, 10 Aralık 2026 — Doç. Dr. Elif Tunalı Çalışkan ve Dr. Murat Ödemiş

Amaç: internette bulamadığımız, iki mentorun uzmanlığıyla cevaplanabilecek sorular. Her soru bir karara bağlı; cevabı not edip ilgili analize işleyeceğiz.

## Kim kimdir (açık kaynaklardan)

**Doç. Dr. Elif Tunalı Çalışkan** — Ege Üniversitesi İİBF İktisat Bölümü (RePEc kaydı). Yayınları: EXPO'nun İzmir ekonomisine olası etkisinin bölgesel girdi-çıktı analizi (Aydoğuş, Değer, Tunalı Çalışkan, Gürel Günal, 2015); Yeni Ekonomik Coğrafya çerçevesinde işgücü hareketliliği; akıllı turizmde sensör yerleşimi (2019). Güçlü olduğu yer: **bölgesel ekonomi, etki ölçümü, İzmir ekonomisi, turizm**.

**Dr. Murat Ödemiş** — İzmir'de kurulan girişim stüdyosu Univenn'de (2021, "mavi okyanus" pazarlarında girişim kurup çıkaran stüdyo; LinkedIn: "Building startups, not-ordinary way"). Yaşar Üniversitesi Bilgisayar Mühendisliği'nde doktora: siber tehdit istihbaratında kullanıcı davranışını belirlemek için mobil ve web analitiği (2021); yüksek lisans: mobil tabanlı elektronik seçim sistemi. IEEE öğrenci kolu kurucu başkanı. Güçlü olduğu yer: **girişim kurma, ürün ve mobil analitik, kullanıcı davranışı ölçümü, güvenlik**.
> Not: Aynı isimde Gümüşhane Üniversitesi'nde turizm alanında bir öğretim üyesi de var. Kampın İzmir bağlamı ve girişim mentorluğu nedeniyle Univenn'deki Murat Ödemiş olduğunu varsaydık; görüşmenin başında teyit edin.

## Görüşmeden önce modele yaptıklarımız

1. **İktisatçı gözüyle (Elif Hoca için):** Analiz 23'e refah ayrımı eklendi. Abone faturasındaki tasarrufun bir kısmı transfer (perakendeci geliri, dağıtım bedeli, vergi); toplumsal kazanç üretilmeyen enerjinin marjinal maliyeti. Bildirim günlerinde 18–22 ortalama PTF 2.899 TL/MWh (2024): %3 katılımda kaynak tasarrufu **1,0–1,6 mn TL** (abone faturasındaki 1,1–2,2 mn TL'nin yanında).
2. **Ürün ve ölçüm gözüyle (Murat Bey için):** API'ye `/bildirim/olay` ucu eklendi: erişim (ulaştı), etkileşim (açıldı), katılım (yaptım), kapatma ve deney kolu ayrı kaydediliyor; anonim abone anahtarı, kişisel veri yok. Dinamik bildirim bütçesinin soğuma kuralı bu olaylardan besleniyor (Analiz 24).

## Elif Tunalı Çalışkan'a sorular (bölgesel ekonomi ve etki ölçümü)

1. **Transfer mi kazanç mı?** Abone faturasındaki tasarrufu jüriye "tasarruf" diye sunuyoruz; kaynak tasarrufu (marjinal maliyet) ayrıca 1,0–1,6 mn TL. Bir yatırımcı ve bir kamu kurumu karşısında hangisini başa koymalıyız? Sübvansiyonlu tarifede (SKTT altı) tüketim azalınca kamunun sübvansiyon yükü de azalıyor; bunu üçüncü kalem olarak saymak doğru mu?
2. **Bölgesel etki:** EXPO çalışmanızdaki girdi-çıktı yaklaşımıyla, sıcak dalgalarında Ege'de ticarethane ve tarımsal sulamada maliyet artışının bölge ekonomisine dolaylı etkisini kabaca gösterebilir miyiz? Hangi çarpan ya da tablo (TÜİK bölgesel girdi-çıktı?) kabul görür?
3. **Muğla ve turizm:** Analiz 18'de Muğla ticarethanesi en sıcağa duyarlı segment (100 soğutma derece-günü başına +%34). Turizm doluluk verisini (konaklama istatistikleri) tahmine eklemek mantıklı mı; hangi kaynak aylık/il bazında güvenilir?
4. **Pazar büyüklüğü:** Görevli portföyü EPİAŞ'tan 16,7 TWh hesapladık; sürdürülebilirlik raporlarından türettiğimiz satış rakamı çok daha düşük çıktı. Akademik olarak hangisini pazar büyüklüğü diye savunmalıyız?
5. **3.000 kWh sınırı:** 2027'de yüksek tüketimli gruba geçecek mesken abonelerinin bölgesel dağılımını (il, gelir düzeyi) tahmin etmek için hangi veri ya da yöntemi önerirsiniz? Hedeflememiz buna dayanıyor.
6. **Hakem eleştirisi "Samsun'dan Ege'ye":** Bölge dışından gelen bir ekibin bölgesel ekonomiye katkısını anlatırken neyi vurgulamalıyız?

## Murat Ödemiş'e sorular (girişim, ürün, mobil analitik)

1. **Erişim en büyük belirsizlik:** Literatüre göre etkiyi belirleyen bildirimin kaç aboneye ulaştığı (ABD'de uygulama kullanımı %56, eski ölçümde indirme %4–7). Bir kurumsal mobil uygulamada bildirim izni ve açılma oranı için gerçekçi Türkiye rakamları nedir? Varsayılan açık bildirim (opt-out) mi, SMS mi?
2. **Ölçüm tasarımı:** `/bildirim/olay` şeması (gönderildi, ulaştı, açıldı, yaptım, kapattı, deney kolu) pilot için yeterli mi? Mobil analitikte hangi olayı unutuyoruz? Kontrol grubunu uygulama içinde nasıl temiz tutarız?
3. **"Yaptım" düğmesi güvenilir mi?** Literatürde bir düğmeye basmak gerekmesi tepkiyi birkaç kat değiştiriyor. Öz-bildirimin doğruluğunu sayaç verisi olmadan nasıl sınarız?
4. **Satış modeli:** Lisans (yıllık ~4,7 mn TL hedef), sonuca bağlı fiyat (kazanılan dengesizlik bedelinden pay) ve abone başı fiyat arasında ilk müşteri için hangisi kapıyı en kolay açar? Univenn'in gördüğü B2B enerji/kurumsal satış döngüsü ne kadar sürüyor?
5. **Stüdyo ya da kuluçka:** BİGG → Ege Teknopark kuluçka → melek planımızda, bir girişim stüdyosuyla ortak kurma ne zaman mantıklı olur? Öğrenci kurucularda hisse ve rol dağılımında ilk yıl en çok yapılan hata nedir?
6. **Güvenlik ve KVKK:** Anonim sayaç verisi ve olay akışı için şirketin bilgi güvenliği ekibi ilk toplantıda ne soracak? Siber güvenlik tarafında hangi belgeyi (ör. veri akış şeması, şifreleme, erişim kayıtları) hazırlamalıyız?

## Görüşme sonrası

Her cevap ilgili yere işlenecek: refah ayrımı ve pazar büyüklüğü → Analiz 20, 23; erişim ve ölçüm → Analiz 23, 24, `docs/katilim-literatur.md`, API; satış modeli ve kuluçka → talep ve finans slaytları; güvenlik → `docs/pilot-veri-talebi.md`.

Kaynaklar: RePEc Elif Tunalı Çalışkan sayfası (ideas.repec.org/e/ptu47.html); DergiPark yazar sayfaları; Yaşar Üniversitesi GCRIS, Murat Ödemiş; LinkedIn mrtodemis; superscout.co Univenn.
