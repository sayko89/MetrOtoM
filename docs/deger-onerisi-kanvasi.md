# Değer önerisi kanvası: iki müşteri, tek tahmin motoru

Strategyzer değer önerisi kanvası, üç müşteri profiliyle: perakendecinin **portföy ekibi**, perakendecinin **müşteri ilişkileri ekibi** ve **mesken abonesi**. İlk ikisi parayı ödeyen müşteri (Aydem ve Gediz Perakende), üçüncüsü ürünü kullanan kişi. Çift kullanım bu üç profilin aynı tahminden beslenmesi demek.

Kurallar:
- Her acı giderici tek bir acıya, her kazanç yaratıcı tek bir kazanca eşlenir (kod sütunu).
- Her satırın yanında dayanağı var. Köşeli parantez README'deki analiz numarasıdır. **Varsayım** yazan satırlar henüz sınanmadı ([varsayım kaydı](varsayim-kaydi.md)).
- İşler üçe ayrılır: işlevsel (yapılacak iş), sosyal (başkalarının gözünde), duygusal (kişinin kendi hissi). Kazançlar dörde ayrılır: zorunlu, beklenen, arzu edilen, beklenmedik.

---

## Profil 1: Portföy ekibi (perakendecide enerji alım ve tahmin)

### Müşteri profili

| Tür | İşler |
|---|---|
| İşlevsel | Ertesi günün saatlik tüketimini tahmin edip gün öncesi piyasasında alım yapmak; dengesizliği en aza indirmek |
| Sosyal | Yönetime ve denetime öngörülebilir maliyet raporlamak |
| Duygusal | Sıcak hava dalgasında "yine şaşacak mıyız" kaygısını taşımamak |

| Kod | Acı | Dayanak |
|---|---|---|
| PA1 | Sıcak günlerde tüketim takvim tahmininden sapıyor, açık en pahalı saatte kapanıyor | Hava girdisiz tahminle 25–26 Temmuz 2025'te akşam 18–22 tüketimi ortalama %6,3 eksik görülüyor; o saatlerde PTF ve SMF tavanda [27] |
| PA2 | Hava tahmini elde var ama tüketim tahminine sistematik girmiyor | Varsayım: şirketin mevcut tahmin yöntemini bilmiyoruz; ilk görüşmede sorulacak |
| PA3 | Profilli mesken abonesinde saatlik sapma görünmüyor; resmî profil şablonu sıcağı taşımıyor | Profil katsayılarıyla günlük sıcaklık korelasyonu 0,00–0,09 [19] |

| Kod | Kazanç | Tür |
|---|---|---|
| PK1 | Dengesizlik maliyetinde ölçülebilir düşüş | Zorunlu |
| PK2 | Sıcak hava dalgası 48 saat önceden "riskli saat" olarak gelsin | Beklenen |
| PK3 | Yeni ekran değil, mevcut sisteme API ile gelsin | Beklenen |
| PK4 | Talep tarafında bir kaldıraç: aboneye en pahalı saatte tüketimi azalttırabilmek | Beklenmedik |

### Değer haritası

