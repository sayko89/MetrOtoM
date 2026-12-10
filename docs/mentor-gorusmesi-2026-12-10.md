# Mentorluk görüşmesi, 10 Aralık 2026 — Doç. Dr. Elif Tunalı Çalışkan ve Dr. Murat Ödemiş

Amaç: internette bulamadığımız, iki mentorun uzmanlığıyla cevaplanabilecek sorular. Her soru bir karara bağlı; cevabı not edip ilgili analize işleyeceğiz.

## Kim kimdir (açık kaynaklardan)

**Doç. Dr. Elif Tunalı Çalışkan** — Ege Üniversitesi İİBF İktisat Bölümü (RePEc kaydı). Yayınları: EXPO'nun İzmir ekonomisine olası etkisinin bölgesel girdi-çıktı analizi (Aydoğuş, Değer, Tunalı Çalışkan, Gürel Günal, 2015); Yeni Ekonomik Coğrafya çerçevesinde işgücü hareketliliği; akıllı turizmde sensör yerleşimi (2019). Güçlü olduğu yer: **bölgesel ekonomi, etki ölçümü, İzmir ekonomisi, turizm**.

**Dr. Murat Ödemiş** — İzmir'de kurulan girişim stüdyosu Univenn'de (2021, "mavi okyanus" pazarlarında girişim kurup çıkaran stüdyo; LinkedIn: "Building startups, not-ordinary way"). Yaşar Üniversitesi Bilgisayar Mühendisliği'nde doktora: siber tehdit istihbaratında kullanıcı davranışını belirlemek için mobil ve web analitiği (2021); yüksek lisans: mobil tabanlı elektronik seçim sistemi. IEEE öğrenci kolu kurucu başkanı. Güçlü olduğu yer: **girişim kurma, ürün ve mobil analitik, kullanıcı davranışı ölçümü, güvenlik**.
> Not: Aynı isimde Gümüşhane Üniversitesi'nde turizm alanında bir öğretim üyesi de var. Kampın İzmir bağlamı ve girişim mentorluğu nedeniyle Univenn'deki Murat Ödemiş olduğunu varsaydık; görüşmenin başında teyit edin.

## Görüşmeden önce modele yaptıklarımız

1. **İktisatçı gözüyle (Elif Hoca için):** Analiz 23'e refah ayrımı eklendi. Abone faturasındaki tasarrufun bir kısmı transfer (perakendeci geliri, dağıtım bedeli, vergi); toplumsal kazanç üretilmeyen enerjinin marjinal maliyeti. Bildirim günlerinde 18–22 ortalama PTF 2.899 TL/MWh (2024): %3 katılımda kaynak tasarrufu **1,0–1,6 mn TL** (abone faturasındaki 1,1–2,2 mn TL'nin yanında).
2. **Ürün ve ölçüm gözüyle (Murat Bey için):** API'ye `/bildirim/olay` ucu eklendi: erişim (ulaştı), etkileşim (açıldı), katılım (yaptım), kapatma ve deney kolu ayrı kaydediliyor; anonim abone anahtarı, kişisel veri yok. Dinamik bildirim bütçesinin soğuma kuralı bu olaylardan besleniyor (Analiz 24).

