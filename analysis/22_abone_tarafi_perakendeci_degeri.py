"""Analiz 22 – Abone tarafındaki bildirim perakendeciye ne kazandırır?

Soru: Profilli meskende saatlik dengesizlik kazancı yok (Analiz 19, 20). O zaman aboneye giden fatura şoku uyarısının
perakendeciye değeri nereden gelir? Üç kanal: (a) fatura itirazı ve çağrı yükü, (b) ticari kalite yükümlülükleri,
(c) 2027'de yüksek tüketimli olacak abonelerin elde tutulması.

Veri:
- Gediz ve Aydem Perakende 12-B aylık ticari kalite göstergeleri 2025 (data/gediz, data/aydem): fatura ödeme itirazları 1+2,
  Tüketici Hizmetleri Merkezi başvuruları.
- Literatür, yüksek fatura uyarılarının "yüksek fatura" çağrılarına etkisi: kontrol gruplu bir çalışmada −%15 (Apogee 2021),
  vaka çalışmalarında −%19 (Mercury, Yeni Zelanda, 300 bin müşteri), −%22 (Eversource), −%38 (ABD güneydoğu, bir önceki
  yılın aynı çeyreğine göre). Vaka çalışmaları satıcı kaynaklı; ihtiyatlı olarak kontrol gruplu −%15 alt sınır, −%22 orta.
- Çağrı başı maliyet (yaklaşık): çağrı merkezi çalışanı ortalama aylık 37.300 TL (eleman.net 2026), işveren maliyeti ×1,5
  (varsayım), banka çağrı merkezlerinde ortalama konuşma 196 sn (TBB, Ekim–Aralık 2025) + 60 sn kayıt, %60 doluluk (varsayım).
  Fatura itirazı yalnız çağrı değil, inceleme süreci olduğundan bu maliyet alt sınırdır.
- 2027 mesken sınırı 3.000 kWh: Türkiye'de yaklaşık 6,5 milyon mesken abonesi (%14,7) yüksek tüketimli gruba geçecek (EPDK açıklaması,
  Yeni Asır 30.10.2026). Bu aboneler ikili anlaşmayla tedarikçi değiştirebilir; elde tutma görevli tedarikçi için değer.
"""
import json
import pandas as pd
from ortak import DATA, RESULTS

out = {"sirketler": {}}
for ad in ["gediz", "aydem"]:
    k = pd.read_csv(DATA / ad / "ticari_kalite_12B_aylik.csv")
    k["itiraz"] = k.fatura_odeme_itirazi_1 + k.fatura_odeme_itirazi_2
    y = k[k.yil == 2025].set_index("ay")
    taban = y.loc[[1, 2, 3, 4, 5, 10, 11, 12]].median()
    fazla = (y.loc[6:9] - taban).clip(lower=0).sum()
    out["sirketler"][ad] = {"itiraz_2025": int(y.itiraz.sum()), "itiraz_yaz_fazlasi_haz_eyl": int(fazla.itiraz),
                            "thm_basvuru_2025": int(y.thm_basvuru.sum()), "thm_yaz_fazlasi": int(fazla.thm_basvuru)}
itiraz = sum(v["itiraz_2025"] for v in out["sirketler"].values())
yaz = sum(v["itiraz_yaz_fazlasi_haz_eyl"] for v in out["sirketler"].values())
cagri_basi = 37300 * 1.5 / (8 * 3600 * 22 * 0.60 / (196 + 60))
out["toplam"] = {"itiraz_2025": itiraz, "itiraz_yaz_fazlasi": yaz, "yaz_fazlasinin_yillik_payi_yuzde": round(yaz / itiraz * 100, 1)}
out["cagri_basi_maliyet_TL_yaklasik"] = round(cagri_basi)
out["senaryolar"] = {}
for erisim in [0.20, 1.0]:
    for etki in [0.15, 0.22]:
        n = itiraz * etki * erisim
        out["senaryolar"][f"erisim_{int(erisim*100)}_etki_{int(etki*100)}"] = {"onlenen_itiraz_yil": round(n), "cagri_maliyeti_TL_alt_sinir": round(n * cagri_basi)}
out["sonuc"] = ("Çağrı ve itiraz tasarrufu TL olarak küçük: bildirim alan abone payı %20 iken yılda ~530–780 itiraz, çağrı maliyeti olarak "
                "on binlerce TL. Yani abone tarafının perakendeciye asıl değeri çağrı merkezi maliyeti değil. Daha büyük iki kanal var: "
                "(1) itirazlar yazın yoğunlaşıyor (2025'te yıllık itirazların ~%15'i Haziran–Eylül fazlası) ve ticari kalite göstergeleri EPDK'ya "
                "raporlanıyor; (2) 2027'de 3.000 kWh sınırıyla yüksek tüketimliye geçen mesken aboneleri tedarikçi değiştirebilir hale geliyor; "
                "fatura şokunu önceden haber vermek elde tutmayı destekler. İkisinin TL değeri ancak şirket verisiyle (müşteri kaybı, itiraz "
                "işlem maliyeti) ölçülebilir; pilot veri talebinin Öncelik 3'ü bu.")
out["juride_soylenecek"] = ("Abone tarafının perakendeciye değerini abartmıyoruz: çağrı tasarrufu küçük. Değer, yaz itirazı zirvesini düzleştirmek ve "
                            "2027'de tedarikçi seçebilecek yüksek tüketimli aboneyi elde tutmak; ikisini pilotta kontrol grubuyla ölçeceğiz.")
json.dump(out, open(RESULTS / "22_abone_tarafi_perakendeci_degeri.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
