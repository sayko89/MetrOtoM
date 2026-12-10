# Abone bildirimi tasarımı

Hakem görüşü (9 Aralık 2026): mobil bildirimlerin abonede gerçek bir tasarruf ya da yük kaydırma davranışı yaratıp yaratmayacağı ve **bildirim yorgunluğu** riski sahada test edilmedi. Bu doğru. Bu belge, bildirimi literatüre dayanarak nasıl tasarladığımızı, literatürü tararken neyi fark edip tasarıma ne eklediğimizi ve pilotta nasıl ölçeceğimizi anlatır.

## Literatür ne diyor

| Çalışma | Ne yapıldı | Ne bulundu |
|---|---|---|
| Allcott (2011) [1] | ABD'de 600 bin hane, randomize; hanenin tüketimini komşularla karşılaştıran aylık enerji raporu | Tüketim ortalama **%2,0** azaldı; etki, kısa dönemde elektrik fiyatında %11–20 artışa denk. Üç ayda bir rapor alanlarda etki raporlar arasında azalıp yeniyle artıyor. Etkisi büyük olacak haneleri seçmek maliyet etkinliğini ciddi artırıyor. |
| Allcott ve Rogers (2014) [2] | Aynı programın en uzun süren üç bölgesi | İlk raporlar "harekete geçip geri dönme" döngüleri yaratıyor, döngüler zamanla zayıflıyor. Tüketiciler alışmakta yavaş: iki yıl sonra bile tepki veriyorlar. Raporlar kesilince etki yılda %10–20 azalarak sürüyor. |
| Ito, Ida ve Tanaka (2018) [3] | Japonya, randomize; puant saatlerinde tasarruf çağrısı (ahlaki çağrı) ile dinamik fiyat karşılaştırıldı, 30 dakikalık sayaç verisi | Çağrının kısa dönem etkisi anlamlı ama **tekrarlandıkça hızla sönüyor**; aralar yeterince uzunsa eski düzeyine dönüyor. Ekonomik teşvik daha büyük etki, az alışma ve kalıcı alışkanlık yaratıyor. |
| Brandon, List, Metcalfe, Price ve Rundhammer (2019) [4] | Kaliforniya, 42.100 hane; sıcak günden **bir önceki öğleden sonra** otomatik telefonla puant uyarısı | Uyarılı günlerde 13:00–18:00 arası tüketim **%3,8** azaldı; aylık raporla birlikte %6,8. İki müdahale birbirini dışlamıyor. Etki uyarılar bitince sürmedi. |
| İrlanda CER akıllı sayaç denemesi (2011) [5] | 5 binden fazla hane ve işyeri; zamanlı tarife, ev içi ekran ve akıllı fatura | Toplam tüketim **%2,5**, puant tüketim **%8,8** azaldı. İrlanda'da yazın klima kullanılmıyor; sıcak iklimde etki farklı olabilir. |
| Ferraro ve Price (2013), aktaran List vd. (2017) [6] | Sosyal karşılaştırma mesajları | Yüksek tüketimli hanelerde etki, düşük tüketimlilerin neredeyse iki katı. |

## Literatürü tararken fark ettiklerimiz ve tasarıma eklediklerimiz

1. **Fark ettik:** "Tasarruf edin" türü çağrıların etkisi tekrarlandıkça sönüyor; parasal karşılığı olan mesajlar daha büyük ve kalıcı etki yaratıyor [3].
   **Ekledik:** Her bildirim sayısal bir karşılık taşır: bugün kWh (demodaki telefonda aylık tüketim ve 3.000 kWh sınırı), pilotta şirketin tarife verisiyle **TL** ("22:00'den sonra çalıştırırsanız bu ay ~X TL"). Yalnız çağrı içeren metin kullanılmaz. TL tutarını şirketin güncel tarife ve abone verisi olmadan uydurmuyoruz. Pilotta "TL karşılıklı" ve "yalnız bilgi" metinleri ayrı gruplarla karşılaştırılır. Şirkete, kaydırma yapan aboneye puan ya da kampanya verilip verilemeyeceğini soruyoruz (bkz. pilot-veri-talebi.md, soru 4).

