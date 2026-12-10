# Jüri soruları ve cevaplarımız

Jürinin bizi en çok şu dört soruyla sıkıştıracağını varsayıyoruz: **"Bu gerçekten çalışıyor mu?"**, **"Veri nereden?"**, **"Yapay zekâ tam olarak ne yapıyor?"** ve **"Neden siz?"**. Cevaplar kısa ve ezberlenebilir tutuldu. Her rakamın kaynağı `results/` klasöründeki bir dosyadır; köşeli parantez içinde analiz numarası var.

**Altın kural:** Ölçmediğimiz bir şeyi ölçmüş gibi söylemiyoruz. "Hedefliyoruz" ile "ölçtük" ayrımını her cevapta koruyoruz.

---

## 1. Problem ve uyum

**1. MetrOtoM tam olarak ne yapıyor?**
→ Havayı 48 saat önceden okuyup perakende abone portföyünün saatlik tüketimini belirsizlik aralığıyla tahmin ediyor. Perakendeciye dengesizlik riskini ve fatura şoku yaşayacak aboneleri, aboneye de faturasını önceden gösteriyor.

**2. Neden perakende şirketi için önemli?**
→ Perakendeci enerjiyi önceden satın alıyor. Tahmin tutmazsa fark dengesizlik maliyeti olarak geri dönüyor. Hava, tüketimin en büyük dış etkeni; sıcak hava dalgası tam bu riski büyütüyor.

**3. Fatura şoku gerçekten var mı?**
→ İzmir dışındaki dört ilde (Manisa, Aydın, Denizli, Muğla) Nisan'dan Temmuz 2025'e mesken tüketimi günlük bazda %30 arttı [3]. İzmir'de Mayıs'tan Ağustos'a %88 [4]. 2026'dan itibaren yıllık 4.000 kWh'i aşan aboneler maliyet bazlı tarifeye geçti; EPDK bu sınırı 2027 için 3.000 kWh'e indirdi, yaklaşık 6,5 milyon mesken abonesi etkilenecek. Sınır düştükçe fatura şoku yaşayan abone sayısı artıyor.

**4. Müşteri kaybıyla ne ilgisi var?**
→ İzmir dışındaki dört ilde ticarethane tüketiminin %57–73'ü zaten serbest tüketicilerde; meskende bu oran dört ilin toplamında %3'ün altında [3]. Rekabet ticarethanede yoğun, meskende yeni başlıyor. Yüksek fatura alan abone geçmeye en yatkın abone.

**5. Neden sanayiye odaklanmıyorsunuz?**
→ Sanayi havaya az duyarlı: Nisan'dan Temmuz'a sadece %5 arttı [3]. Mesken (+%30), ticarethane (+%75) ve tarımsal sulama (~6 kat) havayla oynuyor. Bizim meteoroloji avantajımız bu segmentlerde işe yarıyor.

---

## 2. Veri ve uygulanabilirlik

**6. Verileri nereden aldınız?**
→ Hepsi açık veri. Tüketim, PTF ve SMF: EPİAŞ Şeffaflık Platformu. Hava: Open-Meteo (geçmiş için ERA5 tabanlı arşiv, 2 gün önceki tahminler için Previous Runs). Kentsel ısı adası: NASA MODIS, Google Earth Engine üzerinden.

**7. Abone verisi olmadan nasıl çalışacak?**
→ Prototip açık verilerle çalışıyor; ön testi de böyle yaptık. Pilot aşamada Aydem ve Gediz Perakende'nin anonimleştirilmiş akıllı sayaç verisiyle model yeniden eğitilecek. 2026'dan itibaren takılan sayaçlar akıllı, yani bu veri giderek artıyor.

**8. Bu sistem şu anda çalışıyor mu?**
→ Tahmin motoru çalışıyor ve geriye dönük test edildi; kodu ve sonuçları açık repoda. Ayrı bir arayüz yapmıyoruz: tahminler ve bildirimler API ile şirketin iç sistemlerine ve Aydem/Gediz Perakende'nin mevcut mobil uygulamalarına aktarılacak. API ve bildirim akışının prototipini mentörlük sürecinde çıkaracağız.

**9. KVKK?**
→ Yalnızca anonimleştirilmiş ve toplulaştırılmış veri işlenir. Abone bildirimi şirketin kendi mobil uygulamasından (uygulamayı kullanmayanlara SMS ile) gider; biz kişisel veriyi şirket dışına çıkarmıyoruz.

**10. Bölge bazlı saatlik veri yokken nasıl Ege için konuşuyorsunuz?**
→ Saatlik testi Türkiye geneliyle yaptık, çünkü bölge bazlı saatlik veri açık değil. Ege için il bazlı aylık veriyi kullandık [3, 4]. Bölge bazlı saatlik doğrulama pilotun ilk işi.

---

**10b. Neden kendi uygulamanızı ya da web panelinizi yapmıyorsunuz?**
→ Abone zaten şirketin mobil uygulamasını kullanıyor; ikinci bir uygulama indirmesini beklemek gerçekçi değil. Aydem ve Gediz Perakende'nin uygulamaları App Store, Google Play ve AppGallery'de yayında. Biz tahmin ve öneriyi API ile bu uygulamaya ve şirketin iç sistemlerine veriyoruz; uygulamayı kullanmayan aboneye SMS gidiyor. Böylece hem kurulum maliyeti hem benimseme riski düşüyor.

## 3. Model ve yapay zekâ

**11. Yapay zekâ tam olarak ne yapıyor?**
→ Hava ile tüketim arasındaki doğrusal olmayan, zamana bağlı ilişkiyi öğreniyor. Örneğin aynı 35°C, Pazartesi öğlen ile bayram gecesinde farklı tüketim demek; ardışık üçüncü sıcak gün ile ilk sıcak gün de farklı. Bunu kurallarla yazmak mümkün değil.

**12. Neden XGBoost?**
→ Ani sıcaklık değişimleri gibi dış etkenlerin doğrusal olmayan etkisini iyi yakalıyor, hızlı ve hangi girdinin ne kadar etkili olduğunu gösterebiliyor. Ön testi XGBoost ile yaptık.

**13. Neden LSTM de var?**
→ Tüketimdeki uzun zamana bağlı örüntüleri ve ısı birikimini öğrenmesi için. Tam projede XGBoost ile birleştirilecek; ön testte henüz kullanmadık.

