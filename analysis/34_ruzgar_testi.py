"""Analiz 34 – Rüzgâr hızını doğrudan öznitelik olarak eklemek 2025'te katkı veriyor mu?

Bugünkü modelde rüzgâr hızı yalnız hissedilen sıcaklığın içinde (t, bağıl nem, rüzgâr). Burada 7 şehrin
2 gün önceki tahmin rüzgâr hızı (ws) ayrıca eklenir. Protokol Analiz 27/31 ile aynı (haftalık yeniden eğitim,
test 2 gün önceki gerçek tahminle, 2025). Rüzgâr yönü ve yağış 2 gün önceki tahmin dosyalarında yok; test edilmedi.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

kod = Path(__file__).with_name("27_iki_yil_ontest.py").read_text()
exec(kod[:kod.index("res = obs.loc")])
PARAMS["n_jobs"] = 2
WS = []
for c in SEHIRLER:
    obs[f"{c}_ws"] = hava(c)["ws"].reindex(obs.index)
    fc[f"{c}_ws"] = tahmin(c)["ws"].reindex(fc.index)
    WS.append(f"{c}_ws")
prev = pd.read_csv(RESULTS / "27_iki_yil_tahminler.csv", index_col=0, parse_dates=True)
res = prev.loc[prev.index >= "2025-01-01", ["y", "ptf", "smf", "nat_at", "A_takvim", "B_tahmin"]].copy()
res["B_tahmin_ws"] = backtest(FA + FW + WS, fc, start="2025-01-01")

def dengesizlik(r, col):
    e = r.y - r[col]
    return float((e.clip(lower=0) * (np.maximum(r.ptf, r.smf) * 1.03 - r.ptf)
                  + (-e).clip(lower=0) * (r.ptf - np.minimum(r.ptf, r.smf) * 0.97)).sum())
def mape(a, p): return float(np.mean(np.abs(a - p) / a) * 100)
gun = res.nat_at.resample("D").max(); yaz = gun["2025-06-01":"2025-09-30"]; sicak = yaz[yaz >= yaz.quantile(.8)].index
segs = {"tum_test_2025": res, "yaz_haz_eyl": res[(res.index.month >= 6) & (res.index.month <= 9)],
        "kis_ara_sub": res[(res.index.month <= 2) | (res.index.month == 12)],
        "sicak_gunler_yazin_en_sicak_%20": res[res.index.normalize().isin(sicak)]}
out = {"aciklama": "Analiz 34 – Rüzgâr hızını ayrı öznitelik olarak eklemek (2025)"}
for n, r in segs.items():
    a = dengesizlik(r, "A_takvim")
    out[n] = {m: {"MAPE": round(mape(r.y, r[m]), 2), "dengesizlik_degisim_%": round((dengesizlik(r, m) / a - 1) * 100, 1)}
              for m in ["A_takvim", "B_tahmin", "B_tahmin_ws"]}
json.dump(out, open(RESULTS / "34_ruzgar_testi.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))

# Ek: kış dönemi (Aralık–Şubat) katkısı, Analiz 27 tahminlerinden (sıcak dışı dönem kontrolü)
p27 = pd.read_csv(RESULTS / "27_iki_yil_tahminler.csv", index_col=0, parse_dates=True)
kis = {}
for y in (2024, 2025):
    s = p27[(p27.index.year == y) & ((p27.index.month <= 2) | (p27.index.month == 12))]
    kis[str(y)] = {"aylar": sorted(set(s.index.month)), "dengesizlik_degisim_%": round((dengesizlik(s, "B_tahmin") / dengesizlik(s, "A_takvim") - 1) * 100, 1)}
out["kis_mevsimi_analiz27"] = kis
json.dump(out, open(RESULTS / "34_ruzgar_testi.json", "w"), ensure_ascii=False, indent=1)
print(kis)
