<p align="center">
  <img src="assets/banner.svg" alt="MetrOtoM — Havayı 48 saat önceden oku, faturayı önceden göster. Yenilikçi Fikirler Kampı 2026" width="100%">
</p>

<p align="center">
  <b>Meteoroloji tabanlı talep tahmini ile perakende elektrik tedarikçileri ve aboneleri için erken uyarı platformu.</b><br>
  <i>Sıcak hava dalgasını 48 saat önceden görüp perakendeciye pozisyonunu, aboneye faturasını önceden gösterir.</i>
</p>

<p align="center">
  <img alt="Yenilikçi Fikirler Kampı 2026" src="https://img.shields.io/badge/Yenilik%C3%A7i%20Fikirler%20Kamp%C4%B1-2026-EB6834?style=flat-square&labelColor=0E1B2C">
  <img alt="Tema: Yapay Zekâ ve Otonom Enerji Sistemleri" src="https://img.shields.io/badge/tema-Yapay%20Zek%C3%A2%20ve%20Otonom%20Enerji-2A78D6?style=flat-square&labelColor=0E1B2C">
  <img alt="Durum: ön analiz + canlı demo" src="https://img.shields.io/badge/durum-%C3%B6n%20analiz%20%2B%20canl%C4%B1%20demo-9FB7D6?style=flat-square&labelColor=0E1B2C">
  <img alt="Veri: açık veri" src="https://img.shields.io/badge/veri-EP%C4%B0A%C5%9E%20%C2%B7%20Open--Meteo%20%C2%B7%20MODIS-9FB7D6?style=flat-square&labelColor=0E1B2C">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-9FB7D6?style=flat-square&labelColor=0E1B2C">
  <img alt="Lisans: MIT" src="https://img.shields.io/badge/lisans-MIT-9FB7D6?style=flat-square&labelColor=0E1B2C">
</p>

<p align="center">
  <a href="https://sayko89.github.io/MetrOtoM/"><b>Canlı demo</b></a> &nbsp;·&nbsp;
  <a href="#sunum">Sunum</a> &nbsp;·&nbsp;
  <a href="#ön-analizler"><b>Bulgular</b></a> &nbsp;·&nbsp;
  <a href="#nasıl-çalışır">Nasıl çalışır?</a> &nbsp;·&nbsp;
  <a href="#çalıştırma">Çalıştırma</a> &nbsp;·&nbsp;
  <a href="#repo-yapısı">Repo yapısı</a> &nbsp;·&nbsp;
  <a href="docs/kullanim-senaryolari.md">Kullanım senaryoları</a> &nbsp;·&nbsp;
  <a href="docs/varsayim-kaydi.md">Varsayım kaydı</a> &nbsp;·&nbsp;
  <a href="docs/deger-onerisi-kanvasi.md">Değer önerisi kanvası</a> &nbsp;·&nbsp;
  <a href="docs/musteri-gorusmesi-sablonu.md">Müşteri görüşmesi şablonu</a> &nbsp;·&nbsp;
  <a href="docs/inovasyon-hazirlik-seviyeleri.md">Hazırlık seviyeleri</a> &nbsp;·&nbsp;
  <a href="docs/pazar-buyuklugu.md">Pazar büyüklüğü</a> &nbsp;·&nbsp;
  <a href="docs/kaynakca.md">Kaynakça</a> &nbsp;·&nbsp;
  <a href="docs/juri-sorulari.md">Jüri soruları</a>
</p>

<br>

**Ekip:** Safiye Özkan · Zeynep Dikbaş · Nida Özen · Ceyda Köprülü (Samsun Üniversitesi) · **Tema:** Yapay Zekâ ve Otonom Enerji Sistemleri · **Etkinlik:** Yenilikçi Fikirler Kampı 2026 (Ege Teknopark · Aydem Perakende · Gediz Perakende)

**MetrOtoM**, meteorolojik tahminleri ve iklimsel parametreleri makine öğrenmesiyle birleştirip perakende abone portföyünün saatlik tüketimini 48 saat önceden, belirsizlik aralığıyla birlikte tahmin eder. Tek bir tahmin motorundan iki çıktı üretir:

- **Perakende çıktısı** (API ile şirketin mevcut iç sistemlerine): Portföy tahmini, "yarın 14:00–17:00 arası sapma riski yüksek" türünde dengesizlik uyarısı ve tahmini TL etkisi; ay sonu fatura tahminine göre fatura şoku yaşayacak abonelerin müşteri kaybı risk listesi.
- **Abone bildirimi** (Aydem ve Gediz Perakende'nin mevcut mobil uygulamalarına API ile; uygulamayı kullanmayanlar için SMS yedek kanal): "Bu ay faturanız sıcak hava nedeniyle normalin üzerinde gelecek" uyarısı, yıllık tüketim sınırına (2027'de 3.000 kWh) yaklaşma bildirimi ve **abonenin tarifesine göre** tasarruf önerisi (aşağıdaki tablo).

İki çıktı birbirini besler: aboneler önerilere göre tüketimlerini azaltıp kaydırdıkça portföy talebi daha öngörülebilir olur, dengesizlik maliyeti ve müşteri kaybı birlikte azalır.