**14. Model yanlış tahmin ederse?**
→ Tek bir sayı değil, %10–%90 belirsizlik aralığı üretiyoruz; riskli saatler açıkça görünüyor. Nihai alım kararını insan veriyor.

**15. Basit bir modelle karşılaştırdınız mı?**
→ Evet, iki temel modelle: "geçen haftanın aynı saati" (MAPE %5,64) ve havayı bilmeyen XGBoost (%4,66). Meteorolojik girdili model %4,41 [1].

---

## 4. Sonuçlar (en çok buradan sıkıştırılırız)

**16. Ön testte ne buldunuz?**
→ Meteorolojik girdiler 48 saatlik tahmin hatasını %4,66'dan %4,41'e indirdi; yaklaşık dengesizlik maliyeti tüm dönemde %11, yazın %14, sıcak hava dalgası günlerinde %22 azaldı [1].

**17. Ama gerçekleşen havayı kullanmışsınız, gerçekte tahmin kullanılır.**
→ Doğru, bu yüzden testi 2 gün önce yapılmış gerçek model tahminleriyle tekrarladık [1b]. Kazancın büyük kısmı korundu: maliyet tüm dönemde −%10, yazın −%13,5, sıcak günlerde −%14. Yazın neredeyse hiç fark yok; sıcak günlerde biraz düşüyor, çünkü tahminin en zor olduğu günler bunlar.

**18. Bu TL rakamları gerçek mi?**
→ Hayır, yaklaşık. Dengesizlik fiyatını PTF ve SMF'den %3 marjlı basitleştirilmiş bir kuralla hesapladık ve tüm Türkiye tüketimini tek portföy varsaydık. Bu yüzden **oran** olarak sunuyoruz, TL olarak değil.

**19. Kazanç her zaman var mı?**
→ Hayır. Meteorolojik model 45 haftanın 24'ünde daha iyi [1]. Kazanç sıcak dönemlerde yoğunlaşıyor. Zaten MetrOtoM'un değeri de tam bu dönemlerde; ılık bir Nisan haftasında hava zaten tahmini zorlamıyor.

**20. Neden 48 saat?**
→ Perakendecinin gün öncesi piyasada pozisyon alabilmesi ve aboneye davranışını değiştirecek kadar önceden haber verebilmek için. Erken uyarı, ancak önlem alınacak zaman bırakırsa işe yarar.

**21. Abone gerçekten tüketimini değiştirir mi?**
→ Bunu henüz ölçmedik; formdaki H3 hipotezi bu. Pilotta sınırlı bir abone grubunda bildirimlerin etkisini ölçeceğiz. Davranış değişmese bile tahmin ve müşteri kaybı listesi tek başına değer üretiyor.