| Kod | Acı giderici / kazanç yaratıcı | Eşlendiği | Dayanak |
|---|---|---|---|
| PG1 | 2 gün önceki hava tahminiyle düzeltilmiş 48 saatlik portföy tahmini | PA1 | Yaz dengesizliği 2024 −%13,5, 2025 −%21,9; yazın en sıcak günlerde −%14 ve −%31 (Türkiye geneli) [27] |
| PG2 | Meteorolojik öznitelikler: hissedilen sıcaklık, termal gecikme, ısı birikimi, sulama talebi (ET₀) | PA2 | Sıcak dalga günlerinde nem ve rüzgâr ekleyince dengesizlik −%20,9 → −%22,7 [11] |
| PG3 | Profilli segmentte değeri aylık hacim tahminine ve abone tarafına kaydırmak | PA3 | Görevli portföyün %66'sı mesken ve profilde kalıyor [20]; saatlik kazanç iddiasını yalnız saatlik ölçülen portföy için yapıyoruz |
| PY1 | Takvim modeline göre TL etkisini saat saat raporlayan çıktı | PK1 | Demo, "Geçmişte doğrula" sekmesi |
| PY2 | Riskli saat uyarısı (hava etkisi ±%3'ü aşan saatler) | PK2 | Demo; `docs/api/openapi.yaml` |
| PY3 | REST API, şirketin iç sistemine | PK3 | API sözleşmesi hazır |
| PY4 | Bildirimi en pahalı saate (18–22) yönlendirmek | PK4 | 18–22 uyarısı azalan MWh başına ~420 TL kazandırıyor, 13–18 ~220 TL kaybettiriyor [21]. **Varsayım:** etkinin büyüklüğü erişime bağlı (A1) |

---

## Profil 2: Müşteri ilişkileri ekibi (perakendecide çağrı merkezi, itiraz, ticari kalite)

### Müşteri profili

| Tür | İşler |
|---|---|
| İşlevsel | Fatura itirazlarını ve şikâyetleri karşılamak; ticari kalite göstergelerini tutturmak |
| Sosyal | EPDK ticari kalite raporlarında iyi görünmek |
| Duygusal | Ağustos'taki fatura dalgasını her yıl yeniden yaşamamak |

| Kod | Acı | Dayanak |
|---|---|---|
| MA1 | Yaz faturası bir ay gecikmeyle gelir, itiraz ve şikâyet Ağustos'ta zirve yapar | Gediz'de itirazlar 2024 ve 2025'te Ağustos'ta zirve; 2025'te Haziran'ın 2,3 katı [17] |
| MA2 | İtiraz yükü büyük ve sıcakla birlikte artıyor | 2025'te iki şirkette 17.818 fatura itirazı; ~%15'i Haziran–Eylül fazlası [22] |
| MA3 | 2027'de 3.000 kWh sınırını aşan meskenler destekli tarifeden çıkıyor; bu yüksek tüketimli abone tedarikçi değiştirebilir | EPDK kararı; site kaynağı Bloomberg HT [22] |

| Kod | Kazanç | Tür |
|---|---|---|
| MK1 | Yaz itiraz zirvesinin düşmesi | Zorunlu |
| MK2 | Fatura şoku yaşayacak abonelerin önceden listesi | Beklenen |
| MK3 | Yüksek tüketimli abonenin elde tutulması | Arzu edilen |

### Değer haritası

| Kod | Acı giderici / kazanç yaratıcı | Eşlendiği | Dayanak |
|---|---|---|---|
| MG1 | Fatura gelmeden aboneye "bu ay faturanız yüksek gelecek" uyarısı | MA1 | Uyarılar yüksek fatura çağrılarını kontrol gruplu çalışmada %15 azaltmış [22]. **Varsayım:** bizim abonede aynı etki (P1) |
| MG2 | Sıcak dalga öncesi uyarıyla itirazların bir kısmını önlemek | MA2 | %20 erişimle yılda ~530–780 itiraz önlenir [22]. **Varsayım:** erişim (A1) |
| MG3 | Yıl sonu tüketim tahmini ve 3.000 kWh sınır uyarısı (%50 eşik) | MA3 | %50 eşik 2024'te sınırı aşacak aboneleri yaz sonuna 72 gün kala, yanlış alarm olmadan yakalıyor (sentetik aboneler) [24] |
| MY1 | Pilot bölgede yaz itirazlarını kontrol bölgesiyle karşılaştıran rapor | MK1 | Pilot tasarımı ([pilot veri talebi](pilot-veri-talebi.md)) |
| MY2 | Fatura şoku risk listesi (API) | MK2 | Kullanım senaryosu 2 |
| MY3 | Sınıra yaklaşan aboneye kişisel öneri; ayrılma riski yüksek abone işareti | MK3 | **Varsayım:** elde tutmaya etkisi ölçülmedi |

---

## Profil 3: Mesken abonesi (ürünü kullanan)

### Müşteri profili

| Tür | İşler |
|---|---|
| İşlevsel | Faturayı kontrol altında tutmak; üç zamanlı tarifede pahalı saatten kaçınmak |
| Sosyal | Evde "klimayı kim açık bıraktı" tartışmasını azaltmak |
| Duygusal | Fatura geldiğinde şaşırmamak |

| Kod | Acı | Dayanak |
|---|---|---|
| AA1 | Sıcağı bir ay sonra faturada görüyor | Fatura gecikmesi, İzmir 2025 mesken verisi (sunum açılışı) |
| AA2 | 3.000 kWh sınırına yaklaştığını bilmiyor | 2027 sınırı [22] |
| AA3 | Hangi saatte tüketimin pahalı olduğunu bilmiyor | Üç zamanlı tarifede 17–22 puant |

| Kod | Kazanç | Tür |
|---|---|---|
| AK1 | Faturanın önceden bilinmesi | Beklenen |
| AK2 | Az ve yerinde bildirim, yorulmadan | Zorunlu |
| AK3 | Somut, tek cümlelik öneri | Arzu edilen |

### Değer haritası

| Kod | Acı giderici / kazanç yaratıcı | Eşlendiği | Dayanak |
|---|---|---|---|
| AG1 | Sıcak gün öncesi bildirim ve ay sonu fatura tahmini, mevcut uygulamadan | AA1 | Demo, abone ekranı |
| AG2 | Yıl başından beri tüketim ve sınır göstergesi | AA2 | Demo, abone ekranı; [24] |
| AG3 | 18–22 için saat önerisi (klima 26°C, çamaşır 22:00 sonrası) | AA3 | [21] |
| AY1 | Yıllık fatura ve sınır tahmini ekranı | AK1 | Demo |
| AY2 | Dinamik bildirim bütçesi: risk tetikli, 48 saat kuralı, 3 sessiz uyarıda soğuma | AK2 | Bildirimler %69–72 azalıyor, sıcak blokların %99–100'ü yakalanıyor (sentetik aboneler) [24] |
| AY3 | Tek eylem içeren bildirim metni | AK3 | [Bildirim tasarımı](bildirim-tasarimi.md) |

---

## Kanvasın dürüst okuması

**Güçlü uyum:** Portföy ekibi (PA1 → PG1). Gerçek veriyle iki yıl sınandı; ödeme yapan müşteriye doğrudan TL kazancı.

**Abone tarafının perakendeciye değeri fiyatta değil.** Abonenin azalttığı tüketimin perakendeciye doğrudan fiyat değeri en fazla ~14 bin TL [23]. Abone tarafı satış argümanını fiyattan taşımaz. Taşıdığı yerler:
- **Ticari kalite:** yaz itiraz zirvesi (MA1, MA2 → MG1, MG2). Kanıt literatürden, bizde ölçülmedi.
- **2027'de müşteriyi elde tutmak:** sınıra yaklaşan yüksek tüketimli abone (MA3 → MG3). Kanıt yok, varsayım.

Abone için de kazanç küçük ve dağınık: %3 katılım senaryosunda bütün abonelerin toplam fatura tasarrufu yılda 1,1–2,2 mn TL [23]. Literatürdeki etkiyle (%3,8) toplam, bildirimin ulaştığı abone oranına göre 1,4–1,7 (%5) ile 16–19 mn TL (%56) arasında; bu yüzden tek rakam vermiyoruz. Aboneye sunduğumuz değer para değil; bilgi ve sürpriz yaşamamak (AA1, AK1).

**Satış sırası buna göre:**
1. Portföy tahmini satılır.
2. Abone tarafı, ticari kalite ve elde tutma için eklenen modül olarak satılır.
3. Pilotta itiraz ve elde tutma ölçülür (P1, A1, A2).

**Henüz boş kalan:** Hiçbir profil müşteriyle görüşülerek doğrulanmadı. İlk görüşmelerde sorulacaklar:
- Portföy ekibine: "Bugün sıcak günde tahmini nasıl düzeltiyorsunuz?" (PA2)
- Müşteri ilişkilerine: "Ağustos itirazlarının maliyeti size ne?" (MA2)
- Görüşmenin son sorusu: "Siz bize nasıl katkı sağlarsınız?"
