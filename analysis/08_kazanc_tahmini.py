"""Analiz 8 – Kaba kazanç tahmini (varsayım).

Soru: Analiz 1b'deki dengesizlik maliyeti azalması, bir perakende portföyü için yılda kaç TL eder?
Yöntem:
  1) Analiz 1b'den (2 gün önceki gerçek hava tahmini) MWh başına yaklaşık dengesizlik maliyeti:
     model A (hava yok) ve model B_tahmin; fark = MWh başına tasarruf (2024 fiyatlarıyla).
  2) EPİAŞ il bazlı veriden İzmir'in 2025 tüketimi; serbest tüketici olmayan aboneler
     (ST hakkı bulunmayan + ST hakkını kullanmayan) görevli tedarik şirketinin (Gediz Perakende)
     portföyü için yaklaşık bir ölçü olarak alınır.
  3) Tahmini yıllık tasarruf = MWh başına tasarruf × bu tüketim.
Varsayımlar ve sınırlar: Hata oranı Türkiye geneli tüketimden ölçüldü; bölge bazlı hata daha yüksek
olacağından tahmin muhtemelen temkinlidir. Dengesizlik fiyatı %3 marjlı basit kuralla yaklaşık
hesaplandı. Fiyatlar 2024'e aittir. Gerçek değer pilotla ölçülmelidir.
Gereksinim: önce 07_tahminle_ontest.py çalıştırılmalı.
"""
import json
import numpy as np
import pandas as pd
from ortak import RESULTS, epias_il

r = pd.read_csv(RESULTS / "07_tahminle_tahminler.csv", index_col=0, parse_dates=True)


def dengesizlik(col):
    e = r.y - r[col]
    eksik = e.clip(lower=0) * (np.maximum(r.ptf, r.smf) * 1.03 - r.ptf)
    fazla = (-e).clip(lower=0) * (r.ptf - np.minimum(r.ptf, r.smf) * 0.97)
    return float((eksik + fazla).sum())


mwh = float(r.y.sum())
a_tl, b_tl = dengesizlik("A_takvim") / mwh, dengesizlik("B_tahmin") / mwh
d = epias_il()
iz = d[(d.il == "izmir") & (d.yil == 2025)]
gorevli = float((iz.st_hakki_yok + iz.st_kullanmayan).sum())
toplam = float(iz.toplam.sum())
out = {
    "MWh_basina_dengesizlik_TL_2024": {"A_hava_yok": round(a_tl, 2), "B_2gun_once_tahmin": round(b_tl, 2),
                                       "tasarruf": round(a_tl - b_tl, 2)},
    "izmir_2025_tuketim_TWh": {"toplam": round(toplam / 1e6, 2), "serbest_olmayan": round(gorevli / 1e6, 2)},
    "tahmini_yillik_tasarruf_milyon_TL": {"izmir_serbest_olmayan": round((a_tl - b_tl) * gorevli / 1e6, 1),
                                          "izmir_toplam": round((a_tl - b_tl) * toplam / 1e6, 1)},
    "not": "Kaba tahmin (varsayım): 2024 fiyatları, Türkiye geneli hata oranı, basitleştirilmiş dengesizlik kuralı.",
}
json.dump(out, open(RESULTS / "08_kazanc_tahmini.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
