# Bildirim katılımı: literatür ve optimizasyon (Analiz 23 eki)

Analiz 23 katılımı "abonelerin %1/%3/%6'sı uyar, uyan %5–8 azaltır" diye modelliyor. Literatür etkiyi farklı ölçüyor:
**bildirimi alan herkesteki ortalama etki (ITT)**. Doğru çarpım şu: **erişim (bildirimi gerçekten alan abone payı) × ITT**.
Bu notta literatürü taradık, Analiz 23'e bir kalibrasyon bloğu ekledik ve etkiyi büyütmek için beş kaldıraç çıkardık.

## Literatür ne diyor

| # | Çalışma | Tasarım | Bulgu |
|---|---|---|---|
| 1 | Brandon, List, Metcalfe, Price, Rundhammer (2019, PNAS) | Opower, 42.100 hane, randomize | Zirve raporu zirve olayında tüketimi %3,8, aylık rapor %2,1 azalttı |
| 2 | ACEEE 2026 bildirisi, Kaliforniya belediye şirketi | 313.417 zamanlı tarifeli abone, RCT, 2025 | Zirve odaklı raporlar zirvede %1,36–1,51 azaltma; maliyet çerçevesi ek etki yaratmadı |
| 3 | Bailey, Brown, Shaffer, Wolak (2025) | ~1.000 hane, 17 ay, olay zamanı hane bazında randomize | Merkezi kontrol %27, uygulama/manuel %6; bir düğmeye basmak gerekmesi tepkiyi 6 kat değiştiriyor |
| 4 | Ito, Ida, Tanaka (2018, AEJ: Policy) | ~700 hane, Japonya | Ahlaki çağrının etkisi tekrarla sönüyor, araya yeterli zaman girince geri geliyor; ekonomik teşvik daha büyük ve kalıcı |
| 5 | Fowlie, Wolfram ve ark. (2021, REStud), SMUD | Opt-in ve opt-out RCT | Varsayılan olarak programa alınanların %90'dan fazlası kaldı; bunların tepkisi gönüllülerin yaklaşık yarısı, ama katılım çok yüksek olduğundan toplam etki daha büyük |
| 6 | Knittel ve Stolper (2021, AEA P&P) | Ev enerji raporları, causal forest | Hedefleme net faydayı %12–120 artırıyor; en güçlü belirleyici tedaviden önceki tüketim; düşük tüketimlilerde "bumerang" (artış) |
| 7 | Jessoe ve Rapson (2014, AER) | Kritik zirve fiyatı + ev içi ekran | Bilgi, fiyat değişiminin fark edilmesini artırıyor |
| 8 | J.D. Power 2023; E Source | Anket | ABD'de abonelerin %56'sı şirketin uygulamasını kullanıyor (2022'de %38); daha eski E Source ölçümünde indirme %4–7 |

## Fark ettiklerimiz ve ekledikleri­miz

1. **Fark ettik:** Literatür etkiyi "bildirimi alan herkes" üzerinden veriyor; bizim "%3 katılım × %5–8 tepki" ortalaması %0,15–0,24'e denk. %20 erişimle literatür %0,28–0,76 veriyor [1, 2]. Gerçekçi senaryomuz literatürün alt ucunda.
   **Ekledik:** Analiz 23'e `literatur_kalibrasyonu` bloğu: erişim (%5, %20, %56) × ITT (%1,4, %3,8, %6). %20 × %3,8'de yazlık abone tasarrufu 5,7–6,9 mn TL; sunumdaki %3 katılım senaryosu (1,1–2,2 mn TL) bilerek ihtiyatlı.
2. **Fark ettik:** Asıl belirsizlik tepki değil erişim: uygulamayı kullanan ve bildirim izni veren abone payı [8]. Varsayılan seçenek katılımı onlarca puan değiştiriyor [5].
   **Ekledik (kaldıraç 1):** Bildirim varsayılan açık (opt-out) önerisi; uygulama yoksa SMS. Ticari ileti / bilgilendirme ayrımı KVKK ve İYS açısından şirketin hukuk ekibiyle kontrol edilecek. Pilotta ilk ölçülecek büyüklük erişim.
3. **Fark ettik:** Abonenin bir şey yapması gerekince tepki birkaç kat düşüyor [3].
   **Ekledik (kaldıraç 2):** Tek dokunuş: bildirimde "akşam 18–22 klimayı 26°C'ye al" gibi tek eylem ve "yaptım" düğmesi (aynı zamanda soğuma kuralının etkileşim sinyali, Analiz 24). İleride akıllı priz/klima entegrasyonu en büyük kaldıraç; bugün iddia etmiyoruz.
4. **Fark ettik:** Yalnız ahlaki çağrı tekrarla sönüyor; ekonomik teşvik büyük ve kalıcı [4]. Maliyet çerçevesi tek başına ek etki yaratmayabilir [2].
   **Ekledik (kaldıraç 3):** Her bildirimde kişisel kWh ve TL karşılığı, mümkünse küçük bir ödül (puan, kampanya) — şirketin kararı; bildirimler arası boşluk dinamik bütçeyle (48 saat, soğuma).
5. **Fark ettik:** Etki abonelere eşit dağılmıyor; yüksek tüketimliler çok, düşükler hiç ya da ters tepki veriyor [6].
   **Ekledik (kaldıraç 4):** Hedefleme: 3.000 kWh sınırına yakınlar ve yüksek klima yükü olanlar önce; düşük tüketimliye karşılaştırmalı mesaj gönderilmez (bumerang riski). Pilotta tepki heterojenliği ölçülüp hedefleme modeli kurulacak.
6. **Fark ettik:** Bilgi fiyat sinyalini güçlendiriyor [7]; üç zamanlı abonede puant 17–22 zaten pahalı.
   **Ekledik (kaldıraç 5):** Üç zamanlı abonelere öncelik ve mesajda puant fiyatı (Analiz 21: 18–22 penceresi).

## Pilotta nasıl ölçülür

Erişim (bildirim izni ve açılma), ITT (kontrol grubuna göre 18–22 tüketim farkı), katılım (yaptım düğmesi / OSOS'ta ölçülen kayma) ayrı ayrı. Hedefleme ve ödül varyantları rastgele kollara ayrılır; sonuçlar Analiz 23'ün parametrelerinin yerine geçer.

## Kaynaklar

1. Brandon A., List J.A., Metcalfe R.D., Price M.K., Rundhammer F. (2019). Testing for crowd out in social nudges. PNAS. https://pmc.ncbi.nlm.nih.gov/articles/PMC6431171
2. ACEEE Summer Study 2026, Peak-Focused Home Energy Reports. https://www.aceee.org/sites/default/files/proceedings/ssb26/pdfs/247_0959_1434_001116.pdf
3. Bailey M.R., Brown D.P., Shaffer B., Wolak F.A. (2025). Take the Load Off: Effort and Technology as Determinants of Electricity Demand Response. NBER w33836. https://www.nber.org/system/files/working_papers/w33836/w33836.pdf
4. Ito K., Ida T., Tanaka M. (2018). Moral Suasion and Economic Incentives. AEJ: Economic Policy 10(1). https://doi.org/10.1257/pol.20160093
5. Fowlie M., Wolfram C. ve ark. (2021). Default Effects and Follow-On Behaviour. Review of Economic Studies 88(6). https://doi.org/10.1093/restud/rdab018
6. Knittel C.R., Stolper S. (2021). Machine Learning about Treatment Effect Heterogeneity. AEA Papers and Proceedings 111. https://doi.org/10.1257/pandp.20211090
7. Jessoe K., Rapson D. (2014). Knowledge Is (Less) Power. American Economic Review 104(4). https://doi.org/10.1257/aer.104.4.1417
8. J.D. Power 2023 U.S. Utility Digital Experience Study; E Source mobil uygulama notu. https://www.jdpower.com/business/press-releases/2023-us-utility-digital-experience-study
