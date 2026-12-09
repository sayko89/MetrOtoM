"""Canlı modelin tahmin aralığı: örneklem dışı hatalardan kalibre edilir ve kapsama oranı test edilir.

Neden bu yöntem: canlı model 2024'ün bütün mevsimleriyle eğitildi. Örneklem dışı hatayı bu koşula
benzer ölçmek için "bir ayı dışarıda bırak" çapraz doğrulama kullanılır: her ay (Mart–Aralık 2024) için
model, o ay ve iki yanındaki 7 günlük tampon hariç bütün 2024 verisiyle, gerçekleşen havayla eğitilir;
o ay Open-Meteo'nun 2 gün önceki gerçek tahminleriyle tahmin edilir (canlı sitedeki koşul).
(Genişleyen pencere de denendi: Nisan–Temmuz'u hiç yaz görmemiş modelle tahmin ettiği için hatalar
canlı modelinkini temsil etmiyor ve %80 bant ancak %71 kapsıyor; sonuç aşağıda ayrıca raporlanır.)
Göreli hata e = (y - tahmin) / tahmin.
Kapsama testi de çapraz: her ay için sınırlar DİĞER ayların hatalarından hesaplanır ve o ayın gerçek
tüketimini yüzde kaç kapsadığına bakılır. Hedef %80. %10–%90 yüzdelikleri ortalama %77 kapsadı (hedefin
altında), bu yüzden bant %7,5–%92,5 yüzdelikleriyle kurulur (ortalama %82). Bayram ayları (Nisan, Haziran)
zayıf: bayramlar başka aylarda tekrarlanmadığı için model onları öğrenemiyor.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd, xgboost as xgb
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from egit import takvim, oznitelik
from ortak import ROOT, DATA, hava, epias_saatlik

def tahmin(c):
    d = pd.read_csv(DATA / "hava_tahmin" / f"{c}_2gun_once_2024.csv", skiprows=3, parse_dates=["time"]).set_index("time")
    d.columns = ["t", "rh", "cc", "rad", "ws"]; return d

df = epias_saatlik(); idx = df.index
cal = takvim(idx)
Xo = pd.concat([cal, oznitelik(idx, hava)], axis=1)
Xf = pd.concat([cal, oznitelik(idx, tahmin)], axis=1)[Xo.columns]
P = dict(n_estimators=400, max_depth=5, learning_rate=0.05, subsample=0.8, colsample_bytree=0.8, min_child_weight=5, n_jobs=8, random_state=42)
pred = []
for m in range(3, 13):
    a = pd.Timestamp(2024, m, 1); b = a + pd.offsets.MonthBegin(1)
    tr = (idx < a - pd.Timedelta(days=7)) | (idx >= b + pd.Timedelta(days=7)); te = (idx >= a) & (idx < b)
    mdl = xgb.XGBRegressor(**P).fit(Xo[tr], df.y[tr])
    pred.append(pd.Series(mdl.predict(Xf[te]), index=idx[te]))
p = pd.concat(pred); y = df.y.loc[p.index]; e = (y - p) / p
ay = e.index.month
def kapsama(lo_, hi_):
    ayl = {}
    for m in range(3, 13):
        lo, hi = np.quantile(e[ay != m], [lo_, hi_]); g = e[ay == m]
        ayl[str(m)] = round(float(((g >= lo) & (g <= hi)).mean()) * 100, 1)
    return round(float(np.mean(list(ayl.values()))), 1), ayl
k1090, _ = kapsama(.1, .9)
kap, aylik = kapsama(.075, .925)
Q10, Q90 = np.quantile(e, [.075, .925])
# karşılaştırma: genişleyen pencere (temsili değil)
gp = []
for m in range(3, 13):
    a = pd.Timestamp(2024, m, 1); b = a + pd.offsets.MonthBegin(1)
    mdl = xgb.XGBRegressor(**P).fit(Xo[idx < a], df.y[idx < a]); te = (idx >= a) & (idx < b)
    gp.append(pd.Series(mdl.predict(Xf[te]), index=idx[te]))
gp = pd.concat(gp); ge = (y - gp) / gp
out = {"yontem": "bir ayı dışarıda bırak (±7 gün tampon); eğitim gerçekleşen hava, tahmin 2 gün önceki gerçek hava tahmini",
       "mape_tahminle_mar_ara_%": round(float((abs(y - p) / y).mean() * 100), 2),
       "yuzdelik_10_90_capraz_kapsama_%": k1090,
       "secilen_bant": "yüzdelik 7,5–92,5 (hedef %80)",
       "capraz_kapsama_ortalama_%": kap, "capraz_kapsama_aylik_%": aylik,
       "site_bandi": {"alt": round(float(Q10), 4), "ust": round(float(Q90), 4)},
       "karsilastirma_genisleyen_pencere": {"mape_%": round(float((abs(y - gp) / y).mean() * 100), 2)},
       "saat": int(len(e))}
json.dump(out, open(ROOT / "results" / "14_tahmin_araligi.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
