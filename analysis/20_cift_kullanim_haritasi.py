"""Analiz 20 – Çift kullanım haritası: görevli portföyde hangi segmentte hangi taraf değer üretiyor?

Soru: MetrOtoM aynı tahminden iki çıktı üretiyor (perakendeciye pozisyon/dengesizlik, aboneye bildirim).
Bu iki değer her segmentte aynı ağırlıkta mı?

Veri: EPİAŞ il bazlı tüketim miktarları, 2025, tüketici türü kırılımı (data/epias_il/gorevli_portfoy_2025.csv).
Görevli portföy = serbest tüketici hakkı olmayan + hakkını kullanmayan (Aydem ve Gediz'in sattığı enerji).

Kurallar (mevzuat):
- Saatlik uzlaştırma uzaktan okunan sayaçla mümkün. EPDK Akıllı Sayaç Usul ve Esasları (RG 5.12.2025, yürürlük 1.3.2026):
  yıllık 10 MWh üzeri kullanım yerlerinin sayaçları Akıllı Sayaç PRO ile değişir; %70'i 1.1.2027'ye, tamamı 1.1.2028'e kadar.
- Saatlik okunmayan sayaçlar dağıtım şirketinin profil katsayısıyla uzlaştırılır; Analiz 19: bu katsayılar sıcaklıkla ilişkisiz.
- Mesken ortalaması yıllık ~5 MWh (10 MWh'nin altında) → mesken büyük ölçüde profille uzlaştırılmaya devam eder.
Segment başına tahmin: hangi tarafın değeri "yüksek / orta / düşük". Ticarethane ve sulamanın 10 MWh üzeri payı bilinmiyor;
pilot veri talebinde istendi.
"""
import json
import pandas as pd
from ortak import DATA, RESULTS

d = pd.read_csv(DATA / "epias_il" / "gorevli_portfoy_2025.csv")
d["gorevli"] = d.st_hakki_yok + d.st_kullanmayan
s = d.groupby("segment")[["serbest", "gorevli", "gorevli_tem_agu"]].sum()
s["gorevli_pay_yuzde"] = (s.gorevli / s.gorevli.sum() * 100).round(1)
s["yaz_pay_yuzde"] = (s.gorevli_tem_agu / s.gorevli_tem_agu.sum() * 100).round(1)
s["serbeste_gecmis_yuzde"] = (s.serbest / (s.serbest + s.gorevli) * 100).round(1)

DEGER = {
    "Mesken": {"uzlastirma": "çoğunlukla profil (yıllık ~5 MWh < 10 MWh)",
               "perakendeci_tarafi": "orta: saatlik dengesizlik değil, ay toplamı hacim tahmini; fatura itirazı ve çağrı yükünün azalması (Analiz 17, 22)",
               "abone_tarafi": "yüksek: fatura şoku uyarısı, 3.000 kWh sınırı (2027), risk günü bildirimi",
               "ana_cikti": "abone bildirimi + aylık hacim"},
    "Ticarethane": {"uzlastirma": "karışık: 10 MWh üzeri işletmeler PRO ile saatlik (2027–2028), küçükler profil; ticarethane hacminin %65'i zaten serbest piyasada, görevli kısım daha küçük işletmeler",
                    "perakendeci_tarafi": "yüksek (saatlik ölçülen kısımda): gün öncesi pozisyon ve dengesizlik",
                    "abone_tarafi": "orta: işletme için klima ve saat kaydırma; GES'li ise saatlik mahsuplaşma",
                    "ana_cikti": "ikisi birlikte"},
    "Tarımsal Sulama": {"uzlastirma": "karışık: büyük pompalar 10 MWh üzeri → PRO; yazın portföy payı ikiye katlanıyor",
                        "perakendeci_tarafi": "yüksek: yaz yükünün en oynak segmenti (Analiz 18: yıl içinde 3–12 kat)",
                        "abone_tarafi": "yüksek: ET0 ile sulama ihtiyacı, GES'li pompada saatlik mahsuplaşma (Senaryo 5)",
                        "ana_cikti": "ikisi birlikte, en güçlü çift kullanım"},
    "Aydınlatma": {"uzlastirma": "profil (genel aydınlatma akıllı sayaç kapsamı dışında)", "perakendeci_tarafi": "düşük", "abone_tarafi": "yok", "ana_cikti": "kapsam dışı"},
    "Sanayi": {"uzlastirma": "çoğu OSOS", "perakendeci_tarafi": "düşük: sanayinin %96'sı serbest piyasada, görevli portföyde küçük", "abone_tarafi": "düşük", "ana_cikti": "kapsam dışı"},
    "Diğer": {"uzlastirma": "-", "perakendeci_tarafi": "düşük", "abone_tarafi": "düşük", "ana_cikti": "kapsam dışı"},
}
out = {"gorevli_portfoy_TWh_2025": round(float(s.gorevli.sum() / 1e6), 2),
       "segmentler": {seg: {**{k: (float(v) if k.endswith("yuzde") else round(float(v) / 1e6, 2)) for k, v in s.loc[seg].items()}, **DEGER[seg]}
                      for seg in s.index},
       "sonuc": ("Görevli portföyün üçte ikisi mesken ve mesken büyük ölçüde profille uzlaştırılıyor; burada değer abone tarafında ve "
                 "ay toplamında. Her iki tarafın birlikte güçlü olduğu yer tarımsal sulama ve saatlik ölçülen ticarethane: "
                 "yıllık portföyün ~%30'u, Temmuz–Ağustos'ta ~%35'i. Çift kullanımı bu segmentlerle başlatmak, meskende abone tarafını öne almak gerekiyor."),
       "uyari": ("EPİAŞ hacmi, sürdürülebilirlik raporlarındaki emisyon/yoğunluk oranından türettiğimiz satış miktarından (Gediz ~7, Aydem ~2,8 TWh) "
                 "belirgin yüksek; tanım farkı (kayıp, kapsam) olabilir. Pazar büyüklüğü için EPİAŞ hacmini, şirket satışı için şirketin kendi rakamını kullanmalıyız."),
       "pilotta_ogrenilecek": "Ticarethane ve sulamada 10 MWh üzeri (saatlik ölçülen) hacmin payı; bu, saatlik dengesizlik kazancının uygulanacağı tabanı belirler."}
json.dump(out, open(RESULTS / "20_cift_kullanim_haritasi.json", "w"), ensure_ascii=False, indent=1)
print(s.to_string()); print(out["gorevli_portfoy_TWh_2025"])
