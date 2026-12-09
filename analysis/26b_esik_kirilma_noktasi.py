"""Analiz 26b – Derece-saat eşiğini tüm yılın kırılma noktasından seçmek.

Analiz 26'da yalnız yaz verisinde korelasyon, eşik düştükçe hep arttı (18 °C sınırına dayandı): yazın neredeyse
her saat eşiğin üstünde olduğundan derece-saat hissedilen sıcaklığın doğrusal bir kopyasına dönüşüyor ve
korelasyon "konfor noktası"nı bulamıyor. Doğru yöntem tüm yılın kırılma noktası (change-point) regresyonu:
günlük tüketim artığı = a + b·Σ max(0, AT − e_soğutma) + c·Σ max(0, e_ısıtma − T); iki eşik ızgarada
aranır, hata kareler toplamını en küçük yapan çift seçilir. Kırılma noktası için bir tam yıl gerekir; sonuç 2024'ün
tamamından gelir ve betimseldir (ön testteki model doğruluğu eşiğe duyarsız, bkz. Analiz 26).
"""
import json
import numpy as np
import pandas as pd
from ortak import RESULTS, hava, epias_saatlik

W = {"istanbul": .45, "ankara": .2, "izmir": .15, "manisa": .05, "aydin": .05, "denizli": .05, "bodrum": .05}
df = epias_saatlik(); idx = df.index
h = {c: hava(c).reindex(idx) for c in W}
e_ = lambda d: d.rh / 100 * 6.105 * np.exp(17.27 * d.t / (237.7 + d.t))
at = sum(w * (h[c].t + 0.33 * e_(h[c]) - 0.70 * h[c].ws / 3.6 - 4.0) for c, w in W.items())
t = sum(w * h[c].t for c, w in W.items())
bayram = pd.to_datetime(["2024-01-01", "2024-04-23", "2024-05-01", "2024-05-19", "2024-07-15", "2024-08-30", "2024-10-29",
                         "2024-04-08", "2024-04-09", "2024-04-13", "2024-04-14", "2024-06-15", "2024-06-20", "2024-06-21",
                         "2024-10-28", "2024-12-31"] + [f"2024-04-{d:02d}" for d in range(10, 13)] + [f"2024-06-{d}" for d in range(16, 20)])
g = df.y.resample("D").mean(); g = g[~g.index.isin(bayram)]
art = g - g.groupby(g.index.dayofweek).transform("mean")
sonuc = []
for es in range(16, 29):
    cdh = (at - es).clip(lower=0).resample("D").sum().reindex(art.index)
    for eh in range(8, 24):
        hdh = (eh - t).clip(lower=0).resample("D").sum().reindex(art.index)
        X = np.column_stack([np.ones(len(art)), cdh, hdh])
        beta, *_ = np.linalg.lstsq(X, art.values, rcond=None)
        sse = float(((art.values - X @ beta) ** 2).sum())
        sonuc.append((es, eh, sse, 1 - sse / float(((art - art.mean()) ** 2).sum())))
s = pd.DataFrame(sonuc, columns=["sogutma", "isitma", "sse", "R2"])
best = s.loc[s.sse.idxmin()]
prof = s[s.isitma == best.isitma].set_index("sogutma").R2.round(4).to_dict()
out = {"en_iyi_sogutma_esigi_C": int(best.sogutma), "en_iyi_isitma_esigi_C": int(best.isitma), "R2": round(float(best.R2), 3),
       "sogutma_esigi_profili_R2": {int(k): v for k, v in prof.items()},
       "not": "Günlük, haftanın günü etkisi çıkarılmış ulusal tüketim, 2024, bayramlar hariç. Soğutma hissedilen sıcaklık, ısıtma kuru termometre."}
json.dump(out, open(RESULTS / "26b_esik_kirilma_noktasi.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