**21b. Normal (tek zamanlı) tarifede saat kaydırmak faturayı değiştirmiyor, öneriniz anlamsız değil mi?**
→ Doğru, bu yüzden öneriyi tarifeye göre ayırıyoruz. Tek zamanlı abonede birim fiyat her saatte aynı; ona tüketimi azaltma önerisi ve yıllık sınıra (2027'de 3.000 kWh) yaklaşma uyarısı veriyoruz, en güçlü kaldıraç sınırı aşmamak. Üç zamanlı tarifede ucuz dilim öğle değil gece (22–06), pahalı dilim puant (17–22); bu aboneye puanttan geceye kaydırma öneriyoruz. Güneşli saatlere kaydırma yalnızca saatlik mahsuplaşmaya tabi GES'li ticarethane ve tarımsal sulama abonelerinde faturaya yansıyor; evlerdeki çatı GES'lerinde aylık mahsuplaşma sürdüğü için yansımıyor. Ayrıca profile göre uygun tarife öneriyoruz.

**21c. Tek zamanlı abone kaydırmazsa perakendeci ne kazanır?**
→ Kaydırma perakendecinin alım ve dengesizlik maliyetini düşürüyor ama tek zamanlı abonenin faturasını değiştirmiyor; yani çıkarlar örtüşmüyor. Bunu açıkça görüyoruz: perakendeci bu kazancın bir kısmını kampanya veya puanla aboneyle paylaşabilir. Kaydırma hiç olmasa bile tahmin ve müşteri kaybı listesi değer üretiyor.

---

## 5. Meteoroloji (meteoroloji mühendislerimiz cevaplar)

**22. Termal gecikme nedir, ne buldunuz?**
→ Sıcaklığın tüketime anında değil, binaların ısıl ataleti yüzünden gecikmeyle yansıması. En güçlü ilişki 1–2 saat önceki sıcaklıkla çıktı [2]. Isı birikimi ise 1–2 gün belirgin, 3–4 günde sönüyor.

**23. Mesken tüketimi neden en sıcak ay Temmuz'da değil Ağustos'ta zirve yapıyor?**
→ Ağustos'ta zirve var ama sıcaklık bunu açıklamıyor: İzmir'de Temmuz her göstergede daha sıcak (ortalama 31,3°C'ye karşı 29,5°C, geceler de daha sıcak) [4]. Aynı şehirde ticarethanede bu kayma yok. En olası açıklama sayaç okuma dönemi: 15 Ağustos'ta okunan sayaç Temmuz'un yarısını da kapsıyor. Bu, faturanın sıcak dönemden haftalar sonra geldiğini, yani uyarı için zaman olduğunu gösteriyor. Kesinleştirmek için günlük veri gerekiyor.

**24. Bunu ısı birikimi ya da kentsel ısı adası açıklamaz mı?**
→ Test ettik, açıklamıyor. Isı birikimi saat ve gün ölçeğinde çalışıyor, ay ölçeğinde değil. İzmir'de ısı adasının Temmuz–Ağustos farkı 0,2°C'nin altında [5]. Nemi hesaba katmak (hissedilen sıcaklık) açıklamayı biraz artırıyor (%60'tan %68'e) ama kaymayı kapatmıyor.

**25. Kentsel ısı adası projeye ne katıyor?**
→ Hava verisi 10–25 km'lik ızgaradan geliyor ve kenti kırsaldan ayıramıyor. MODIS uydu verisiyle İzmir'de yazın kent geceleri kırsaldan ortalama 1,7°C daha sıcak çıktı. Bu farkı hesaba katınca İzmir'in yaz gecesi soğutma ihtiyacı %38 artıyor; 25°C'nin üstünde geçen gece saati 501'den 635'e çıkıyor [5]. Yani standart hava verisi kent merkezindeki aboneyi düşük tahmin ediyor; biz bunu konuma göre düzeltiyoruz.

**26. Uydu hava sıcaklığını mı ölçüyor?**
→ Hayır, yüzey sıcaklığını ölçüyor. Geceleri ikisi birbirine yakın ama aynı değil; %38'lik rakam bu yaklaşıma dayanıyor. Ayrıca uydu yalnız bulutsuz günleri görüyor.

**27. Denizellik ne demek, ne buldunuz?**
→ Denizin sıcaklığı yumuşatma etkisi. İç kentlerde ısı adası yazın en güçlü; kıyıdaki Bodrum'da ise tersine yazın en zayıf (0,7°C), kışın en güçlü (1,1°C) [5]. Yazın deniz meltemi ve sıcak deniz kıyıdaki kırsalı da geceleri sıcak tutuyor, fark kapanıyor. Bu yüzden kıyı ve iç kentler için ayrı mevsimsel katsayı kullanıyoruz.

**28. FAO-56 / ET₀ nedir, neden var?**
→ Bitkinin buharlaşma ve terlemeyle kaybettiği suyu hava verisinden hesaplayan standart yöntem (FAO-56 Penman-Monteith). Tarımsal sulama pompalarının ne zaman çalışacağını öngörmek için kullanıyoruz. Sulama tüketimi Nisan'dan Temmuz'a yaklaşık 6 kat artıyor [3].

**29a. Derece-saat eşiğini (22°C) nereden buldunuz?**
→ Tüm 2024 yılında günlük tüketimin hissedilen sıcaklığa göre kırıldığı noktayı aradık (soğutma ve ısıtma için iki eşikli regresyon): soğutma kırılması **19°C** hissedilen sıcaklıkta, ısıtma 18°C kuru sıcaklıkta; model tüketim artığının %83'ünü açıklıyor [26b]. Tahmin doğruluğu eşiğe duyarsız: 2 gün önceki tahminle ön testte 20, 22, 24 ve 26°C eşiklerinde hata %4,42–4,48 [26]. Yani eşik sonucu değiştirmiyor, modeldeki ham sıcaklık ve hissedilen sıcaklık zaten eğriyi öğreniyor. Yalnız yaz verisinde korelasyonla seçmek yanıltıcı: yazın hemen her saat eşiğin üstünde, korelasyon eşik düştükçe hep artıyor.

**29b. Isı birikimini (24/48/72 saatlik toplam, art arda sıcak gün) neden daha fazla eklemediniz?**
→ Ekledik ve ölçtük: ön testte hata değişmedi (%4,48 → %4,47), sıcak dalga günlerinde de anlamlı fark yok [26]. Analiz 2 ile tutarlı: ısı birikiminin tüketimle ilişkisi 1 günde en güçlü, 4–5 günde sönüyor. Modelde 72 saatlik birikim ve 2 saat gecikme kalıyor; fazlası gürültü.

**29. Ege şehirlerinin hava verisi gerçekten fark yaratıyor mu?**
→ Türkiye geneli testte Ege şehirlerini çıkarınca sıcak günlerdeki maliyet yaklaşık %3 kötüleşiyor [1]. Küçük ama ölçülebilir; bölge bazlı tüketimde bu payın çok daha büyük olmasını bekliyoruz, ama bunu henüz ölçmedik.

---

## 6. İş modeli, rakipler, ekip

**30. Bunu kim, neden satın alır?**
→ Önce Aydem ve Gediz Perakende'de pilot. Sonra piyasadaki tüm perakende tedarikçiler, çünkü hepsi aynı dengesizlik riskini taşıyor. Gelir modeli (varsayım): abone sayısına göre fiyatlanan yıllık yazılım lisansı.

**30b. Şirkete ne kazandırır, rakam verebilir misiniz?**
→ Aralık olarak, varsayım: gerçek hava tahminiyle iki yıllık testte yaklaşık dengesizlik maliyeti MWh başına 1,77 TL azaldı (2025, Türkiye geneli) [27]. Aydem + Gediz'in görevli portföyü 16,7 TWh. Bütün portföy kazanırsa yılda 29,6 mn TL; meskenin çoğu profille uzlaştırıldığı için yalnız saatlik ölçülebilecek hacim (ticarethane ve sulama, 5 TWh) kazanırsa en fazla 8,8 mn TL [30]. Lisansımız (4,7 mn TL) bunun %16'sı ile %54'ü arası; alt uçta fiyatı sonuca bağlarız. Çağrı, itiraz ve müşteri kaybı kazancı buna dahil değil. Hangi uçta olduğumuzu pilotta ölçeceğiz.

**31. Piyasada talep tahmini yapan çözümler zaten yok mu?**
→ Var. Bizim farkımız üç şey: (1) meteoroloji uzmanlığıyla kurulan girdiler (termal gecikme, ısı adası, kıyı etkisi, ET₀), (2) aynı tahmini hem tedarikçiye hem aboneye çevirmek, (3) hava ile müşteri kaybını birbirine bağlamak.

**32. Aydem ve Gediz zaten yapay zekâ kullanıyor.**
→ Evet, örneğin çağrı merkezinde ayda yaklaşık 100 bin çağrıyı ses analiziyle inceliyorlar. MetrOtoM onu tamamlıyor: fatura kaynaklı çağrıyı fatura gelmeden önlemeye çalışıyor.

**33. Neden siz?**
→ Üç meteoroloji mühendisliği ve bir yazılım mühendisliği öğrencisiyiz. Havanın tüketimi nasıl etkilediğini fiziksel olarak açıklayabilen ve bunu çalışan bir sisteme dökebilen bir ekibiz. Ön test analizlerini açık verilerle yaptık ve herkese açık yayımladık; çalışan bir canlı demomuz var: [sayko89.github.io/MetrOtoM](https://sayko89.github.io/MetrOtoM/).

**34. 12 aylık veriyle bu sonuçlara güvenilir mi?**
→ Aylık analizler ön bulgu; bunu açıkça söylüyoruz. Saatlik test ise binlerce saat üzerinde (Mart–Aralık 2024, 7.344 saat) ve iki ayrı hava kaynağıyla tutarlı.

**35. Bunu şu an çalışırken görebilir miyiz?**
→ Evet: [sayko89.github.io/MetrOtoM](https://sayko89.github.io/MetrOtoM/). Sayfa güncel hava tahminini çekip önümüzdeki 48 saatin hava kaynaklı tüketim riskini tarayıcıda hesaplıyor. Canlı modelde güncel tüketim verisi olmadığı için gecikmeli tüketim yok; 2024–2025 verisiyle eğitildi, görmediği Ekim–Aralık 2025'te ortalama hatası %2,3. "Geçmişte doğrula" sekmesi 2024 ve 2025 sıcak dalgalarında ve 2024 soğuk havasında gerçekleşen tüketimle karşılaştırmayı gösteriyor.

**36. Ne zaman kâra geçersiniz?**
→ Temel senaryoda 2. yıl: gelir 4,7, gider 3,0 mn TL. 1. yıl gideri (1,34 mn TL) BİGG ile karşılanıyor; ayda ~112 bin TL harcamayla 12 ay pist.

**37. Yatırım sizi hangi ölçülebilir hedefe götürecek?**
→ 2. ayda veri akışı; 8. ayda yaz dahil pilotta yanlış tahmin bedelinde en az %10 düşüş; 12. ayda Aydem + Gediz ile ilk ücretli lisans.

**38. Kodunuz açıksa neyi satıyorsunuz?**
→ Açık olan, şeffaflık için ön test analizleri. Satılan ürün ayrı: şirket verisiyle eğitilen model, bölgeye özel öznitelik kütüphanesi, API ve işletme hizmeti.


**39. Aylık veride modeliniz "geçen yılın aynı ayı"ndan iyi mi?**
→ Hayır, ve bunu kendimiz test ettik [Analiz 18]. Beş ilin aylık tüketiminde 2026'yı hiç görmeden tahmin ettiğimizde hava bilgisi 15 il-segmentin yalnız 5'inde naif tahmini geçti. Aylık faturalanan veride tarife artışı, abone sayısı ve okuma takvimi havadan baskın. Değerimiz aylık toplamda değil, sıcak dalgasının hangi gün ve saatte geleceğini önceden görmekte; bunu kanıtlamak için pilotta saatlik veri istiyoruz.

**40. Akıllı sayacı olmayan mesken abonesi profille uzlaştırılıyor; o zaman saatlik tahmin dengesizliği nasıl azaltır?**
→ Haklı bir soru. Resmî profil katsayıları sıcaklıkla ilişkisiz (GDZ ve ADM 2025 günlük katsayıları ile günlük sıcaklık arasında korelasyon ≈ 0) [Analiz 19]; profilli abonede uzlaştırılan saatlik tüketim "aylık okuma × profil" olduğundan sıcak günün saatlik sapması dengesizliğe doğrudan yansımıyor. Bu abonelerde katkımız ay toplamını ve abone tarafını (bildirim, fatura şoku, itiraz) iyileştirmek. Saatlik dengesizlik kazancı saatlik ölçülen abonelerde (OSOS, büyük ticarethane, sulama) geçerli ve akıllı sayaç yaygınlaştıkça büyüyor. Portföyün ne kadarının saatlik uzlaştırıldığını pilot görüşmesinde soruyoruz.


**41. Aynı tahmin iki tarafa hizmet ediyorsa çıkarlar çatışmaz mı?**
→ Çatışabilirdi, üç yerde önlem aldık. (1) Bildirim tüketimi değiştirince perakendecinin tahmini yanılmasın diye beklenen etkiyi pozisyondan düşüyoruz (kapalı döngü, `canli/dongu.py`); bugünkü erişimde etkisi küçük, asıl işi pilotta ölçülen tepkiyi modele geri vermek. (2) Uyarı penceresini 13–18'den 18–22'ye aldık: yazın öğleden sonra güneş yüzünden ucuz, akşam pahalı; 18–22 üç zamanlı tarifenin puantı olduğu için abonenin faturası da düşüyor, iki taraf aynı yönde kazanıyor [Analiz 21]. (3) Haftada 2 bildirim hakkını sıcak günler arasında ertesi günün fiyatı en yüksek olana harcıyoruz; bu, sıcaklığa göre seçmekten MWh başına %18 daha değerli. Tek zamanlı abonede fatura etkisi olmadığını biliyoruz; ona yıllık sınır uyarısı ve kampanya/puan.

**42. Profilli mesken abonede saatlik kazanç yoksa abone bildirimi perakendeciye ne kazandırır?**
→ Çağrı tasarrufu küçük, abartmıyoruz: iki şirket 2025'te 17.818 fatura itirazı aldı, uyarılar bunu kontrol gruplu çalışmada %15 azaltıyor; %20 erişimle yılda birkaç yüz itiraz [Analiz 22]. Asıl değer iki yerde: itirazların yaz zirvesi (ticari kalite göstergeleri EPDK'ya raporlanıyor) ve 2027'de 3.000 kWh sınırıyla tedarikçi seçebilir hale gelecek yüksek tüketimli aboneyi elde tutmak. İkisinin TL değerini pilotta şirket verisiyle ölçeceğiz. Görevli portföyün üçte ikisi mesken olduğu için bu değer küçük değil [Analiz 20].


**43. Bildirimler tüketim davranışını gerçekten değiştirir mi, abone bildirim yorgunluğuna düşmez mi?**
→ Etkiyi ihtiyatlı varsaydık: abonelerin yalnız %3'ü uyup akşam tüketimini %5–8 azaltsa (ortalama %0,15–0,24; literatürde uyarı alan tüm hanelerde ölçülen etki %3,8), yazın 37 bildirim gününde 348–556 MWh daha az tüketim, abonelerin faturasında yılda 1,1–2,2 mn TL ve 80–118 önlenen fatura itirazı çıkıyor [Analiz 23]. Perakendeciye doğrudan fiyat değerini küçük bulduk ve öyle söylüyoruz. Yorgunluk için sabit kota yerine dinamik bütçe kurduk: risk eşiği aşılmadıkça bildirim yok, aynı gerekçeyle 48 saat bekleme, üç sessiz uyarıdan sonra ay sonuna kadar yalnız özet. 92 günlük gerçek 2024 yazında ve iki sıcak dalgalı stres testinde, %95 standart + %5 OSOS sayaçlı 1.000 abonede bildirimler %69–72 azaldı, uyan abonelerin sıcak bloklarının %99–100'ü yine yakalandı [Analiz 24]. 1 Ocak 2027'den itibaren mesken son kaynak limiti yıllık 3.000 kWh (EPDK, 30 Ekim 2026); %70 olasılık eşiği bu sınırı aşacak aboneleri yaz içinde yakalayamadığı için eşiği %50 yaptık, gerçek 2024 senaryosunda hepsi yaz sonuna 72 gün kala ve yanlış alarmsız uyarıldı. Aboneler sentetik; etkileşim ve tepki oranları pilotta ölçülecek.
 Toplam abone tasarrufunu tek rakamla vermiyoruz, çünkü bildirimin kaç aboneye ulaştığına bağlı: literatürdeki %3,8 etkiyle, ulaşma %5 ise yılda 1,4–1,7, %20 ise 5,7–6,9, %56 ise 16–19 mn TL [23]. İlk ölçeceğimiz şey ulaşma oranı.

**44. Projeniz neden başarısız olabilir? En riskli varsayımınız ne?**
→ Bütün varsayımlarımızı kanıt, sınama, eşik ve "tutmazsa" ile bir tabloda tutuyoruz ([varsayım kaydı](varsayim-kaydi.md)). En riskli üçü: perakendecinin ödeme isteği (henüz kanıt yok, ilk işimiz müşteri görüşmesi), bildirimin aboneye ulaşma oranı (abone tarafındaki kazanç bununla orantılı) ve pilot verisi. En sağlam olanı tahmin kazancı: iki yıl gerçek veriyle sınandı [27]. Şirketin portföyünde yazın dengesizlik maliyetinde en az −%5 çıkmazsa ve perakendecide niyet yoksa perakendeci tarafını bırakırız.

**45. Çift kullanımı tek bir örnekle gösterebilir misiniz?**
→ 25 Temmuz 2025. İki gün önceki tahmin İzmir'de 42,8°C gösteriyordu (gerçekleşen 41,5°C). Türkiye geneli 48 saatlik yanlış tahmin bedeli −%51 (46,5 → 22,6 mn TL) [27, 32]. Aynı sabah aboneye ertesi akşam 18–22 için uyarı gidiyor; o saatlerde PTF ve SMF tavanda (3.400 TL/MWh), yani abonenin azalttığı her kWh şirketin günün en pahalı saatindeki alımını azaltıyor. Aynı haftanın ilk üç günü kötü, hafta toplamı −%25; demoda hepsi açık.

**46. Projeniz ne kadar olgun? Kodunuz açıksa sizi ne koruyor?**
→ KTH hazırlık seviyeleriyle kendimizi değerlendirdik: teknoloji 4 (iki yıl gerçek veriyle geriye dönük test), müşteri 2 (ihtiyaç kamu verisiyle tanımlı, müşteri görüşmesi henüz yok), iş modeli kâğıt üzerinde 4, ekip 4, finansman 2 ([hazırlık seviyeleri](inovasyon-hazirlik-seviyeleri.md)). En büyük açığımız müşteri, bir sonraki işimiz teknik değil görüşme. Kodu bilerek açık tuttuk, çünkü kanıtın tekrar üretilebilir olması jüri için daha değerli. Korunacak olan kod değil: şirkete özel eğitilmiş model, şirket verisiyle yapılan kalibrasyon, veri entegrasyonu ve meteoroloji uzmanlığı. Bunlar pilotla birlikte gelir ve depoya girmez.

**47. Tasarrufunuz fiyat tavanına mı bağlı? Tavan değişirse ne olur?**
→ Hayır. Saatlerin 2025'te %32'sinde PTF ya da SMF tavanda, ama tahmin kazancımızın bu saatlerden gelen payı 2024'te %9, 2025'te sıfır. Tavanda iki fiyat birleştiği için açığın cezası küçülüyor; kazanç diğer saatlerden geliyor. Tavan %30 düşse kazanç bugünkünün %70–83'üne iner ama oransal azalma korunur; tavan yükselirse küçülmesi beklenmez [28].

**48. Bölgenin saatlik verisi yoksa bölgesel saatlik tahmini nasıl kuracaksınız?**
→ İl bazında aylık tüketim açık (EPİAŞ). Aylık toplamı saatlik hava ve takvimle saatlere bölüyoruz. Yöntemi saatlik gerçeğin bilindiği yerde, Türkiye genelinde sınadık: yalnız aylık toplamdan 2025'i geri kurunca yazın saatlik hata %3,3, sıcak günlerde %2,6; hava girmeyen takvim şablonunda %3,4 [29]. Bu yöntemin işlediğini gösterir, bölgenin şeklini değil; bölgesel doğrulama şirket verisiyle pilotta.

## 7. Uzman bakış açıları (10 Aralık geri bildirimi)

**49. (Enerji alım ekibi) "Benim ekibim zaten hava verisi kullanıyor; ben ne kazanırım?"**
→ Doğru soru, ve ön testimiz bunu henüz cevaplamıyor: karşılaştırmamız hava girdisiz bir modelle [27]. Sizin tahmininiz muhtemelen ondan iyi, yani gerçek kazanç daha küçük çıkabilir. Bu yüzden pilotta ana karşılaştırma sizin bugünkü tahmininiz: saatlik, gerçek tüketim, o anda bilinen net pozisyon ve döneme uygun uzlaştırma kurallarıyla; açık ve fazla pozisyon ayrı raporlanır. İlk adım canlı entegrasyon değil, 4 haftalık geriye dönük test; sonuç sizin tahmininizi geçmezse lisans konuşmayız.

**50. (Teknik mentor) "Her saat için 48 saat önceden mi tahmin ettiniz, yoksa tek seferde önümüzdeki 48 saati mi?"**
→ Ön testte her saat, o saat için 2 gün önce koşulmuş hava modelinin tahminini kullandı (Open-Meteo previous_day2); yani her saatte ~48 saatlik sabit ufuk. Bu, gerçek işletmedeki "her gün tek yayın anı, 1–48 saat ufuk" düzeninin birebir aynısı değil; yakın saatler bizde olduğundan zor test edildi. Pilotta yayın anını sabitliyoruz (örneğin 10:00) ve hatayı 1–24 ve 25–48 saat için ayrı veriyoruz [pilot protokolü].

**51. (Teknik mentor) "Canlı ekrandaki %80 aralığı gerçekten %80 mi?"**
→ Önceki sürümde değildi: ortalama %82 kapsıyordu ama Haziran'da %46; üstelik eski canlı model için ve zamana sıralı olmayan bir yöntemle kurulmuştu. Bugünkü canlı model için zamana sıralı yeniden kalibre ettik: 2025'in her ayı için bant yalnız önceki 12 ayın hatalarından kuruldu; ortalama kapsama %81, ama bayramlı Haziran'da hâlâ %53 [canli/aralik.py]. Test bir şeyi daha gösterdi: güncel tüketim girdisi olmayan canlı model tüketim artışını göremediği için seviyeyi 2025'te ortalama ~%3 düşük tahmin etti; bant bunu içeriyor. Pilotta şirketin güncel tüketim verisi gelince bu sapma kapanır; bayram günleri için ayrı düzeltme gerekir.

**52. (Meteoroloji mentoru) "Derece-saat, termal gecikme, MODIS ve ET₀'dan hangisi sonuca gerçekten katkı verdi?"**
→ En sade hava modelinden başlayıp grupları tek tek ekledik ve çıkardık, iki yıl ayrı [11, 31]. Yanlış tahmin bedelindeki düşüş (hava girdisiz modele göre): yalnız sıcaklık eklemek tüm dönemde 2024'te −%8,2, 2025'te −%14,4; en sıcak günlerde −%20,9 ve −%31,9. Yani kazancın çoğu sıcaklıktan geliyor. Konfor grubu (hissedilen sıcaklık, nem, derece-saat) iki yılda da küçük ama tutarlı katkı veriyor (sıcak günlerde 2024 −%22,7, 2025 −%34,7). Termal gecikme grubu tutarlı değil: 2024 tüm dönemde ~2 puan katkı, ama 2025'te ve iki yılın da sıcak günlerinde çıkarınca sonuç iyileşiyor. Bu yüzden pilotta sade modeli tam modelle birlikte raporlayacağız. MODIS yüzey sıcaklığı (İzmir'de yaz gecesi +1,7°C ısı adası) ve ET₀ / sulama bu modelde yok; ayrı araştırma bulgularımız ve bölgesel pilotta test edilecek.

**53. (Müşteri deneyimi) "Yüksek fatura ile tedarikçi değiştirme riskini nasıl ayırıyorsunuz?"**
→ Şu an ayırmıyoruz ve öyle iddia etmiyoruz. İlk sürümdeki liste yalnız "beklenen yüksek fatura riski": tüketimi geçmiş aylara göre belirgin artacak aboneler. Tedarikçi değiştirme tahmini için gerçek geçiş etiketleri ve doğrulama gerekir; pilot veri talebimizde var. Bildirimin etkisini rastgele kontrol grubuyla ölçeceğiz: 1.000 abone başına itiraz ve şikâyet, sayaç verisi olan grupta kWh değişimi (puant 17–22 ayrı).

**54. (Yatırım ve kurum içi sponsor) "Kim ödeyecek, ne kadar fayda elde edecek?"**
→ Ödeyen perakende şirketi; bütçe sahibi enerji alım ve portföy ekibi, çünkü fayda onların dengesizlik maliyetinde. Ön testte fayda MWh başına ≈1,8 TL (2025, Türkiye geneli, hava girdisiz modele göre) [27]; her 1 TWh saatlik portföy için yılda ≈1,8 mn TL. Gerçek rakamı pilotta sizin tahmininize ve portföyünüze göre ölçüyoruz; lisans fiyatını bu ölçülen faydayla konuşuyoruz. Abone bildirimi ikinci aşama, müşteri deneyimi ekibinin bütçesiyle ve itiraz göstergesiyle ölçülür.


## 8. Yatırımcı ve perakende jürisinin altı zor sorusu (sabah taslağı)

Kısa cevaplar ve eleştiri eşlemesi: [hakem-elestiri-esleme.md](hakem-elestiri-esleme.md). Özet: fiyat doğrulanmamış varsayım; pilot şirkete ücretsiz (BİGG / TENMAK TUGEP), gelir ölçülen kazançtan pay; veri için önce toplulaştırılmış geçmiş veri; ana kıyas şirketin mevcut tahmini (49); bildirim etkisi kontrol grubuyla; entegrasyon önce dosya, sonra tek test API'si; satış 6 ay gecikirse ~0,7 mn TL ek kaynak.


**55. "Vakaları nasıl seçtiniz? 25 Temmuz'u işinize geldiği için mi aldınız?"**
→ Sonuca bakmadan, kuralla [Analiz 32]. "Yazın en sıcak %20 günü": Haziran–Eylül günlük en yüksek ulusal hissedilen sıcaklığın üst %20'si (yılda 25 gün). En sıcak hafta: aynı sıcaklığın 7 günlük ortalaması en yüksek hafta, 23–29 Temmuz 2025 → −%35, ama ilk iki gün model daha kötüydü. 25–26 Temmuz bir karar örneği, kanıt değil: İzmir için 2 gün önceki tahminin yazın en yükseği (42,8°C). Muğla: büyük il, kıyı–iç iklim farkı, turizme duyarlı ticarethane [Analiz 25]. Kurallar kodda; herkes yeniden üretebilir.


**56. "Lisans bedeliniz ne kadar, nereden çıkardınız?"**
→ [Güncellendi: bkz. Q61–63; ücretli pilot ve kurulum kaldırıldı.] Hepsi tahmin, gerçek veriyle temellendireceğiz. Eski dört kalem: (1) ücretli pilot ~0,3 mn TL, tek sefer (pilot maliyetimiz kadar); (2) kurulum ve entegrasyon ~0,2 mn TL, şirket başı (2 kişi × 2 ay); (3) alım ekibi lisansı 0,3–0,5 TL/MWh/yıl — testte fayda ≈1,8 TL/MWh [27], bunun yaklaşık dörtte biri; Aydem + Gediz saatlik ölçülen ~5 TWh ile ~1,5–2,5 mn TL/yıl [30]; (4) abone bildirim modülü ~1 TL/aktif abone/yıl, 2. aşama. 2. yıl gelir tahmini 1,9–3,9 mn TL, gider 3,0 mn TL: başabaş sınırda. Önceki 4,7 mn TL (abone × 1 TL) varsayımını bu kalem bazlı tahminle değiştirdik.

**57. "Tasarrufu kim cebine koyuyor? Görevli tedarik şirketi maliyeti zaten tarifeye yansıtmıyor mu?"**
→ Segmente göre değişiyor. Ulusal tarifedeki aboneler için tarife EPDK'ca, maliyetleri karşılayacak şekilde belirleniyor; öngörülen ile gerçekleşen arasındaki farklar "düzeltme bileşeni" ile sonraki tarifelere yansıtılıyor (Elektrik Piyasası Tarifeler Yönetmeliği; Perakende Satış Tarifesinin Düzenlenmesi Hakkında Tebliğ, son değişiklik RG 20.12.2025/33113). Yani bu segmentte tasarrufun bir kısmı zamanla tüketiciye geçebilir; şirkete kalan payı bilmiyoruz, alım ekibine soracağız. Son kaynak tedarik tarifesinde (yüksek tüketim) tarife enerji tedarik maliyeti + makul kâr ile belirleniyor (SKTT Tebliği md. 5); serbest piyasada fiyat sözleşmeyle. Bu iki segmentte tahmin hatası şirketin marjını doğrudan etkiler. Bu yüzden lisansı faydanın ~¼'ü ile sınırlı tuttuk ve pilotta faydayı segment segment ölçeceğiz. Hukuki yorum değil; şirketin regülasyon ekibiyle doğrulanacak. Ayrıca tüketiciye geçen kısım da bir değer: tarife baskısını azaltır (kamu yararı argümanı).

**58. "Birim ekonominiz ne? Kaç müşteride başabaş?"**
→ Tahmin [Analiz 33]. Şirket başı: lisans %25 × 1,77 TL/MWh × 2,5 TWh ≈ 1,11 mn TL/yıl; hizmet maliyeti ≈ 0,42 mn TL (bulut 0,15 + yarım kişi destek 0,27) → katkı 0,69 mn TL, brüt marj ~%62. 2. yıl sabit gider ~2,16 mn TL → başabaş ~3,2 şirket ya da iki şirketle ~5,9 TWh. Duyarlılık (2. yıl net, kurulum dahil, bildirim hariç): %15 payda 3/5/8 TWh → −1,80/−1,27/−0,48; %25 → −1,27/−0,39/+0,94; %35 → −0,74/+0,50/+2,36 mn TL. Temel durumda iki şirketle bildirim modülü olmadan başabaş yok; bu yüzden "2. yılda sınırda" diyoruz. En hassas değişken fayda payı ve hacim; ikisini de pilot ölçecek.

**59. "Şirketleşince parayı nasıl kazanacaksınız, sizin cebinize ne girecek?"**
→ Tahmin [Analiz 33]. Para görevli tedarik şirketinden gelir (pilot, kurulum, lisans, 2. aşamada bildirim modülü); abone ücretsiz. Gelirden önce maaşlar ve bulut ödenir, kalan kâr. 1. yıl planlanan BİGG ile yarı zamanlı (kişi başı ~14 bin TL/ay işveren maliyeti). 2. yıl iki şirketle 4 kişi tam zamanlı (~45 bin TL/ay); kâr yok, başabaş sınırda. 3. yıl 6 kişi (~50 bin TL/ay); net: 3 şirket −1,38 / 4 şirket −0,08 / 6 şirket +1,70 mn TL; bildirim modülüyle (~1 mn TL) −0,38 / +0,92 / +2,70. Yani ilk iki yıl ekibe giren maaş; kâr 4. şirketle (bildirim modülüyle) gelir ve önce büyümeye gider. Türkiye'de 21 görevli tedarik şirketi var, Aydem ve Gediz ilk ikisi. Maaşlar işveren maliyetidir, net daha düşük.

**60. "Sulamaya odaklanmışsınız, toprak verisini neden almadınız? Veriyi nasıl seçtiniz?"**
→ Her veriyi önce test ettik, katkı yoksa eklemedik. Sulamaya odaklandık çünkü tüketimi Nisan'dan Temmuz'a ~6 kat artıyor [3], ET₀ (bitki su ihtiyacı) ile aylık r = 0,87 [10], portföyün %9'u, yazın %16'sı ve saatlik ölçülüyor [20]. Toprak nemini denedik: ET₀'ın üstüne açıklama katmadı (bir ayı dışarıda bırak R² 0,646 → 0,599–0,646) [16]; 12 aylık veriyle sınırlı, pilotta günlük sulama verisiyle yeniden test edeceğiz. Hazır topluluk tahminini de denedik, aralığı gerçek hatanın yarısı (fazla kesin) olduğu için ölçülmüş hatadan bant kurduk [16]. Termal gecikme 2024'te katkı verdi, 2025'te vermedi; sade ve tam modeli birlikte raporlayacağız [31]. Sanayiye odaklanmadık: havaya az duyarlı (+%5) ve %96'sı serbest piyasada [3, 20].

## 9. Üç mentorun ortak çerçevesi (10 Aralık öğleden sonra)

Murat Ödemiş, Ali Erhan Zalluhoğlu ve Elif Tunalı Çalışkan geri bildirimleriyle güncel cevaplar. Ayrıntı: [Analiz 33](../results/33_birim_ekonomisi.json). Eski cevaplarda (Q56, Q58, Q59) geçen "ücretli pilot", "kurulum" ve "lisans + kurulum" rakamlarının yerine bunlar geçerli.

**61. "Parayı nasıl kazanıyorsunuz? İki cümleyle."**
→ Elektrik alıp satan şirketlerin alım kararını hava verisiyle iyileştiriyoruz ve kazandırdığımız paradan pay alıyoruz. Yan gelirimiz abone hizmeti; şirket abone başına öder.

**62. "Pilot neden ücretsiz? 0,3 milyon pahalı değil miydi?"**
→ Evet, büyük bir şirket için ilk adımda pahalı bulundu; kaldırdık. Pilotu BİGG ve, Aydem ya da Gediz sanayi ortağı olursa, TENMAK TUGEP (Teknoloji ve Ürün Geliştirme Projeleri) desteğiyle yapıyoruz; TUGEP en az bir sanayi ortağı şartı arıyor. Şirketten para değil veri ve alım ekibinin zamanı istiyoruz. Ödeme ancak ölçülen kazanç çıkınca başlar.

**63. "Fiyatınız ne? Neden lisans değil?"**
→ Kullandıkça öde: ölçülen kazancın ~¼'ü, MWh başına 0,3–0,5 TL (tahmin). Aydem + Gediz ~5 TWh → ~1,5–2,5 mn TL/yıl. Kazanca bağlı olduğu için küçük şirket az, büyük çok öder; ölçeklenir. Kazanç yoksa ödeme yok, şirket için risk düşük.

**64. "Dengesizlik maliyeti tarifeye yansıyorsa şirketin faydası ne? Herkes zaten faturasını ödemek zorunda."**
→ Önce marj: son kaynak tedarik ve serbest piyasa segmentinde tahmin hatası doğrudan şirketin marjından çıkar; ulusal tarifede düzeltme bileşeniyle bir kısmı sonraki tarifelere geçer (Q57). Sonra abonenin hayat boyu değeri: memnun abone faturasını zamanında öder (tahsilat riski EPDK'nın tarife hesabında ayrı kalem), itiraz ve çağrı yükü azalır (17.818 itiraz, 2025), serbest tüketici olabilen abone ayrılmaz.

**65. "Sadece iki müşteriniz mi var? Yoğunlaşma riski?"**
→ Önce Aydem ve Gediz, çünkü kanıtı Ege'de üretiyoruz. Sonra diğer 19 görevli tedarik şirketi (EPDK: 21), serbest piyasadaki tedarikçiler ve sulama kooperatifleri. Santral sahipleri için üretim tahmini (elimizde panel üretim hesabı var, Analiz 15) ayrı ürün, ikinci pazar. Olası müşteriler (henüz görüşülmedi), metriklerimize göre: Dicle Elektrik (Türkiye'de sulamaya giden ~15 milyar kWh'in yaklaşık yarısı bu bölgede; ET₀), Meram Elektrik (Konya'da 298 sulama kooperatifi, 38.608 abone; ET₀), Enerjisa Toroslar (2024'te en yüksek tüketimli bölge, 36,9 TWh; sıcakta talep sert artıyor), CK Akdeniz (Antalya: sıcak, nem, otel klimaları; ticarethane), sulama kooperatifleri (pompa saati planlama).

**66. "Aboneye ne veriyorsunuz? Sıcağı zaten hissediyor."**
→ Akıl vermiyoruz. Şirketin uygulamasında otomatik: fatura tahmini (telefon kotası uyarısı gibi) ve 3.000 kWh sınır uyarısı. Abone bunu kendi hesaplayamaz. Apartman yönetimleri gibi merkezi sistemlerde etki daha büyük. Akıllı sayaçtan doğrudan telefona akış 2. aşama (sayaç verisi dağıtım şirketinde, KVKK; mesken sayaçları büyük ölçüde profilde [20]).

**67. "Gelecek planınız?"**
→ TÜBİTAK BİGG 1,35 mn TL ile şirket → TUGEP ile ücretsiz pilot (tek bölge, öneri Muğla) → 3–5 müşteri, TÜBİTAK 1832 (Dünya Bankası Türkiye Yeşil Sanayi Projesi) çağrısı, enerji hızlandırıcısı → gelir oluşunca melek yatırımcı. Şirket kurulunca KOSGEB; aynı gider iki destekten karşılanmaz. 1832 ve TUGEP açık çağrı ve şirket gerektirir; tarihleri henüz kontrol etmedik.

**68. "Yapay zekânız ne?"**
→ Makine öğrenmesi, XGBoost; iki gün önce yayımlanmış hava tahminiyle iki yıl test edildi [27]. Farkımız ekip: üç iklim bilimi ve meteoroloji mühendisi, bir yazılım mühendisi; sıcaklığın yanında hissedilen sıcaklık, nem, derece-saat ve sulama ihtiyacını (ET₀) katıyoruz, katkısı olmayanı (toprak nemi) eliyoruz [16, 31].

**69. "Sunumunuz sıcaklık odaklı; başka meteorolojik değişken kullanıyor musunuz?"**
→ Evet. Modelde: sıcaklık, hissedilen sıcaklık (sıcaklık, bağıl nem ve rüzgâr hızından), bağıl nem, güneş ışınımı, bulutluluk, soğutma ve ısıtma derece-saati, ısı birikimi. Etkinin çoğu sıcaklıktan gelir ama yalnız yaz değil: 2025 kışında (Aralık–Şubat) yanlış tahmin bedeli −%27,8, 2024 Aralık'ta −%43,5 [34]. Güneş ve bulut küçük ama olumlu katkı veriyor [31]. Rüzgâr hızını ayrı öznitelik olarak denedik, tutarsız çıktı (tüm yıl kötüleşti, kış ve sıcak günlerde biraz iyileşti), eklemedik [34]. Rüzgâr yönü ve yağış 2 gün önceki tahmin arşivimizde yok; İzmir'de imbat etkisi için pilotta ekleyeceğiz. Buharlaşma (ET₀) sulama modülünde; toprak nemi denenip elendi [16]. Ayrıntı: ek "Veri seçimi".

---

## Ezberlenecek 5 cevap

1. **"Ne satıyorsunuz, kime?"** → Enerji alım ve portföy ekibine erken uyarı ve karar desteği: 48 saat önceden riskli saatler ve TL etkisi. En güçlü kanıtımız, o gün gerçekten yayımlanmış hava tahminleriyle iki ayrı yılda hava girdili modelin girdisiz modeli yenmesi. Abone bildirimi ikinci aşama, müşteri deneyimi ekibiyle.
2. **"Gerçekten işe yarıyor mu?"** → 2 gün önceki gerçek hava tahminiyle iki yıl test ettik: yazın dengesizlik maliyeti 2024'te −%13,5, 2025'te −%21,9; en sıcak günlerde −%14 ve −%31 [27].
3. **"Neden 48 saat?"** → Pozisyon almak ve aboneye önlem alacak zaman bırakmak için.
4. **"En büyük sınırlılığınız?"** → Bölge bazlı saatlik veriye erişim; pilotun ilk işi bu.
5. **"En büyük değeriniz?"** → Sıcağı tahmin etmek değil, tahmini perakendecinin ve abonenin eylemine dönüştürmek.

**İş modeli, iki cümle:** *Elektrik alıp satan şirketlerin alım kararını hava verisiyle iyileştiriyoruz ve kazandırdığımız paradan pay alıyoruz. Yan gelirimiz abone hizmeti (fatura tahmini, sınır uyarısı); şirket abone başına öder.*
