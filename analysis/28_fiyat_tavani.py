"""Analiz 28 – Fiyat tavanı: dengesizlik kazancımız tavana ne kadar bağlı?

Sorular:
  1. Tahmin kazancının (hava girdisiz model → MetrOtoM) ne kadarı PTF ya da SMF'nin tavanda olduğu saatlerden geliyor?
  2. Tavan düşürülürse kazanç ne olur? (fiyatlar yeni tavanda kırpılır)
  3. Tavan yükseltilirse? Tavansız fiyat bilinmediği için yalnız yönü söylenebilir (aşağıda).
Veri: Analiz 27 tahminleri (Mart 2024 – Aralık 2025, 2 gün önceki gerçek hava tahminiyle), EPİAŞ PTF ve SMF.
Tavan, verideki dönemsel en yüksek değer: 2.700 TL/MWh (Haziran 2024'e kadar), 3.000 (Temmuz 2024 – Mart 2025),
3.400 (Nisan 2025'ten). Dengesizlik maliyeti Analiz 7 ile aynı yaklaşık formül:
  açık (gerçek > tahmin): max(PTF, SMF)·1,03 − PTF;  fazla: PTF − min(PTF, SMF)·0,97  (TL/MWh)
Mekanizma: PTF ve SMF ikisi de tavandaysa açığın birim cezası yalnız %3'e iner; tavan, en pahalı saatlerde
fiyat farkını sıkıştırır.
"""
import json
import numpy as np
import pandas as pd
from ortak import RESULTS

r = pd.read_csv(RESULTS / "27_iki_yil_tahminler.csv", index_col=0, parse_dates=True)
tavan = pd.Series(np.where(r.index < "2024-07-01", 2700, np.where(r.index < "2025-04-01", 3000, 3400)), index=r.index)
assert (r.ptf <= tavan + 1e-6).all() and (r.smf <= tavan + 1e-6).all()


def maliyet(y, f, ptf, smf):
    e = y - f
    return np.where(e > 0, e * (np.maximum(ptf, smf) * 1.03 - ptf), -e * (ptf - np.minimum(ptf, smf) * 0.97))


def kazanc(d, ptf, smf):
    a = maliyet(d.y, d.A_takvim, ptf, smf).sum()
    b = maliyet(d.y, d.B_tahmin, ptf, smf).sum()
    return a, b


out = {"tavan_TL_MWh": {"2024-03..06": 2700, "2024-07..2025-03": 3000, "2025-04..": 3400}}
for ad, maske in {"2024": r.index.year == 2024, "2025": r.index.year == 2025,
                  "yaz_2024": (r.index.year == 2024) & r.index.month.isin([6, 7, 8, 9]),
                  "yaz_2025": (r.index.year == 2025) & r.index.month.isin([6, 7, 8, 9])}.items():
    d, t = r[maske], tavan[maske]
    ptf_t, smf_t, ikisi = d.ptf >= t - 1e-6, d.smf >= t - 1e-6, (d.ptf >= t - 1e-6) & (d.smf >= t - 1e-6)
    herhangi = ptf_t | smf_t
    ca = maliyet(d.y, d.A_takvim, d.ptf, d.smf); cb = maliyet(d.y, d.B_tahmin, d.ptf, d.smf)
    kaz = ca - cb
    blok = {"saat": int(len(d)),
            "tavanda_saat_payi_%": {"PTF": round(ptf_t.mean() * 100, 1), "SMF": round(smf_t.mean() * 100, 1),
                                     "ikisi_birden": round(ikisi.mean() * 100, 1), "herhangi": round(herhangi.mean() * 100, 1)},
            "kazanc_mn_TL": round(kaz.sum() / 1e6, 1),
            "kazanc_degisim_%": round((cb.sum() / ca.sum() - 1) * 100, 1),
            "kazancin_tavan_saatlerinden_payi_%": round(kaz[herhangi.values].sum() / kaz.sum() * 100, 1),
            "tavan_saatlerinde_birim_maliyet_TL_MWh": round(float(ca[herhangi.values].sum() / np.abs(d.y - d.A_takvim)[herhangi].sum()), 0),
            "diger_saatlerde_birim_maliyet_TL_MWh": round(float(ca[~herhangi.values].sum() / np.abs(d.y - d.A_takvim)[~herhangi].sum()), 0)}
    senaryo = {}
    for k in (0.9, 0.8, 0.7):
        yt = t * k
        p2, s2 = np.minimum(d.ptf, yt), np.minimum(d.smf, yt)
        a, b = kazanc(d, p2, s2)
        senaryo[f"tavan_x{k}"] = {"kazanc_mn_TL": round((a - b) / 1e6, 1), "kazanc_degisim_%": round((b / a - 1) * 100, 1),
                                 "kazanc_bugune_gore_%": round((a - b) / kaz.sum() * 100, 0)}
    blok["tavan_dusurulurse"] = senaryo
    out[ad] = blok
out["tavan_yukseltilirse"] = ("Tavansız fiyat bilinmiyor. Tavanda kırpılan saatlerde gerçek PTF ve SMF en az tavan kadar olurdu; "
                              "SMF PTF'den ayrışabilir ve açığın birim cezası %3'ün üstüne çıkar. Bu yüzden tavan yükselirse "
                              "tahmin kazancının küçülmesi beklenmez; bugünkü hesap bu yönde ihtiyatlıdır.")
out["sonuc"] = ("Kazanç tavana bağlı değil. Saatlerin 2024'te %15'inde, 2025'te %32'sinde PTF ya da SMF tavanda; ama tahmin "
                "kazancının 2024'te yalnız %9'u bu saatlerden geliyor, 2025'te bu saatlerin katkısı yok (−%6). Tavanda iki fiyat birleşince açığın birim "
                "maliyeti düşüyor (2025: tavan saatlerinde 250, diğer saatlerde 498 TL/MWh). Tavan %30 düşürülse kazanç "
                "bugünkünün %70'ine (2024) ve %83'üne (2025) iner, oransal azalma ise korunur (−%12, −%19). Tavan yükselirse "
                "kazancın küçülmesi beklenmez.")
json.dump(out, open(RESULTS / "28_fiyat_tavani.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