> Bu repo bir **proje fikri ve ön analiz** çalışmasıdır. Tüm analizler başvuru aşamasında **açık verilerle** yapıldı; aboneye ait veri kullanılmadı. Sonuçlar **ön bulgudur**, sınırlılıkları [aşağıda](#varsayımlar-ve-sınırlar) yazılı.

---

## Canlı demo

**[sayko89.github.io/MetrOtoM](https://sayko89.github.io/MetrOtoM/)** — sayfa her açıldığında 7 şehrin güncel Open-Meteo tahminini çeker, tarayıcıda modelimizle önümüzdeki 48 saatin hava kaynaklı tüketim riskini hesaplar. "Kim için?" seçicisiyle üç ekran: **perakende şirketi** (48 saatlik risk grafiği, portföy yöneticisinin 15 Temmuz 2024 senaryosu), **abone** (telefon bildirimi, İzmirli ev abonesinin 3.000 kWh senaryosu, Manisalı bağ üreticisi için canlı FAO-56 ET₀), **yatırımcı** (pazar, gelir-gider, başabaş, 12 aylık hedefler). "Geçmişte doğrula" sekmesi 2024 ön testini (Analiz 7) gün gün tekrar oynatır.

- Model: [`canli/egit.py`](canli/egit.py) — takvim + hava öznitelikli XGBoost (gecikmeli tüketim yok, çünkü canlı EPİAŞ verisi sayfada yok). 2024–2025 verisiyle eğitilir; Ekim–Aralık 2025 dışarıda tutulduğunda MAPE %2,3 (yalnız 2024 ile eğitilen önceki sürümde Ekim–Aralık 2024: %5,1). Ağaçlar [`docs/canli/model.json`](docs/canli/model.json) olarak tarayıcıda çalışır.
- Hava etkisi = aynı saatler için gerçek tahminle ve o ayın normal havasıyla (2024–2025 ortalaması) yapılan tahminin farkı.
- Seviye 2024 Türkiye geneli tüketimine göredir; pilotta Aydem ve Gediz verisiyle şirkete özel kurulur.

<p align="center"><a href="https://sayko89.github.io/MetrOtoM/"><img src="assets/ekran/01_giris.png" alt="Canlı demo giriş: Kim için? seçicisi ve veri sekmeleri" width="100%"></a></p>

### Perakende şirketi

Portföy yöneticisinin 15 Temmuz 2024 senaryosu ve aynı günün 48 saatlik grafiği. Gri çizgi gerçekleşen tüketim, kesikli mavi hava girdisiz tahmin, turuncu MetrOtoM; turuncu bantlar riskli saatler. 48 saatte yanlış tahmin bedeli 31,1 → 19,1 mn TL (−%39).

<p align="center"><img src="assets/ekran/02_portfoy_senaryo.png" alt="Portföy yöneticisi kullanım senaryosu" width="100%"></p>
<p align="center"><img src="assets/ekran/03_perakende_15temmuz.png" alt="15 Temmuz 2024: 48 saatlik tüketim, hava girdisiz tahmin ve MetrOtoM" width="100%"></p>

### Abone

Telefon bildirimi canlı tahminle oluşur. İzmirli ev abonesi (yılda 3.300 kWh) bu gidişle 3.000 kWh sınırını Kasım'da aşar; %10 tasarrufla 2.970 kWh'de kalır. Manisalı bağ üreticisi için yarının su ihtiyacı (FAO-56 ET₀) canlı hesaplanır; sulama elektriği ile ET₀ arasında aylık r = 0,87.

<p align="center"><img src="assets/ekran/04_abone.png" alt="Abone ekranı: telefon bildirimi ve İzmirli ev abonesi senaryosu" width="100%"></p>
<p align="center"><img src="assets/ekran/05_ciftci_sulama.png" alt="Manisalı bağ üreticisi: sulama elektriği ve ET₀, canlı su ihtiyacı" width="100%"></p>

### Yatırımcı

Pazar, gelir-gider, başabaş ve 1,35 mn TL ile 12 ayda üç ölçülebilir hedef.

<p align="center"><img src="assets/ekran/06_yatirimci.png" alt="Yatırımcı ekranı: pazar, gelir-gider tablosu, kilometre taşları" width="100%"></p>

Her ekranda ayrıca dayanaklı ek kullanım senaryoları var (toplam 12); her kart "Veriyle gösterildi", "Pilotta ölçülecek" ya da "Plan, varsayım" diye etiketli. Ekran görüntülerindeki canlı kısımlar örnek bir günün tahminidir.

## Sunum

Kamp sunumu, 13 slayt, 4 dakika: [docs/MetrOtoM-sunum.pdf](docs/MetrOtoM-sunum.pdf). Son slayttaki QR kod canlı demoyu açar.

<p align="center">
  <img src="assets/ekran/sunum_kapak.png" alt="Sunum kapağı" width="49%">
  <img src="assets/ekran/sunum_talep.png" alt="Talep slaytı: 12 ayda üç hedef ve QR kod" width="49%">
</p>

## Hakem görüşü ve yaptıklarımız

9 Aralık 2026'da gelen hakem değerlendirmesi üç güçlü ve üç geliştirilmesi gereken yön belirledi. Her biri için ne yaptığımız:

| Hakem görüşü | Yaptığımız |
|---|---|
| **Güçlü:** fiziksel öznitelik mühendisliği | Katkısını ölçtük [Analiz 11]. Dürüst sonuç: kazancın çoğu sıcaklığın kendisinden; termal gecikme tüm dönemde ~2,4 puan ekliyor. Isı adası ve FAO-56 ulusal modelde yok, değerleri bölgesel ve segment düzeyinde (sulama r = 0,87) [Analiz 10]. |
| **Güçlü:** açık ve tekrarlanabilir kanıt | Güven aralığı ekledik: −%10,1 [−%15,3; −%4,9] [Analiz 12]. |
| **Güçlü:** alım ve abone bildirimi aynı tahminden | API sözleşmesi iki tarafı tek tahminden besliyor [`docs/api`](docs/api). |
| **Geliştirilecek:** ulusal veri ile bölgesel portföy farkı | Ege'nin mevsimsel duyarlılığı Türkiye'den yüksek (+%48'e karşı +%37) [Analiz 13]. Canlı pilottan önce 4 haftalık geriye dönük test, önceden sabitlenmiş protokolle [`pilot-veri-talebi.md`](docs/pilot-veri-talebi.md). |
| **Geliştirilecek:** bildirim etkisi ve bildirim yorgunluğu | Beş randomize saha deneyini taradık. Fark ettik: "tasarruf edin" çağrısı tekrarlandıkça sönüyor, parasal karşılıklı mesaj kalıcı (Ito vd. 2018); bir gün önceki sıcak gün uyarısı ertesi gün tüketimi %3,8 düşürüyor (Brandon vd. 2019). Ekledik: her bildirimde sayısal karşılık (kWh, pilotta şirketin tarifesiyle TL), haftada en fazla 2, aynı dalga için tek bildirim; pilot hedefi risk günlerinde %2–4. Yedi ilke ve kaynakça: [`bildirim-tasarimi.md`](docs/bildirim-tasarimi.md). |
| **Geliştirilecek:** coğrafi uzaklık ve kurumsal entegrasyon | API sözleşmesi ve örnek çıktı hazır; uzaktan entegrasyon, haftalık rapor, pilot başında ve yaz öncesi saha ziyareti [`docs/api`](docs/api). |

## Neden?

| | |
|---|---|
| **Hava, tüketimin en büyük dış etkeni** | İklim değişikliğiyle sıklaşan sıcak hava dalgaları soğutmanın toplam talepteki payını artırıyor ve günlük tüketim rekorlarına yol açıyor ([Ember](https://ember-energy.org/tr/analizler/artan-sogutma-tuketimi-gunes-enerjisi-ve-esneklik-cozumleri-ile-karsilanabilir/rekor-sicakliklar-turkiyenin-elektrik-talebini-tum)). Yanlış tahminin bedeli tedarikçiye dengesizlik maliyeti olarak döner. |
| **Doğru tahminin değeri artıyor** | Mayıs 2026'da üretimde yenilenebilir payı %73'e çıktı ve toptan fiyatlar aylık bazda tüm zamanların en düşük seviyesine indi ([Ember](https://ember-energy.org/tr/analizler/yenilenebilir-enerji-turkiyede-devlet-desteginde-750-milyon-dolar-tasarruf-sagladi/)). Fiyatlar saatten saate bu kadar oynarken tüketimi doğru tahmin etmek, perakendecinin alım maliyetini doğrudan etkiliyor. |
| **Fatura şoku** | 2026'dan itibaren yıllık 4.000 kWh'i aşan mesken aboneleri devlet desteğinden çıkıp maliyet bazlı tarifeye geçti; bu, 43 milyon abonenin yaklaşık %6'sı ([Habertürk](https://www.haberturk.com/ozel-icerikler/guntay-simsek-1019/3859157-elektrikte-cok-tuketenler-icin-maliyet-bazli-fatura-donemi)). EPDK sınırı 2027 için 3.000 kWh'e (aylık ortalama 250 kWh) indirdi; yaklaşık 6,5 milyon mesken abonesi etkilenecek ve 2026 tüketimi de hesaba katılacak ([Bloomberg HT](https://www.bloomberght.com/epdk-son-kaynak-tedarik-tarifesinde-limiti-dusurdu-3792931)). |
| **Müşteri kaybı riski** | Türkiye'de 21 perakende elektrik şirketi var ve tüketici bulunduğu ilden bağımsız olarak istediği şirketle anlaşabiliyor ([Yeni Asır](https://www.yeniasir.com.tr/ekonomi/2026/07/09/elektrikte-serbest-tuketicilige-rekor-ilgi)). İzmir dışındaki dört Ege ilinde (Manisa, Aydın, Denizli, Muğla) ticarethane tüketiminin %57–73'ü zaten serbest tüketicilere ait ([Analiz 3](#ön-analizler)). |

## Bir bakışta

| | |
|---|---|
| Kullanıcı | Perakende elektrik tedarikçisi (enerji alım ve müşteri ilişkileri ekipleri) ve aboneleri |
| Segment | Havaya en duyarlı abone grupları: mesken, ticarethane, tarımsal sulama. Sanayi havaya az duyarlı ([Analiz 3](#ön-analizler)) |
| Bölge | İzmir, Manisa (Gediz Perakende); Aydın, Denizli, Muğla (Aydem Perakende) |
| Veri | Hava: ERA5 ve Open-Meteo · Uydu: MODIS (kentsel ısı adası) · Piyasa: EPİAŞ (tüketim, PTF, SMF) · Pilotta: anonim akıllı sayaç verisi |
| Model | XGBoost + LSTM hibrit, kuantil regresyonla belirsizlik aralığı, segment bazlı |
| Ön test | 2 gün önceki gerçek hava tahminiyle: yaklaşık dengesizlik maliyeti yazın −%13, sıcak hava dalgası günlerinde −%14 |
| Meteorolojik katkı | Termal gecikme, derece-saatler, ısı birikimi, saatlere ölçeklenmiş FAO-56 ET₀ (MODIS ET ile desteklenen), MODIS LST ile kentsel ısı adası düzeltmesi, kıyı–iç kent ayrımı, GES panel sıcaklığı |
| Kanal | Sıfırdan arayüz yok: REST API ile şirketin iç sistemlerine ve mevcut mobil uygulamalarına entegrasyon; SMS yedek kanal |
| İş modeli (varsayım) | Abone sayısına göre fiyatlanan yıllık yazılım lisansı (SaaS); önce Aydem ve Gediz Perakende'de pilot |
| Kaba kazanç tahmini (varsayım) | Dengesizlik maliyeti MWh başına 16,1 TL'den 14,5 TL'ye (2024 fiyatları); İzmir'de serbest tüketici olmayan abonelerin 2025 tüketimiyle (7,9 TWh) yalnız İzmir için yılda ≈13 milyon TL ([Analiz 8](analysis/08_kazanc_tahmini.py)); bu bir üst sınır, çünkü meskenin profille uzlaştırılan hacmini de sayıyor. Aydem + Gediz için 2025 oranıyla aralık: 8,8–29,6 mn TL/yıl ([Analiz 30](docs/pazar-buyuklugu.md)) |

<br>

## Ön analizler

<p align="center">
  <img src="figures/sekil1_on_analizler.png" alt="Üç panel: (a) 22–28 Temmuz 2024 haftasında gerçekleşen tüketim ile meteorolojik girdisiz ve girdili modelin 48 saat önceden tahmini; (b) İzmir 2025 aylık mesken ve ticarethane tüketimi, mesken Ağustos'ta zirve yapıyor; (c) beş şehirde yaz ve kış gece kentsel ısı adası şiddeti" width="100%">
</p>

| # | Analiz ve veri | Bulgu | MetrOtoM'a etkisi |
|---|---|---|---|
| 1 | **Saatlik ön test** — EPİAŞ 2024 Türkiye geneli saatlik tüketim, PTF, SMF; 7 şehrin saatlik hava verisi · [`01`](analysis/01_saatlik_ontest.py) | MAPE %4,66 → %4,41; sıcak hava dalgası günlerinde %4,89 → %4,30. Yaklaşık dengesizlik maliyeti: tüm dönem −%11, yaz −%14, sıcak günler −%22 | Meteorolojik girdiler tahmin motorunun çekirdeği |
| 1b | **Gerçek hava tahminiyle ön test** — aynı veri; test haftalarında her saat için 2 gün önce yapılmış Open-Meteo tahminleri · [`07`](analysis/07_tahminle_ontest.py) | Yaklaşık dengesizlik maliyeti: tüm dönem −%10, yaz −%13,5, sıcak günler −%14. MAPE: yaz %5,38 → %5,12, sıcak günler %4,89 → %4,53. 2 günlük sıcaklık tahmin hatası şehre göre 0,9–1,9°C | Kazanç, sistemin gerçek çalışma koşulunda da büyük ölçüde korunuyor |
| 2 | **Termal gecikme ve ısı birikimi** — aynı veri · [`02`](analysis/02_termal_gecikme.py) | En güçlü ilişki 1–2 saat önceki sıcaklıkla; ısı birikimi etkisi 1–2 gün belirgin, 3–4 günde sönüyor | 2 saatlik gecikme ve çok günlük birikim girdileri |
| 3 | **Segment duyarlılığı** — EPİAŞ il bazlı aylık veri; Manisa, Aydın, Denizli, Muğla; Nisan → Temmuz 2025 · [`03`](analysis/03_segment_duyarlilik.py) | Günlük tüketim: mesken +%30, ticarethane +%75, tarımsal sulama ~6 kat, sanayi +%5 | Mesken, ticarethane ve sulama odaklı segment modelleri |
| 4 | **Aylık hava–tüketim ilişkisi** — İzmir 2025, 12 ay · [`04`](analysis/04_izmir_aylik.py) | Derece-günler ticarethanedeki aylık değişimin %92'sini, meskendekinin %82'sini açıklıyor. Mesken zirvesi en sıcak aydan (Temmuz) bir ay sonra (Ağustos) | Fatura sıcaktan haftalar sonra geliyor: erken uyarı penceresi |
| 5 | **Kentsel ısı adası** — MODIS 1 km yüzey sıcaklığı, 5 şehir, 2024–2025 · [`05`](analysis/05_kentsel_isi_adasi.py), [`gee`](gee/kentsel_isi_adasi.js) | Gece kent–kırsal farkı İzmir'de yazın 1,7°C. Izgara hava verisi İzmir'de yaz gecesi soğutma ihtiyacını yaklaşık %38 düşük gösteriyor | Abone konumuna göre ısı adası düzeltme katsayısı |
| 6 | **Denizellik** — MODIS, kıyı ve iç kentler · [`05`](analysis/05_kentsel_isi_adasi.py) | İç kentlerde ısı adası yazın en güçlü; kıyıdaki Bodrum'da yazın en zayıf (0,7°C), kışın en güçlü (1,1°C) | Kıyı ve iç kentler için ayrı mevsimsel katsayı |
| 10 | **Sulama ve ET₀** — EPİAŞ il bazlı tarımsal sulama (İzmir 2025 aylık, Manisa Nisan/Temmuz), Open-Meteo 2025, FAO-56 Penman-Monteith · [`sulama`](canli/sulama.py) | İzmir'de aylık sulama elektriği ile ET₀ arasında r = 0,87. Temmuz'da Manisa elektriğinin %27,8'i sulama; günlük sulama tüketimi Nisan → Temmuz 8,5 kat | Sulama yükü hava tahmininden 48 saat önceden hesaplanabilir |
| 11 | **Öznitelik katkısı** — Analiz 7 protokolü, öznitelik grupları kademeli eklenir · [`11`](analysis/11_oznitelik_katkisi.py) | Kazancın çoğu sıcaklığın kendisinden (−%8,2); termal gecikme ve ısı birikimi tüm dönemde ~2,4 puan ekliyor. Sıcak günlerde sade model (sıcaklık + konfor) −%22,7, tam model −%14,3 | Model sadeleştirmesi, geriye dönük testte önceden belirlenmiş protokolle |
| 12 | **Güven aralığı** — günlük blok bootstrap, 2.000 tekrar · [`12`](analysis/12_guven_araligi.py) | Mart–Aralık −%10,1, %95 GA [−%15,3; −%4,9]; sıcak günler −%14,3 [−%24,7; −%1,6], 25 gün | Kazanç şans eseri değil; sıcak gün tahmini geniş aralıklı |
| 13 | **Bölgesel duyarlılık** — EPİAŞ il bazlı aylık (2025) ve Türkiye saatlik (2024) · [`13`](analysis/13_bolgesel_duyarlilik.py) | Nisan → Temmuz günlük tüketim: Türkiye +%37, Ege'nin 5 ili +%48 (Manisa +%68, Muğla +%65); İzmir'de Ağustos Nisan'ın 1,54 katı, Türkiye'de 1,36 | Ege'de hava etkisi daha güçlü; kazanç pilotta segment bazında ölçülecek |
| 14 | **Canlı modelin tahmin aralığı** — bir ayı dışarıda bırak (±7 gün tampon), test 2 gün önceki gerçek tahminle · [`aralik`](canli/aralik.py) | Canlı model MAPE %4,55; %80 hedefli bant çapraz doğrulamada gerçek tüketimin ortalama %82'sini kapsadı. Bayram ayları zayıf (Nisan %58, Haziran %46) | Sitedeki turuncu bant; bayramlar için ayrı düzeltme gerekli |
| 15 | **Panel üretimi** — sitedeki basit model, pvlib fizik zinciriyle (Erbs, Hay-Davies, SAPM, PVWatts) karşılaştırılır · [`gunes`](canli/gunes.py) | Yıllık 1.562 kWh/kWp (pvlib 1.570; Manisa için yayımlanan ~1.550). Günlük ortalama fark %6,1; en verimli 4 saatin örtüşmesi %95. Open-Meteo ışınımı, MGM güneşlenmesinden Ångström ile hesaplanandan %17 yüksek (genel Ångström katsayıları belirsiz) | GES'li abone için panel üretimi ve pompa saati |
| 16 | **Denenip eklenmeyenler ve çapraz kontrol** — Open-Meteo Archive (ERA5-Land) ve Ensemble API · [`16`](results/16_dis_veri_dogrulama.json) | ET₀ hesabımız Open-Meteo'nun kendi FAO ET₀'ıyla r = 1,00; Mayıs–Ağustos'ta fark %2'nin altında. Toprak nemi sulama elektriğini açıklamaya bir şey katmadı (LOO R² 0,646 → 0,599–0,646). Ham topluluk tahmininin 2. gün yayılımı (~0,5°C) gerçek tahmin hatasının (~1,2–1,5°C) yarısı | Toprak nemi ve ham topluluk aralığı siteye eklenmedi; kanıt yok ya da aralık fazla kesin |
| 17 | **Fatura itirazları ve şikâyetler** — Gediz ve Aydem Perakende'nin kamuya açık ticari kalite (12-B) ve şikâyet özet raporları, toplulaştırılmış · [`17`](analysis/17_fatura_itiraz.py), [`data/gediz`](data/gediz), [`data/aydem`](data/aydem) | **Gediz:** itirazlar 2024 ve 2025'te Ağustos'ta zirve (2025: Haziran'ın 2,3 katı); 2025'te aylık itiraz ile İzmir mesken tüketimi r = 0,91; 2024 Ocak–Eylül'de itiraz ile bir önceki ayın sıcaklığı r = 0,83. **Aydem:** 2025 tepe ayı da Ağustos (Haziran'ın 1,8 katı); 2024'te en yüksek üç ay Haziran–Ağustos. Fatura tutarı şikâyeti Ağustos 2025'te 1.000 tüketicide Gediz'de 5,9, Aydem'de 4,2 (yıl medyanları ~1,4 ve ~1,2). Aydem'de 2025 aylık itiraz ile Aydın+Denizli+Muğla mesken tüketimi r = 0,89 (Gediz'de İzmir+Manisa ile 0,92). Aydem'de sıcaklıkla doğrudan korelasyon zayıf (r = 0,27), çünkü Ocak'ta da tüketim ve itiraz yüksek: belirleyici olan sıcaklık değil, faturadaki tüketim | H3 iki şirkette de destekleniyor: fatura şikâyeti en sıcak aydan sonra geliyor. Pilot için hazır, kamuya açık başlangıç çizgisi |
| 18 | **Beş ilde segment bazında hava duyarlılığı** — EPİAŞ il bazlı aylık tüketim (2023–Ekim 2026) ve Open-Meteo aylık hava; 2023–2025'te kurulup 2026'nın 10 ayında hiç görülmeden test · [`18`](analysis/18_il_segment_hava.py), [`data/epias_il`](data/epias_il) | Havayla açıklanan pay (log R²) mesken 0,74–0,80, ticarethane 0,53–0,91, sulama 0,82–0,95. 100 soğutma derece-günü mesken tüketimini %10 (Denizli) ile %28 (Muğla) artırıyor; Muğla ticarethanesi %34 (turizm). Sulama yıl içinde 3 (Muğla) ile 12 kat (Denizli, Manisa) arasında oynuyor. **Olumsuz bulgu:** aylık il toplamında 'geçen yılın aynı ayı' tahmini çok güçlü; hava eklemek 15 il-segmentin yalnız 5'inde onu geçiyor (medyan MAPE 7,1'e karşı 8,0) | Bölge haritası: hangi il ve segmentin sıcağa en duyarlı olduğu belli. Aylık toplamı tahmin etmek değerimiz değil; değerimiz sıcak dalgasını gün ve saat düzeyinde önceden görmek. Bunu kanıtlamak için pilotta saatlik sayaç verisi gerekiyor |
| 19 | **Resmî profil katsayıları havayı taşıyor mu?** — GDZ ve ADM'nin 2025 saatlik profil katsayıları (EPİAŞ), mesken, ticarethane, tarımsal sulama; günlük sıcaklıkla karşılaştırma · [`19`](analysis/19_profil_katsayilari.py) | Haftanın günü etkisi arındırılınca günlük katsayı ile sıcaklık korelasyonu 0,00–0,09: katsayılar gerçekleşmiş tüketim değil, şablon. TEİAŞ'ın bölgesel saatlik yükü herkese açık değil | Profil katsayılarıyla sentetik saatlik portföy kurup modeli onda test etmedik: döngüsel olurdu. Profilli abonede saatlik sapma dengesizliğe doğrudan yansımıyor; saatlik kazanç iddiamız saatlik ölçülen abonelere ait. Pilotta ilk soru: portföyün ne kadarı saatlik uzlaştırılıyor? |
| 20 | **Çift kullanım haritası** — görevli portföyün (Aydem + Gediz) segment yapısı, EPİAŞ 2025 tüketici türü kırılımı; EPDK akıllı sayaç takvimi · [`20`](analysis/20_cift_kullanim_haritasi.py) | Görevli portföy 16,7 TWh: mesken %66, ticarethane %20, tarımsal sulama %9 (Temmuz–Ağustos'ta %16). Sanayinin %96'sı, ticarethanenin %65'i zaten serbest piyasada. 10 MWh üzeri sayaçlar 2028'e kadar saatlik okunur hale geliyor; mesken (~5 MWh/yıl) profilde kalıyor | Meskende değer abone tarafında ve aylık hacimde; iki tarafın birlikte güçlü olduğu yer sulama ve saatlik ölçülen ticarethane (yazın portföyün ~%35'i). Çift kullanım bu segmentlerle başlar |
| 21 | **Bildirimi hangi güne ve saate harcamalı?** — haftada 2 bildirim kuralıyla 2024 yazı simülasyonu (Analiz 7 çıktısı, PTF, SMF); sıcaklığa, fiyata ve rastgele seçim; 13–18 ve 18–22 pencereleri; açık ve kapalı döngü · [`21`](analysis/21_bildirim_zamanlamasi.py), [`dongu`](canli/dongu.py) | Yazın 13–18 güneş yüzünden ucuz (sıcak günlerde PTF ay ortalamasının 200–1.000 TL/MWh altında). 13–18 uyarısı azalan MWh başına ~220 TL kaybettiriyor; 18–22 ~420 TL kazandırıyor. Günü fiyata göre seçmek sıcaklığa göre seçmekten %18 daha değerli; sıcaklığa göre seçim rastgeleden iyi değil. Kapalı döngünün dengesizliğe etkisi bugünkü erişimde (%0,5) gürültü düzeyinde | Uyarı penceresi 18–22'ye alındı: üç zamanlı tarifenin puantıyla örtüşüyor, abone ve perakendeci aynı yönde kazanıyor. Literatür etkisi 13–18 için; 18–22 tepkisi pilotta ölçülecek |
| 22 | **Abone tarafı perakendeciye ne kazandırır?** — Gediz ve Aydem 2025 itiraz ve başvuru sayıları; yüksek fatura uyarılarının çağrıya etkisi (literatür); 2027 mesken sınırı · [`22`](analysis/22_abone_tarafi_perakendeci_degeri.py) | 2025'te iki şirkette 17.818 fatura itirazı; ~%15'i Haziran–Eylül fazlası. Uyarılar yüksek fatura çağrılarını kontrol gruplu çalışmada %15, vaka çalışmalarında %19–38 azaltmış. %20 erişimle yılda ~530–780 itiraz önlenir; çağrı maliyeti olarak on binlerce TL | Çağrı tasarrufu küçük, abartmıyoruz. Abone tarafının perakendeciye asıl değeri yaz itirazı zirvesi (ticari kalite) ve 2027'de tedarikçi seçebilecek yüksek tüketimli aboneyi elde tutmak; ikisi pilotta ölçülecek |
| 23 | **Katılım duyarlılığı** — abonelerin %1, %3, %6'sı bildirime uyarsa (uyan abonede %5–8 tepki); her senaryo bildirimsiz duruma göre; 18–22, 37 bildirim günü (Analiz 21), EPİAŞ mesken hacmi, EPDK 2026 tarifesi · [`23`](analysis/23_katilim_duyarlilik.py), [grafik](figures/sunum/katilim_duyarlilik.png), [literatür](docs/katilim-literatur.md) | %3 katılımda yazın 348–556 MWh daha az tüketim, abonelerin faturasında yılda 1,1–2,2 mn TL (orta ~1,7), 80–118 önlenen itiraz; %1'de 0,4–0,7 mn TL, %6'da 2,3–4,4 mn TL. Perakendeciye doğrudan fiyat değeri en fazla ~14 bin TL; pik düşüşü birkaç MW | Düşük katılımda bile ölçülebilir kazanç abonede; perakendeci tarafında küçük. Şebeke etkisi iddia etmiyoruz. Literatür kalibrasyonu (erişim × bildirim-alan-herkes etkisi): %20 erişim × %3,8'de 5,7–6,9 mn TL; sunumdaki senaryo bilerek ihtiyatlı. Asıl belirsizlik erişim. Refah ayrımı: faturadaki tasarrufun bir kısmı transfer; kaynak tasarrufu (18–22 PTF 2.899 TL/MWh) %3 katılımda 1,0–1,6 mn TL |
| 24 | **Dinamik bildirim bütçesi** — risk tetikli, 48 saat kuralı, 3 sessiz uyarıda soğuma (`canli/bildirim_butcesi.py`); kural yok / sabit kota (haftada 2) / dinamik; gerçek 2024 yazı (Analiz 7 hava etkisi ve PTF) ve 2025 + iki sıcak dalga stres testi; 1.000 sentetik abone (%95 standart, %5 OSOS; %15 SKTT sınırında) · [`24`](analysis/24_bildirim_butcesi.py) | Dinamik bütçe bildirimleri %69–72 azaltıyor, uyan abonelerin hedeflendiği sıcak blokların %99–100'ünü yakalıyor; sabit kota gerçek 2024'te %91. Etkileşim %10 iken abonelerin ~%96'sı soğumaya giriyor. SKTT: %70 eşik aşacak aboneleri yaz içinde yakalayamıyor; %50 eşik hepsini yakalıyor (2024: yaz sonuna 72 gün kala, 0 yanlış alarm) | Sabit kota yerine dinamik bütçe; SKTT eşiği %50. Bedeli: dalga haftasında 3–4 sıcak uyarısı. Aboneler ve etkileşim sentetik: kuralların davranışını karşılaştırır, saha etkisini değil |
| 25 | **Muğla'da hava noktası yerleşimi** — tek nokta (Bodrum) yerine Bodrum, Marmaris, Fethiye, Milas, Muğla merkez ve ortalamaları; log(tüketim) ~ HDD + CDD + eğilim, 2023–2025 eğitim, 2026 test · [`25`](analysis/25_hava_noktasi_yerlesimi.py), [veri](data/hava/mugla_noktalari_2023_2026.csv) | Beş nokta ortalaması ticarethane test hatasını %7,7 → %6,4 (kıyı ortalaması %6,3), meskende %10,6 → %9,9 indiriyor | Muğla için varsayılan beş nokta ortalaması. 10 test ayı kısa; diğer illerde de denenecek |
| 26 | **Derece-saat eşiği ve ısı birikimi** — tüm 2024 için iki eşikli kırılma noktası regresyonu (soğutma: hissedilen, ısıtma: kuru sıcaklık); Analiz 7 ön testinde sabit eşikler 20/22/24/26, haftalık sızıntısız eşik seçimi, 1–2 saat gecikme + 24/48/72 saatlik toplam + art arda sıcak gün (MGM: en yüksek ≥ 30°C) · [`26`](analysis/26_esik_ve_isi_birikimi.py), [`26b`](analysis/26b_esik_kirilma_noktasi.py) | Kırılma: soğutma 19°C, ısıtma 18°C (R² 0,83). Ön test hatası eşiğe duyarsız (%4,42–4,48); sıcak dalga günlerinde 24°C en iyi (%4,30, dengesizlik −%4,7, tek yıl). Geniş ısı birikimi kazanç getirmiyor (%4,47). Yalnız yazla korelasyon eşiği hep aşağı itiyor (18°C sınırı) | Eşik 22°C kalıyor; seçim gerekçesi kırılma noktası ve duyarsızlık testi. Ek birikim öznitelikleri modele alınmadı |
| 27 | **İki yıllık ön test (2024 + 2025)** — Analiz 7 protokolü 2025 sonuna uzatıldı: EPİAŞ 2025 saatlik tüketim, PTF, SMF; Open-Meteo 2025 "2 gün önceki" tahminleri; 2025 resmî tatilleri · [`27`](analysis/27_iki_yil_ontest.py) | 2024 Analiz 7'yi birebir tekrarlıyor (dengesizlik −%10,1, yaz −%13,5, sıcak günler −%14,3). 2025'te gerçek tahminle MAPE %3,09 → %2,82; dengesizlik tüm yıl −%13,7, yaz −%21,9, yazın en sıcak %20 günü −%30,9 | Kazanç ikinci yılda da var ve daha büyük; modelin gördüğü ikinci yaz. Türkiye geneli, yaklaşık maliyet formülü; bölgesel saatlik doğrulama pilotta |
| 28 | **Fiyat tavanı** — Analiz 27 tahminleri; PTF ve SMF tavanı (verideki dönemsel en yüksek: 2.700, 3.000, 3.400 TL/MWh); kazancın tavandaki saatlerden payı; tavan %10–30 düşürülürse · [`28`](analysis/28_fiyat_tavani.py) | Saatlerin 2024'te %15'inde, 2025'te %32'sinde PTF ya da SMF tavanda; ama kazancın 2024'te yalnız %9'u bu saatlerden, 2025'te katkısı yok. Tavanda iki fiyat birleşince açığın birim maliyeti yarıya iniyor (2025: 250 ve 498 TL/MWh). Tavan %30 düşse kazanç bugünkünün %70–83'ü, oransal azalma korunuyor | Kazanç tavana bağlı değil; tavan yükselirse küçülmesi beklenmez. Abonenin tavandaki akşamda azalttığı tüketimin değeri dengesizlik cezasında değil, alım fiyatında |
| 29 | **Aylık toplamdan saatlik profil (bölgesel yöntemin sınaması)** — ulusal 2025 saatlik tüketimi yalnız aylık toplamından geri kurmak; şekil modeli 2024 ile eğitildi; düz, takvim şablonu, takvim + hava · [`29`](analysis/29_saatlik_ayristirma.py) | Yazın saatlik hata: düz %13,4, takvim %3,5, takvim + hava %3,3; sıcak günlerde takvim %3,4, havayla %2,6 (göreli −%25); yaz akşamı 18–22 toplamında %3,0 → %2,8 | Aylık toplam + saatlik hava saatlik şekli %3 civarı hatayla kuruyor; hava en çok sıcak günlerde katkı veriyor. Bölgesel şeklin doğruluğunu göstermez (bölgenin sanayi, sulama, turizm karışımı farklı); bölge verisi gelmezse yedek yol bu, doğrulama pilotta |
| 30 | **Pazar büyüklüğü, iki yönden** — aşağıdan yukarı: 4,73 mn abone × 1 TL/yıl lisans; yukarıdan aşağı: görevli portföy 16,7 TWh (Analiz 20) × MWh başına tahmin kazancı (Analiz 27) · [`30`](analysis/30_pazar_capraz_kontrol.py), [belge](docs/pazar-buyuklugu.md) | MWh başına kazanç 1,77 TL (2025). Aydem + Gediz için değer: bütün portföy kazanırsa 29,6, yalnız saatlik uzlaştırılabilecek hacim kazanırsa en fazla 8,8 mn TL/yıl. Lisans geliri bunların %16'sı ve %54'ü | İki yol ancak profilli meskende de değer varsa tutuyor (aylık hacim, itiraz, elde tutma). Sunumdaki "İzmir ≈13 mn TL" üst sınır; fiyat pilotta saatlik hacim payıyla kesinleşir |

Bütün sayılar [`results/`](results) klasöründeki JSON ve CSV dosyalarından gelir.

**Dürüst okuma:**
- Gerçekleşen hava yerine **2 gün önceki gerçek tahminler** kullanılınca kazancın büyük kısmı korunuyor: yazın neredeyse hiç değişmiyor (maliyet −%13,2'ye karşı −%13,5), sıcak günlerde −%20'den −%14'e iniyor. Sıcak günler tahminin en zor olduğu günler.
- Meteorolojik girdili model 45 haftanın 24'ünde daha iyi (gerçek tahminle 23'ünde). Kazanç her hafta değil, **sıcak dönemlerde** ortaya çıkıyor; MetrOtoM'un değeri de tam bu dönemlerde.
- Mesken tüketiminin Ağustos'ta zirve yapmasını **ısı adası açıklamıyor**: Temmuz her sıcaklık göstergesinde daha sıcak, İzmir'de ısı adasının Temmuz–Ağustos farkı 0,2°C'nin altında. Aynı şehirdeki ticarethanede bu kayma yok. En olası açıklama **sayaç okuma dönemi**; bu, faturanın sıcak dönemden haftalar sonra geldiğini, yani uyarı için zaman olduğunu gösteriyor. Doğrulanması için günlük veya saatlik bölge verisi gerekiyor.
- Kentsel ısı adasının asıl etkisi zamanda değil **mekânda**: aynı hava tahmininde kent merkezindeki aboneye kırsaldakinden daha yüksek tüketim tahmini yapılmalı. İl bazlı aylık tüketime eklendiğinde açıklama gücünü artırmadı (düzeltilmiş R² 0,51 → 0,46).

---

## Nasıl çalışır?

Kim, hangi anda, nasıl kullanır? → [Kullanım senaryoları](docs/kullanim-senaryolari.md) (senaryo 0: aynı sıcak gün iki taraftan)

Hangi varsayımlar tutmalı, tutmazsa ne yaparız? → [Varsayım kaydı](docs/varsayim-kaydi.md)

Kime hangi acıyı gideriyoruz? → [Değer önerisi kanvası](docs/deger-onerisi-kanvasi.md) (portföy ekibi, müşteri ilişkileri, abone)

Bunu müşteriyle nasıl sınayacağız? → [Müşteri görüşmesi şablonu](docs/musteri-gorusmesi-sablonu.md)

Ne kadar olgunuz? → [İnovasyon hazırlık seviyeleri](docs/inovasyon-hazirlik-seviyeleri.md) (KTH: teknoloji 4, müşteri 2, iş modeli 4 kâğıt üzerinde, fikri mülkiyet 2, ekip 4, finansman 2)

```mermaid
flowchart LR
    A["Hava tahmini<br>Open-Meteo · ERA5"] --> D["Meteorolojik öznitelikler<br>derece-saat · termal gecikme<br>ısı birikimi · ET₀"]
    B["Uydu yüzey sıcaklığı<br>MODIS"] --> E["Kentsel ısı adası<br>ve kıyı düzeltmesi"]
    C["Tüketim ve fiyat<br>EPİAŞ · akıllı sayaç"] --> F["Hibrit model<br>XGBoost + LSTM<br>kuantil regresyon"]
    D --> F
    E --> F
    F --> G["48 saatlik olasılıksal<br>portföy tahmini"]
    G --> J["REST API"]
    J --> H["Şirketin iç sistemleri<br>dengesizlik riski · TL etkisi<br>müşteri kaybı listesi"]
    J --> I["Mevcut mobil uygulama<br>fatura tahmini · tarifeye göre öneri<br>SMS yedek kanal"]
    I -->|"tüketim değişimi"| F
```

1. **Veri katmanı.** Geçmiş hava için ERA5, 48 saatlik tahmin için Open-Meteo; 2 m sıcaklık, bağıl nem, rüzgâr, bulutluluk, güneş radyasyonu ve yağış. Tüketim ve piyasa tarafında EPİAŞ'ın tüketim, PTF ve SMF verileri. Pilotta Aydem ve Gediz Perakende'nin anonimleştirilmiş akıllı sayaç verisi.
2. **Meteorolojik öznitelikler.** Meteoroloji mühendislerimiz hissedilen sıcaklık, soğutma ve ısıtma derece-saatleri, sıcaklık gecikmesi (ön testte 1–2 saat) ve ısı birikimi değişkenlerini oluşturur. MODIS uydu verilerinden elde edilen yüzey sıcaklığı (LST) ve arazi örtüsü analizleriyle kentsel ısı adası etkisi mekânsal ve dönemsel düzeltme katsayıları olarak eklenir; kıyı ve iç kesim farkları denizellik değişkeniyle yansıtılır. Tarımsal sulama talebi FAO-56 Penman-Monteith ET₀ ile hesaplanır: günlük değerler saatlik güneş radyasyonu ve sıcaklık eğrileriyle saatlere ölçeklendirilir ve MODIS ET verileriyle desteklenir. Çatı GES üretimi için güneş radyasyonu ve panel sıcaklığı, takvim etkileri (tatil, hafta sonu, Ramazan, turizm sezonu) ile birlikte modele girer.
3. **Model.** XGBoost doğrusal olmayan ve ani hava etkilerini, LSTM zamana bağlı örüntüleri ve ısı birikimini öğrenir. Kuantil regresyonla %10–%90 belirsizlik aralığı üretilir. Modeller segment bazında eğitilir.
4. **Karar katmanı.** Sıfırdan bir arayüz geliştirmiyoruz: tahminler ve bildirimler REST API üzerinden şirketin mevcut iç sistemlerine ve Aydem/Gediz Perakende'nin App Store, Google Play ve AppGallery'de yayında olan mobil uygulamalarına aktarılır. Nihai alım kararı insan onayıyla verilir. Abone önerisi tarifeye göre değişir, çünkü saatin faturaya etkisi tarifeye bağlı:

   | Abone | Öneri | Neden |
   |---|---|---|
   | Tek zamanlı mesken (çoğunluk) | Tüketimi **azaltma** önerileri ve yıllık sınıra (2027'de 3.000 kWh) yaklaşma uyarısı | Tek zamanlı tarifede birim fiyat her saatte aynı; saat kaydırmak faturayı değiştirmez |
   | Üç zamanlı mesken | Puanttan (17–22) geceye (22–06) kaydırma | En pahalı dilim puant, en ucuz dilim gece |
   | GES'li ticarethane ve tarımsal sulama | Klima ve pompa kullanımını mümkün olduğunca güneşli saatlere alma | Bu gruplarda lisanssız üretim saatlik mahsuplaşmaya tabi; meskende aylık mahsuplaşma korunuyor ([Para Dergi](https://paradergi.com.tr/sektorler/2026/07/01/lisanssiz-geste-saatlik-mahsuplasma-donemi)) |
   | Herkes | Tüketim profiline göre uygun tarife önerisi | Örneğin gece tüketimi yüksek bir eve üç zamanlı tarife |

   Tek zamanlı abonenin saati kaydırmak için kendi faturasında bir nedeni yok, ama perakendecinin var (alım ve dengesizlik maliyeti). Bu kazanç kampanya veya puanla aboneyle paylaşılabilir.
5. **Geri besleme.** Bildirimden sonra tüketimdeki değişim modele geri beslenir; sistem hangi abonenin hangi öneriye yanıt verdiğini öğrenir.

---

## Varsayımlar ve sınırlar

- Analiz 1'de hava girdisi olarak **gerçekleşen** değerler kullanıldı; Analiz 1b bunu 2 gün önceki gerçek model tahminleriyle tekrarlıyor. 1b'de hissedilen sıcaklık iki veri setinde de aynı formülle (BoM) hesaplandığından sayılar Analiz 1'den biraz farklı.
- Saatlik tüketim **Türkiye geneli**dir. Bölge bazlı saatlik veri açık değil; il bazlı veri yalnızca **aylık**.
- Dengesizlik maliyeti PTF ve SMF ile %3 marjlı basitleştirilmiş bir kuralla **yaklaşık** hesaplandı. TL değerleri tüm Türkiye tüketimini tek bir portföy varsayar; **oran** olarak yorumlanmalı.
- Aylık analizler 12 gözleme dayanır.
- MODIS **yüzey** sıcaklığını ölçer; gece hava sıcaklığına yakındır ama aynı değildir. Yalnız bulutsuz günleri ve sabit geçiş saatlerini (≈10:30 ve ≈22:30) görür. %38'lik rakam bu yaklaşıma dayanır.
- Abone davranışının bildirimlere ne kadar yanıt vereceği (H3: sıcak dönemde tüketimin azalması, üç zamanlı tarifede puanttan geceye kayma) henüz sınanmadı; pilot aşamada sınırlı bir abone grubunda ölçülecek.
- Tam projede doğrulama Aydem/Gediz'in bölge bazlı saatlik verisiyle tekrarlanacak.

---

## Doğrulama testleri

Sitede gösterilen hesapların her biri bir testle doğrulanır; testler herkes tarafından tekrar çalıştırılabilir:

```bash
python tests/test_et0.py     # ET₀ (Python): FAO-56 Örnek 18, Uccle 6 Temmuz → 3,88 mm/gün (FAO-56: 3,9); Ra, Rso, Rnl, Rn birebir
node tests/test_et0.mjs      # Sitedeki JavaScript ET₀: aynı örnek, aynı sonuç
node tests/test_panel.mjs    # Sitedeki panel modeli = Python modeli; pvlib referansıyla karşılaştırma
python canli/aralik.py       # Tahmin aralığının çapraz kapsama testi (Analiz 14)
python tests/test_bildirim_butcesi.py  # Bildirim bütçesi: 48 saat, soğuma, yeni ayda sıfırlama, SKTT eşiği
python tests/test_olay_kalite.py  # Olay kalitesi: açılmadan yaptım, <2 sn, sıra dışı, yoğun akış, OSOS çelişkisi
python tests/test_dongu.py   # Kapalı döngü: bildirim etkisi yalnız uyarı günü 13–18'de düşülür; geri tepmede enerji korunur
python canli/gunes.py        # Panel modeli ve ışınım girdisi doğrulaması (Analiz 15)
```

Canlı modelin ağaçları tarayıcıda Python'la aynı sonucu verir (40.752,47 / 40.752,48 MWh, örnek saat).

## Çalıştırma

Python 3.13 ile test edildi.

```bash
git clone https://github.com/sayko89/MetrOtoM.git
cd MetrOtoM
python -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

cd analysis
python 01_saatlik_ontest.py        # saatlik ön test, ~3 dk
python 02_termal_gecikme.py        # 01'in çıktısını kullanır
python 03_segment_duyarlilik.py
python 04_izmir_aylik.py
python 05_kentsel_isi_adasi.py
python 06_sekil.py                 # Şekil 1, 01 ve 04'ün çıktısını kullanır
python 07_tahminle_ontest.py       # 2 gün önceki gerçek tahminlerle ön test, ~5 dk
python 08_kazanc_tahmini.py        # kaba kazanç tahmini, 07'nin çıktısını kullanır
python 09_simulasyon.py            # sunum simülasyonları: sıcak hafta ve 3.000 kWh (figures/sunum/)
cd ..
python canli/egit.py               # canlı demo modeli → docs/canli/model.json (~5 sn)
python canli/sulama.py             # sulama–ET₀ ilişkisi → results/10_sulama_et0.json
python canli/aralik.py              # canlı modelin %80 tahmin aralığı → results/14_tahmin_araligi.json
python canli/gunes.py               # panel üretimi doğrulaması (pvlib gerekir) → results/15_gunes_dogrulama.json
cd analysis
python 11_oznitelik_katkisi.py     # öznitelik grubu katkısı, ~7 dk
python 12_guven_araligi.py         # bootstrap güven aralığı, 11'in çıktısını kullanır
python 13_bolgesel_duyarlilik.py   # Ege ile Türkiye mevsimsel duyarlılık
```

MODIS verisini yeniden üretmek için [`gee/kentsel_isi_adasi.js`](gee/kentsel_isi_adasi.js) dosyasını [Google Earth Engine Code Editor](https://code.earthengine.google.com)'a yapıştırıp **Run**'a basın; **Tasks** sekmesinden `metrotom_isi_adasi` işini başlatın, CSV Google Drive'a iner.

## Repo yapısı

| Dosya | Amaç |
|---|---|
| [`analysis/ortak.py`](analysis/ortak.py) | Veri yükleme yardımcıları |
| [`analysis/01_saatlik_ontest.py`](analysis/01_saatlik_ontest.py) | Haftalık genişleyen pencereyle XGBoost; 48 saat önceden tahmin, dengesizlik maliyeti |
| [`analysis/02_termal_gecikme.py`](analysis/02_termal_gecikme.py) | Saat ve gün ölçeğinde gecikme ve ısı birikimi |
| [`analysis/03_segment_duyarlilik.py`](analysis/03_segment_duyarlilik.py) | Ege'nin 4 ili, Nisan → Temmuz 2025, segment ve serbest tüketici payı |
| [`analysis/04_izmir_aylik.py`](analysis/04_izmir_aylik.py) | İzmir 2025 aylık hava–tüketim regresyonu, Temmuz–Ağustos göstergeleri |
| [`analysis/05_kentsel_isi_adasi.py`](analysis/05_kentsel_isi_adasi.py) | Kentsel ısı adası, denizellik, ızgara verisi düzeltmesi |
| [`analysis/06_sekil.py`](analysis/06_sekil.py) | Şekil 1 |
| [`analysis/07_tahminle_ontest.py`](analysis/07_tahminle_ontest.py) | Eğitim gerçekleşen havayla, test 2 gün önceki gerçek tahminlerle |
| [`analysis/08_kazanc_tahmini.py`](analysis/08_kazanc_tahmini.py) | MWh başına dengesizlik tasarrufu × İzmir portföyü: kaba yıllık kazanç tahmini |
| [`analysis/11_oznitelik_katkisi.py`](analysis/11_oznitelik_katkisi.py), [`12`](analysis/12_guven_araligi.py), [`13`](analysis/13_bolgesel_duyarlilik.py) | Hakem görüşüne cevap: öznitelik katkısı, güven aralığı, bölgesel duyarlılık |
| [`analysis/09_simulasyon.py`](analysis/09_simulasyon.py) | Sunum simülasyonları: 15–21 Temmuz 2024 sıcak hafta (maliyet −%35, tek hafta) ve varsayımsal hanelerle 3.000 kWh sınırı |
| [`canli/egit.py`](canli/egit.py) | Canlı demo modeli: takvim + hava öznitelikli XGBoost, ağaçları tarayıcı için JSON'a aktarır |
| [`canli/sulama.py`](canli/sulama.py) | FAO-56 ET₀ ile sulama elektriği ilişkisi (Analiz 10) |
| [`canli/aralik.py`](canli/aralik.py), [`canli/gunes.py`](canli/gunes.py) | Canlı tahmin aralığı (Analiz 14), panel üretimi doğrulaması (Analiz 15) |
| [`canli/bildirim_butcesi.py`](canli/bildirim_butcesi.py) | Dinamik bildirim bütçesi motoru (`NotificationBudgetEngine`): risk tetikleme, 48 saat kuralı, soğuma, SKTT eşiği |
| [`canli/olay_kalite.py`](canli/olay_kalite.py) | Bildirim olay akışında kalite kontrolü: açılmadan "yaptım", 2 saniyeden kısa tepki, sıra dışı olay, yoğun akış, OSOS çelişkisi; bayraklı olaylar katılım ve soğuma hesabından dışlanır |
| [`canli/dongu.py`](canli/dongu.py) | Kapalı döngü: aboneye giden bildirimin beklenen etkisini perakendecinin tahmininden düşer; pilotta ölçülen tepkiyle katsayıyı günceller |
| [`tests/`](tests) | Doğrulama testleri: FAO-56 örneği, site ile Python modelinin eşitliği |
| [`docs/index.html`](docs/index.html) | Canlı demo sitesi (GitHub Pages): perakende, abone ve yatırımcı ekranları |
| [`docs/MetrOtoM-sunum.pdf`](docs/MetrOtoM-sunum.pdf) | Kamp sunumu, 13 slayt |
| [`gee/kentsel_isi_adasi.js`](gee/kentsel_isi_adasi.js) | Google Earth Engine: MODIS ile kent ve kırsal gece/gündüz yüzey sıcaklığı |
| [`data/`](data) | EPİAŞ, Open-Meteo (gerçekleşen ve 2 gün önceki tahmin) ve MODIS verileri |
| [`results/`](results) | Analiz çıktıları (JSON, CSV) |
| [`figures/`](figures) | Grafikler; `figures/sunum/` sunuma doğrudan konabilecek görseller (ör. `katilim_duyarlilik.png`, Analiz 23) |
| [`docs/kullanim-senaryolari.md`](docs/kullanim-senaryolari.md) | Altı kullanım senaryosu ve senaryo 0 (çift kullanım, 25–26 Temmuz 2025): kim, hangi anda, ne yapar, hangi göstergeyle ölçülür |
| [`docs/deger-onerisi-kanvasi.md`](docs/deger-onerisi-kanvasi.md) | Değer önerisi kanvası, üç profil: her acı giderici tek acıya eşli, dayanak ve varsayım işaretli; abone tarafının değerinin fiyatta değil itiraz ve elde tutmada olduğu |
| [`docs/musteri-gorusmesi-sablonu.md`](docs/musteri-gorusmesi-sablonu.md) | Müşteri görüşmesi şablonu: portföy ekibi, müşteri ilişkileri, abone; son soru "Siz bize nasıl katkı sağlarsınız?" ve beş bağlılık düzeyi; not formu |
| [`docs/inovasyon-hazirlik-seviyeleri.md`](docs/inovasyon-hazirlik-seviyeleri.md) | KTH inovasyon hazırlık seviyeleri, altı boyut, kanıt ve bir üst seviye için iş; açık çekirdek: neyi açık tutuyoruz, neyi koruyacağız |
| [`docs/varsayim-kaydi.md`](docs/varsayim-kaydi.md) | Varsayım kaydı: kanıt, pilotta sınama, geçme eşiği, tutmazsa ne yaparız; en riskli üç varsayım |
| [`docs/pilot-veri-talebi.md`](docs/pilot-veri-talebi.md) | Pilot için Aydem ve Gediz'den istenecek veriler, önce 4 haftalık geriye dönük test protokolü, mentörlere sorular |
| [`docs/bildirim-tasarimi.md`](docs/bildirim-tasarimi.md) | Abone bildirimi: literatür, bildirim yorgunluğuna karşı altı ilke, kontrol gruplu ölçüm |
| [`docs/api/`](docs/api) | API sözleşmesi (OpenAPI) ve örnek çıktı: uzaktan entegrasyon |
| [`docs/juri-sorulari.md`](docs/juri-sorulari.md) | Jüri soruları ve ölçülmüş rakamlarla cevaplarımız |
| [`docs/hakem-elestiri-esleme.md`](docs/hakem-elestiri-esleme.md) | Hakem eleştirisi → değişiklik → kanıt → pilotta ölçülecek sonuç; altı zor soru |
| [`docs/sunum-taslak/`](docs/sunum-taslak/) | 4 dakikalık yatırım sunumu taslağı (8 ana slayt + ek), süreli konuşma metni ve PDF |
| [`assets/`](assets) | README görselleri; [`assets/ekran/`](assets/ekran) canlı demo ve sunum ekran görüntüleri |

## Veri kaynakları

| Veri | Kaynak |
|---|---|
| 2024 saatlik gerçek zamanlı tüketim, PTF, SMF | [EPİAŞ Şeffaflık Platformu](https://seffaflik.epias.com.tr) |
| İl bazlı aylık tüketim miktarları (profil grubuna göre, 2025) | EPİAŞ Şeffaflık Platformu › Elektrik Tüketim › Tüketici Bilgisi › Tüketim Miktarları (veri kaynağı: dağıtım şirketleri) |
| Saatlik hava verisi, 7 şehir, 2024–2025 | [Open-Meteo Historical Weather API](https://open-meteo.com) (CC BY 4.0) |
| 2 gün önceki hava tahminleri, 7 şehir, Mart–Aralık 2024 | [Open-Meteo Previous Runs API](https://open-meteo.com/en/docs/previous-runs-api), `*_previous_day2` değişkenleri (CC BY 4.0) |
| Yüzey sıcaklığı, arazi örtüsü, yükseklik | NASA MODIS MOD11A2 v061 ve MCD12Q1, SRTM; [Google Earth Engine](https://earthengine.google.com) üzerinden |

EPİAŞ verileri kaynak gösterilerek kullanılabilir. Veriler bu repoda yalnızca analizlerin tekrarlanabilmesi için bulunur.

Kod ve dokümanlar: [MIT](LICENSE). `data/` klasöründeki veriler kaynaklarına aittir ve kendi koşullarına tabidir.

**Tam kaynakça:** [docs/kaynakca.md](docs/kaynakca.md) (veri, yöntem, literatür, piyasa, rakip ve finansman kaynakları, 44 madde).

**Yöntem kaynakları:** Allen vd. (1998) FAO-56 · Hersbach vd. (2020) ERA5, *QJRMS* 146(730) · Chen ve Guestrin (2016) XGBoost, *KDD '16* · Hochreiter ve Schmidhuber (1997) LSTM, *Neural Computation* 9(8) · Hong ve Fan (2016) olasılıksal yük tahmini, *IJF* 32(3).

<br>

## Ekip

**Safiye Özkan** (Yazılım Mühendisliği) · **Zeynep Dikbaş** (İklim Bilimi ve Meteoroloji Mühendisliği) · **Nida Özen** (İklim Bilimi ve Meteoroloji Mühendisliği) · **Ceyda Köprülü** (İklim Bilimi ve Meteoroloji Mühendisliği)

Samsun Üniversitesi

<p align="center"><sub>MetrOtoM · Yenilikçi Fikirler Kampı · 2026</sub></p>
