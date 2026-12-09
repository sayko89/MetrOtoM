"""Analiz 31 – Öznitelik gruplarının katkısı, ikinci yıl (2025).

Soru: Analiz 11'in 2024 bulgusu (sıcak günlerde en sade sıcaklık modeli tam modelden iyi; termal gecikme
grubunun katkısı belirsiz) 2025'te de geçerli mi?
Yöntem: Analiz 27'nin protokolü (haftalık yeniden eğitim, eğitim gerçekleşen havayla, test 2 gün önceki gerçek
tahminle), yalnız 2025 test haftaları. En sade hava modelinden başlayıp gruplar kademeli eklenir; tam modelden
tek tek çıkarılır. A_takvim ve B_tahmin (tam model) Analiz 27'den alınır.
  G1 sıcaklık        : t (7 şehir + ağırlıklı ulusal)
  G2 konfor          : hissedilen sıcaklık, nem, soğutma/ısıtma derece-saati
  G3 termal gecikme  : 2 saat gecikmeli sıcaklık, 24 saatlik ortalama, 72 saatlik ısı birikimi
  G4 güneş ve bulut  : kısa dalga ışınım, bulutluluk
MODIS yüzey sıcaklığı (Analiz 5) ve ET0 / sulama (Analiz 10) bu modelde yoktur: ayrı araştırma bulgularıdır.
"""
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd

kod = Path(__file__).with_name("27_iki_yil_ontest.py").read_text()
exec(kod[:kod.index("res = obs.loc")])
PARAMS["n_jobs"] = 2

def grup(*ekler):
    return [c for c in FW if any(c.endswith(e) for e in ekler)]
G = {"G1_sicaklik": [c for c in FW if c.endswith("_t")],
     "G2_konfor": grup("_at", "_rh", "_cdh", "_hdh"),
     "G3_termal_gecikme": grup("_t_lag2", "_t_24", "_cdh_72"),
     "G4_gunes_bulut": grup("_rad", "_cc")}
assert sorted(sum(G.values(), [])) == sorted(FW), set(FW) - set(sum(G.values(), []))

prev = pd.read_csv(RESULTS / "27_iki_yil_tahminler.csv", index_col=0, parse_dates=True)
res = prev.loc[prev.index >= "2025-01-01", ["y", "ptf", "smf", "nat_at", "A_takvim", "B_tahmin"]].copy()
varyant = {
    "A+G1": G["G1_sicaklik"],
    "A+G1+G2": G["G1_sicaklik"] + G["G2_konfor"],
    "A+G1+G2+G3": G["G1_sicaklik"] + G["G2_konfor"] + G["G3_termal_gecikme"],
    "tam-G3": [c for c in FW if c not in G["G3_termal_gecikme"]],
    "tam-G2": [c for c in FW if c not in G["G2_konfor"]],
}
PARCA = RESULTS / "31_parcalar"; PARCA.mkdir(exist_ok=True)  # ara kayıt: oturum yeniden başlarsa kalan varyantlardan devam
for k, f in varyant.items():
    dosya = PARCA / f"{k.replace('+', '_')}.csv"
    if dosya.exists():
        res[k] = pd.read_csv(dosya, index_col=0, parse_dates=True).iloc[:, 0]
    else:
        res[k] = backtest(FA + f, fc, start="2025-01-01")
        res[k].to_csv(dosya)
    print(k, "tamam", flush=True)
res.to_csv(RESULTS / "31_oznitelik_tahminler_2025.csv")

def dengesizlik(r, col):
    e = r.y - r[col]
    return float((e.clip(lower=0) * (np.maximum(r.ptf, r.smf) * 1.03 - r.ptf)
                  + (-e).clip(lower=0) * (r.ptf - np.minimum(r.ptf, r.smf) * 0.97)).sum())
def mape(a, p): return float(np.mean(np.abs(a - p) / a) * 100)
gun = res.nat_at.resample("D").max(); yaz = gun["2025-06-01":"2025-09-30"]; sicak = yaz[yaz >= yaz.quantile(.8)].index
segs = {"tum_test_2025": res, "yaz_haz_eyl": res[(res.index.month >= 6) & (res.index.month <= 9)],
        "sicak_gunler_yazin_en_sicak_%20": res[res.index.normalize().isin(sicak)]}
M = ["A_takvim", "A+G1", "A+G1+G2", "A+G1+G2+G3", "B_tahmin", "tam-G3", "tam-G2"]
out = {"gruplar": {k: len(v) for k, v in G.items()}}
for n, r in segs.items():
    a = dengesizlik(r, "A_takvim")
    out[n] = {m: {"MAPE": round(mape(r.y, r[m]), 2), "dengesizlik_degisim_%": round((dengesizlik(r, m) / a - 1) * 100, 1)} for m in M}
k11 = json.load(open(RESULTS / "11_oznitelik_katkisi.json"))
out["karsilastirma_2024_analiz11"] = {"tum_test": {m: k11["tum_test_mar_ara"][m]["dengesizlik_degisim_%"] for m in M},
                                      "sicak_gunler": {m: k11["sicak_hava_dalgasi_gunleri"][m]["dengesizlik_degisim_%"] for m in M}}
json.dump(out, open(RESULTS / "31_oznitelik_katkisi_2025.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