2. **Fark ettik:** Aralar yeterince uzun olunca sönen etki geri geliyor [3]; seyrek raporda etki raporlar arasında azalıp yeniyle artıyor [1].
   **Ekledik:** İlk tasarımdaki "haftada en fazla 2" kotasının dayanağı bu; uygulamada bu sabit kota yerine dinamik bütçe kullanılıyor (aşağıda madde 2, Analiz 24). Ayrıca **aynı sıcak dalga için tek bildirim** ve risk olmayan haftalarda bildirim yok kuralı; böylece her bildirim arasında doğal bir ara kalıyor.

3. **Fark ettik:** Bizim tasarımımızın (bir gün önce, yalnız risk günü) neredeyse aynısı ölçülmüş: önceki öğleden sonra gelen uyarı, ertesi gün 13:00–18:00'de tüketimi %3,8 düşürmüş ve aylık raporla birlikte etki toplanmış [4].
   **Ekledik:** Pilot için beklenen etki aralığını yazılı hale getirdik: risk günlerinde ilgili saatlerde **%2–4**, aylık toplamda **~%2**. İki kanal birlikte: risk günü uyarısı + aylık fatura özeti. Etki uyarılar bitince sürmediği için uyarılar sezon boyunca devam eder.

4. **Fark ettik:** Zamanlı tarifeyle birlikte verilen bilgi, puant tüketimi toplamdan çok daha fazla düşürüyor (%8,8'e karşı %2,5) [5].
   **Ekledik:** Üç zamanlı aboneye "miktarı azalt" değil "**saati kaydır**" önerisi gidiyor (Senaryo 4); ölçütü puant payı. Uyarı: o denemede klima yoktu; Ege'deki etki pilotta ölçülecek.

5. **Fark ettik:** Etkisi büyük olacak haneleri seçmek maliyet etkinliğini artırıyor [1] ve yüksek tüketimlilerde etki neredeyse iki kat [6].
   **Ekledik:** Hedefleme sırası: yüksek tüketimli, sıcağa en duyarlı, 3.000 kWh sınırına yakın ve kentsel ısı adasındaki aboneler.

6. **Fark ettik (kendi verimizle, Analiz 21):** Literatürdeki 13:00–18:00 penceresi Kaliforniya'da ölçülmüş [4]. Türkiye'de 2024 yazında bu saatler güneş üretimi yüzünden ucuz: sıcak günlerde PTF ayın ortalamasının 200–1.000 TL/MWh altında; pahalı saatler 18:00–22:00. 13–18'e sıcaklığa göre gönderilen uyarı perakendeciye azalan her MWh'de ~220 TL kaybettiriyor, 18–22'ye gönderilen ~420 TL kazandırıyor. Bildirim haftada 2 ile sınırlı olduğu için hangi güne harcandığı da önemli: günü ertesi günün gün öncesi fiyatına göre seçmek (bildirim saatinde fiyat açıklanmış olur) sıcaklığa göre seçmekten MWh başına %18 daha değerli.
   **Ekledik:** Uyarı penceresi 18:00–22:00; gün seçimi sıcak riski olan günler arasından ertesi günün fiyatına göre. Bu pencere üç zamanlı tarifenin puant dilimiyle (17–22) örtüştüğü için üç zamanlı abonenin faturası da düşüyor: iki tarafın çıkarı aynı yönde. Literatür etkisi 13–18 için ölçüldüğünden 18–22 tepkisi pilotta ayrıca ölçülecek.

## Tasarım ilkelerimiz

| # | İlke | Uygulama | Dayanak |
|---|---|---|---|
| 1 | Yalnız risk günlerinde | Hava etkisi tüketimi ±%3'ten fazla oynattığında ya da abone 3.000 kWh sınırına yaklaştığında | [4] |
| 2 | Dinamik bütçe (sabit kota yerine) | Risk eşiği aşılınca gönder; aynı gerekçeyle 48 saat bekle; üst üste 3 uyarıya etkileşim yoksa ay sonuna kadar yalnız özet. Sabit haftada-2 kotası uzun sıcak dönemde biter (gerçek 2024'te uyan abonelerin sıcak bloklarının %9'u kaçtı); dinamik bütçe bildirimleri %69–72 azaltıp blokların %99–100'ünü yakalıyor. SKTT uyarısında olasılık eşiği %50 | [1], [3], Analiz 21, 24 |
| 3 | Bir gün önce, tek eylem, akşam penceresi | Uyarı 18:00–22:00 için; tek zamanlıda miktarı azaltmak, üç zamanlıda puanttan geceye kaydırmak, GES'li abonede güneşli saat | [4], [5], Analiz 21 |
| 4 | Sayısal karşılık | Her bildirimde kWh; pilotta şirketin tarife verisiyle TL tasarruf tutarı; yalnız çağrı yok | [3] |
| 5 | Hedefleme | Yüksek tüketimli, sıcağa duyarlı, sınıra yakın, ısı adasındaki aboneler önce | [1], [6] |
| 6 | Benzer hanelerle karşılaştırma | "Benzer hanelere göre bu ay %X fazla"; pilotta varyant olarak | [1] |
| 7 | Abone kontrolde | Tek dokunuşla sıklık seçimi ve kapatma; KVKK kapsamında açık rıza; kişisel veri MetrOtoM'a gelmez | |

## Pilotta nasıl ölçülür

- **Kontrol grubu:** Bildirim izni veren aboneler rastgele gruplara ayrılır: bildirimsiz (kontrol), yalnız bilgi, TL karşılıklı.
- **Beklenen etki (literatürden):** risk günlerinde ilgili saatlerde %2–4, aylık toplamda ~%2. Ölçülen tepki kapalı döngüyle tahmine geri döner (`canli/dongu.py`, API: `/dongu/olculen-tepki`). Bu aralığın altında kalırsa tasarım değiştirilir.
- **Ölçütler:** bildirimden sonraki 48 saat ve ay sonu tüketim farkı, puant dilimindeki tüketim payı (üç zamanlılar), bildirim kapatma oranı, açılma oranı.
- **Yorgunluk göstergesi:** etkinin ve kapatma oranının haftalara göre seyri. Etki azalıp kapatma artarsa sıklık düşürülür.
- **Dürüst not:** İş modelimiz bu etkiye bağlı değil. Tasarrufun ana kaynağı alım tarafındaki dengesizlik maliyeti; bildirim etkisi ek değer.

## Kaynaklar

1. Allcott, H. (2011). Social norms and energy conservation. *Journal of Public Economics*, 95(9–10), 1082–1095. https://ideas.repec.org/a/eee/pubeco/v95y2011i9-10p1082-1095.html ; çalışma kâğıdı: https://ceepr.mit.edu/workingpaper/social-norms-and-energy-conservation
2. Allcott, H. ve Rogers, T. (2014). The short-run and long-run effects of behavioral interventions: Experimental evidence from energy conservation. *American Economic Review*, 104(10), 3003–3037. https://www.nber.org/papers/w18492
3. Ito, K., Ida, T. ve Tanaka, M. (2018). Moral suasion and economic incentives: Field experimental evidence from energy demand. *American Economic Journal: Economic Policy*, 10(1), 240–267. https://econpapers.repec.org/RePEc:aea:aejpol:v:10:y:2018:i:1:p:240-67
4. Brandon, A., List, J. A., Metcalfe, R. D., Price, M. K. ve Rundhammer, F. (2019). Testing for crowd out in social nudges: Evidence from a natural field experiment in the market for electricity. *PNAS*, 116(12), 5293–5298. https://pmc.ncbi.nlm.nih.gov/articles/PMC6431171
5. Commission for Energy Regulation (2011). Electricity Smart Metering Customer Behaviour Trials Findings Report (CER/11/080a). Özet: https://www.ucd.ie/issda/t4media/cer11080.pdf ; haber: https://www.siliconrepublic.com/?p=459380
6. Ferraro ve Price (2013), aktaran List, Metcalfe, Price ve Rundhammer (2017), NBER Working Paper 23355. https://www.nber.org/papers/w23355
