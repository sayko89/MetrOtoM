# Abone bildirimi tasarımı

Hakem görüşü (9 Aralık 2026): mobil bildirimlerin abonede gerçek bir tasarruf ya da yük kaydırma davranışı yaratıp yaratmayacağı ve **bildirim yorgunluğu** riski sahada test edilmedi. Bu doğru. Bu belge, bildirimi literatüre dayanarak nasıl tasarladığımızı ve pilotta nasıl ölçeceğimizi anlatır.

## Literatür ne diyor

- **Etki küçük ama gerçek ve ucuz.** ABD'de 600 bin hanelik randomize deneylerde, hanenin tüketimini komşularıyla karşılaştıran enerji raporları tüketimi ortalama **%2,0** azalttı; etki, elektrik fiyatında %11–20'lik kısa dönem artışa denk [1].
- **Yorgunluk var ama yavaş.** İlk raporlar "harekete geçip geri dönme" döngüleri yaratıyor; bu döngüler zamanla zayıflıyor. Tüketiciler alışmakta yavaş: iki yıl sonra bile tekrarlanan raporlara tepki veriyorlar. Raporlar kesilince etki yılda %10–20 azalarak sürüyor [2].
- **Seyrek rapor, etkinin arada sönmesi.** Üç ayda bir rapor alan grupta etki raporlar arasında azalıp yeni raporla yeniden artıyor [1].
- **Hedefleme maliyet etkinliğini artırıyor.** Etkisi büyük olacak haneleri seçmek programın maliyet etkinliğini ciddi biçimde iyileştiriyor [1]; yüksek tüketimli hanelerde etki düşük tüketimlilerin neredeyse iki katı [3].

## Tasarım ilkelerimiz

| # | İlke | Uygulama |
|---|---|---|
| 1 | **Yalnız risk günlerinde** | Bildirim, hava etkisi tüketimi ±%3'ten fazla oynattığında ya da abone 3.000 kWh sınırına yaklaştığında gider. Sıradan günde bildirim yok. |
| 2 | **Haftada en fazla 2** | Yaz yoğunluğunda bile. Aynı sıcak dalga için tek bildirim. |
| 3 | **Bir gün önce, tek eylem** | Tarifeye göre tek öneri: tek zamanlıda miktarı azaltmak, üç zamanlıda puanttan geceye kaydırmak, GES'li abonede güneşli saat. |
| 4 | **Hedefleme** | Önce sıcağa en duyarlı, sınıra yakın ve kentsel ısı adasındaki aboneler. |
| 5 | **Benzer hanelerle karşılaştırma** | "Benzer hanelere göre bu ay %X fazla" satırı; Opower etkisinin kaynağı buydu [1]. Pilotta varyant olarak test edilir. |
| 6 | **Abone kontrolde** | Tek dokunuşla sıklık seçimi ve kapatma; KVKK kapsamında açık rıza; kişisel veri MetrOtoM'a gelmez. |

## Pilotta nasıl ölçülür

- **Kontrol grubu:** Bildirim izni veren aboneler rastgele ikiye ayrılır; bir grup bildirim alır, diğeri almaz.
- **Ölçütler:** tüketim farkı (bildirimden sonraki 48 saat ve ay sonu), puant dilimindeki tüketim payı (üç zamanlılar), bildirim kapatma oranı, açılma oranı.
- **Yorgunluk göstergesi:** etkinin ve kapatma oranının haftalara göre seyri. Etki azalıp kapatma artarsa sıklık düşürülür.
- **Dürüst not:** İş modelimiz bu etkiye bağlı değil. Tasarrufun ana kaynağı alım tarafındaki dengesizlik maliyeti; bildirim etkisi ek değer.

## Kaynaklar

1. Allcott, H. (2011). Social norms and energy conservation. *Journal of Public Economics*, 95(9–10), 1082–1095. https://ideas.repec.org/a/eee/pubeco/v95y2011i9-10p1082-1095.html ; çalışma kâğıdı: https://ceepr.mit.edu/workingpaper/social-norms-and-energy-conservation
2. Allcott, H. ve Rogers, T. (2014). The short-run and long-run effects of behavioral interventions: Experimental evidence from energy conservation. *American Economic Review*, 104(10), 3003–3037. https://www.nber.org/papers/w18492
3. Ferraro ve Price (2013), aktaran List, Metcalfe, Price ve Rundhammer (2017), NBER Working Paper 23355. https://www.nber.org/papers/w23355
