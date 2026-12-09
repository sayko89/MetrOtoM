"""Analiz 12 – Ön test sonuçlarının güven aralığı (günlük blok bootstrap).

Saatlik hatalar birbirine bağlı olduğu için günler yerine konarak yeniden örneklenir (2.000 tekrar).
Girdi: Analiz 11'in tahminleri (A_takvim, B_tahmin ve öznitelik varyantları).
"""
import json
import numpy as np
import pandas as pd
from ortak import RESULTS

r = pd.read_csv(RESULTS / "11_oznitelik_tahminler.csv", parse_dates=["Tarih"]).set_index("Tarih")
M = ["B_tahmin", "A+G1", "A+G1+G2", "A+G1+G2+G3", "tam-G3"]
def maliyet(col):
    e = r.y - r[col]
    return e.clip(lower=0) * (np.maximum(r.ptf, r.smf) * 1.03 - r.ptf) + (-e).clip(lower=0) * (r.ptf - np.minimum(r.ptf, r.smf) * 0.97)
g = pd.DataFrame({c: maliyet(c) for c in ["A_takvim"] + M}).resample("D").sum()
g = g[g.A_takvim > 0]
gun_at = r.nat_at.resample("D").max(); yaz = gun_at["2024-06-01":"2024-09-30"]; sicak = yaz[yaz >= yaz.quantile(.8)].index
rng = np.random.default_rng(42)
def boot(d, a="A_takvim", b="B_tahmin", n=2000):
    A, B = d[a].values, d[b].values
    i = rng.integers(0, len(d), (n, len(d)))
    s = (B[i].sum(1) / A[i].sum(1) - 1) * 100
    return {"nokta_%": round((B.sum() / A.sum() - 1) * 100, 1), "ga95_%": [round(float(np.percentile(s, 2.5)), 1), round(float(np.percentile(s, 97.5)), 1)],
            "sifirdan_kucuk_olasilik": round(float((s < 0).mean()), 3), "gun": len(d)}
out = {}
for ad, d in {"tum_test_mar_ara": g, "sicak_hava_dalgasi_gunleri": g[g.index.isin(sicak)]}.items():
    out[ad] = {m: boot(d, b=m) for m in M}
    out[ad]["termal_gecikme_katkisi(tam-G3 → tam)"] = boot(d, a="tam-G3", b="B_tahmin")
json.dump(out, open(RESULTS / "12_guven_araligi.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