3. **Hava noktası yerleşimi (Analiz 25; Elif Hoca'nın akıllı turizmde sensör yerleşimi çalışmasından esinle):** Muğla'yı tek noktayla (Bodrum) temsil etmek yerine beş noktayı (Bodrum, Marmaris, Fethiye, Milas, Muğla merkez) denedik. 2023–2025'le eğitip 2026'nın 10 ayında sınadık: ticarethane hatası %7,7 → %6,4 (beş nokta ortalaması; kıyı ortalaması %6,3), mesken %10,6 → %9,9. Varsayılan artık beş nokta. Test dönemi kısa; diğer illerde de denenecek.
4. **Olay kalitesi (`canli/olay_kalite.py`; Murat Bey'in kullanıcı davranışı analitiği çalışmasından esinle):** `/bildirim/olay` akışında beş kural: açılmadan "yaptım", açılmayla "yaptım" arası 2 saniyeden kısa, sıra dışı olay, aynı anahtardan dakikada 20'den fazla olay, OSOS'lu abonede "yaptım" var ama ölçülen düşüş yok. Bayraklı olaylar silinmiyor; katılım ve soğuma hesabından dışlanıyor. Testleri `tests/test_olay_kalite.py`.

## İlgilerini çekebilecek taraflarımız

**Elif Hoca:** İzmir dışındaki dört ilde bölgesel fark (Analiz 18: Muğla ticarethanesi sıcağa en duyarlı segment, turizm etkisi); abone faturası ile kaynak tasarrufu ayrımı (refah, Analiz 23); 2027'de 3.000 kWh sınırını aşacak meskenlerin bölgesel dağılımı (Analiz 24); sensör yerleşimi sorusunun enerji verisindeki karşılığı (Analiz 25). Bölgesel girdi-çıktı tarafında henüz bir şey hesaplamadık; çarpan iddiamız yok.

**Murat Bey:** Ölçülen davranışa dayalı ürün (olay şeması, deney kolu, olay kalitesi); perakendecinin bugün dolduramadığı bir boşluk (saatlik veriden abone davranışına giden kapalı döngü); açık kaynak ve tekrar üretilebilir kanıt (25 analiz, testler, API sözleşmesi); BİGG → kuluçka → melek yolunda öğrenci kurucularla şirketleşme.

## Elif Tunalı Çalışkan'a sorular (bölgesel ekonomi ve etki ölçümü)

1. **Transfer mi kazanç mı?** Abone faturasındaki tasarrufu jüriye "tasarruf" diye sunuyoruz; kaynak tasarrufu (marjinal maliyet) ayrıca 1,0–1,6 mn TL. Bir yatırımcı ve bir kamu kurumu karşısında hangisini başa koymalıyız? Sübvansiyonlu tarifede (SKTT altı) tüketim azalınca kamunun sübvansiyon yükü de azalıyor; bunu üçüncü kalem olarak saymak doğru mu?
2. **Bölgesel etki:** EXPO çalışmanızdaki girdi-çıktı yaklaşımıyla, sıcak dalgalarında Ege'de ticarethane ve tarımsal sulamada maliyet artışının bölge ekonomisine dolaylı etkisini kabaca gösterebilir miyiz? Hangi çarpan ya da tablo (TÜİK bölgesel girdi-çıktı?) kabul görür?
3. **Muğla ve turizm:** Analiz 18'de Muğla ticarethanesi en sıcağa duyarlı segment (100 soğutma derece-günü başına +%34). Turizm doluluk verisini (konaklama istatistikleri) tahmine eklemek mantıklı mı; hangi kaynak aylık/il bazında güvenilir?
4. **Pazar büyüklüğü:** Görevli portföyü EPİAŞ'tan 16,7 TWh hesapladık; sürdürülebilirlik raporlarından türettiğimiz satış rakamı çok daha düşük çıktı. Akademik olarak hangisini pazar büyüklüğü diye savunmalıyız?
5. **3.000 kWh sınırı:** 2027'de yüksek tüketimli gruba geçecek mesken abonelerinin bölgesel dağılımını (il, gelir düzeyi) tahmin etmek için hangi veri ya da yöntemi önerirsiniz? Hedeflememiz buna dayanıyor.
6. **Girdi-çıktı ile dolaylı etki:** Sizin de içinde olduğunuz İzmir bölgesel girdi-çıktı çalışmasını (İZKA için hazırlanan tablo) kullanarak sıcak dalgasının ticarethane maliyetine dolaylı etkisini örnek düzeyde göstermek doğru olur mu? Tabloyu paylaşabilir misiniz; İzmir dışındaki dört il için hangi uyarlama savunulabilir? (Şu an hiçbir çarpan kullanmıyoruz.)
7. **Hava noktası:** Analiz 25'te beş nokta ortalaması tek noktadan iyi çıktı. Sensör yerleşimi çalışmanızdaki yöntem (ör. kapsama ya da ağırlıklandırma) noktaları tüketime ya da nüfusa göre ağırlıklandırmamız için uygun mu?
8. **Hakem eleştirisi "Ege dışından bir ekip":** Bölge dışından gelen bir ekibin bölgesel ekonomiye katkısını anlatırken neyi vurgulamalıyız?

## Murat Ödemiş'e sorular (girişim, ürün, mobil analitik)

1. **Erişim en büyük belirsizlik:** Literatüre göre etkiyi belirleyen bildirimin kaç aboneye ulaştığı (ABD'de uygulama kullanımı %56, eski ölçümde indirme %4–7). Bir kurumsal mobil uygulamada bildirim izni ve açılma oranı için gerçekçi Türkiye rakamları nedir? Varsayılan açık bildirim (opt-out) mi, SMS mi?
2. **Ölçüm tasarımı:** `/bildirim/olay` şeması (gönderildi, ulaştı, açıldı, yaptım, kapattı, deney kolu) pilot için yeterli mi? Mobil analitikte hangi olayı unutuyoruz? Kontrol grubunu uygulama içinde nasıl temiz tutarız?
3. **"Yaptım" düğmesi güvenilir mi?** Literatürde bir düğmeye basmak gerekmesi tepkiyi birkaç kat değiştiriyor. Öz-bildirimin doğruluğunu sayaç verisi olmadan nasıl sınarız?
4. **Satış modeli:** Lisans (yıllık ~4,7 mn TL hedef), sonuca bağlı fiyat (kazanılan dengesizlik bedelinden pay) ve abone başı fiyat arasında ilk müşteri için hangisi kapıyı en kolay açar? Univenn'in gördüğü B2B enerji/kurumsal satış döngüsü ne kadar sürüyor?
5. **Stüdyo ya da kuluçka:** BİGG → Ege Teknopark kuluçka → melek planımızda, bir girişim stüdyosuyla ortak kurma ne zaman mantıklı olur? Öğrenci kurucularda hisse ve rol dağılımında ilk yıl en çok yapılan hata nedir?
6. **Olay kalitesi kuralları:** `canli/olay_kalite.py`'deki beş kural (2 saniye eşiği, dakikada 20 olay, OSOS çelişkisi) makul mü? Doktora çalışmanızda kullanıcı davranışından anomali ayırırken hangi sinyaller işe yaradı; biz neyi kaçırıyoruz?
7. **Güvenlik ve KVKK:** Anonim sayaç verisi ve olay akışı için şirketin bilgi güvenliği ekibi ilk toplantıda ne soracak? Siber güvenlik tarafında hangi belgeyi (ör. veri akış şeması, şifreleme, erişim kayıtları) hazırlamalıyız?

## İki mentora birden (müşteri görüşmesine köprü)

Henüz hiç müşteri görüşmemiz yok ([müşteri görüşmesi şablonu](musteri-gorusmesi-sablonu.md)). Görüşmenin sonunda: **"Aydem ya da Gediz Perakende'de portföy veya müşteri ilişkileri tarafında bizi kimle tanıştırabilirsiniz?"** Murat Bey'e ek olarak: "Bu soruları bir enerji şirketinde kime sormalıyız, ilk görüşmede neyi sormamalıyız?"

## Görüşme sonrası

Her cevap ilgili yere işlenecek: refah ayrımı ve pazar büyüklüğü → Analiz 20, 23; hava noktası → Analiz 25; olay kalitesi → `canli/olay_kalite.py`; erişim ve ölçüm → Analiz 23, 24, `docs/katilim-literatur.md`, API; satış modeli ve kuluçka → talep ve finans slaytları; güvenlik → `docs/pilot-veri-talebi.md`.

Kaynaklar: RePEc Elif Tunalı Çalışkan sayfası (ideas.repec.org/e/ptu47.html); DergiPark yazar sayfaları; Yaşar Üniversitesi GCRIS, Murat Ödemiş; LinkedIn mrtodemis; superscout.co Univenn.
