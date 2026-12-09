"""Analiz 11 – Meteorolojik öznitelik gruplarının katkısı.

Soru: Kazanç "ham sıcaklık + ML"den mi geliyor, yoksa meteorolojik öznitelik mühendisliğinden mi?
Yöntem: Analiz 7'nin aynısı (haftalık yeniden eğitim, eğitim gerçekleşen havayla, test 2 gün önceki
gerçek tahminle, Mart–Aralık 2024). Öznitelik grupları kademeli eklenir; ayrıca tam modelden tek tek çıkarılır.
  G1 sıcaklık        : t (7 şehir + ağırlıklı ulusal)
  G2 konfor          : hissedilen sıcaklık, nem, soğutma/ısıtma derece-saati
  G3 termal gecikme  : 2 saat gecikmeli sıcaklık, 24 saatlik ortalama, 72 saatlik ısı birikimi
  G4 güneş ve bulut  : kısa dalga ışınım, bulutluluk
Çalışma süresi ~6 dk.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

kod = Path(__file__).with_name("07_tahminle_ontest.py").read_text()
exec(kod[:kod.index("res = obs.loc")])  # Analiz 7'nin veri, öznitelik ve backtest tanımları

def grup(*ekler):
    return [c for c in FW if any(c.endswith(e) for e in ekler)]
G = {"G1_sicaklik": [c for c in FW if c.endswith("_t")],
     "G2_konfor": grup("_at", "_rh", "_cdh", "_hdh"),
     "G3_termal_gecikme": grup("_t_lag2", "_t_24", "_cdh_72"),
     "G4_gunes_bulut": grup("_rad", "_cc")}
assert sorted(sum(G.values(), [])) == sorted(FW), set(FW) - set(sum(G.values(), []))

prev = pd.read_csv(RESULTS / "07_tahminle_tahminler.csv", parse_dates=["Tarih"]).set_index("Tarih")
res = prev[["y", "ptf", "smf", "nat_at", "A_takvim", "B_tahmin"]].copy()
varyant = {
    "A+G1": G["G1_sicaklik"],
    "A+G1+G2": G["G1_sicaklik"] + G["G2_konfor"],
    "A+G1+G2+G3": G["G1_sicaklik"] + G["G2_konfor"] + G["G3_termal_gecikme"],
    "tam-G3": [c for c in FW if c not in G["G3_termal_gecikme"]],
    "tam-G2": [c for c in FW if c not in G["G2_konfor"]],
}
for k, f in varyant.items():
    res[k] = backtest(FA + f, fc)
    print(k, "tamam", flush=True)
res.to_csv(RESULTS / "11_oznitelik_tahminler.csv")

def mape(a, p): return float(np.mean(np.abs(a - p) / a) * 100)
def dengesizlik(r, col):
    e = r.y - r[col]
    return float((e.clip(lower=0) * (np.maximum(r.ptf, r.smf) * 1.03 - r.ptf) + (-e).clip(lower=0) * (r.ptf - np.minimum(r.ptf, r.smf) * 0.97)).sum())
gunluk = res.nat_at.resample("D").max(); yaz = gunluk["2024-06-01":"2024-09-30"]; sicak = yaz[yaz >= yaz.quantile(.8)].index
segs = {"tum_test_mar_ara": res, "sicak_hava_dalgasi_gunleri": res[res.index.normalize().isin(sicak)]}
out = {"gruplar": {k: len(v) for k, v in G.items()}}
for n, r in segs.items():
    a = dengesizlik(r, "A_takvim")
    out[n] = {m: {"MAPE": round(mape(r.y, r[m]), 2), "dengesizlik_degisim_%": round((dengesizlik(r, m) / a - 1) * 100, 1)}
              for m in ["A_takvim", "A+G1", "A+G1+G2", "A+G1+G2+G3", "B_tahmin", "tam-G3", "tam-G2"]}
json.dump(out, open(RESULTS / "11_oznitelik_katkisi.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
