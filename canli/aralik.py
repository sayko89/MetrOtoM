"""Canlı modelin %80 tahmin aralığı: zamana sıralı test ile kalibrasyon (2024–2025 canlı modeli).

Neden yeniden: önceki sürüm (rapor: results/14_tahmin_araligi.json, ilk hâli) canlı modelin yalnız 2024 verisiyle
eğitilmiş hâli için "bir ayı dışarıda bırak" çapraz doğrulamasıyla kurulmuştu; ortalama kapsama %82,1 iken Haziran
%46,1, Nisan %57,6 idi. Canlı model artık 2024–2025 verisiyle eğitiliyor (canli/egit.py), bu yüzden aralık
o modelin öznitelikleriyle ve gerçek kullanım sırasına uygun olarak yeniden kalibre edilir.

Yöntem (zamana sıralı, geleceği görmeden):
  1. Tahmin: Mart 2024 – Aralık 2025 her ay için model, o aydan 48 saat öncesine kadarki bütün veriyle
     (gerçekleşen havayla) eğitilir; o ay Open-Meteo'nun 2 gün önceki gerçek tahminleriyle tahmin edilir.
     Göreli hata e = (y - tahmin) / tahmin.
  2. Kalibrasyon: 2025'in her ayı için bant, yalnız o aydan ÖNCEKİ 12 ayın hatalarından hesaplanır;
     kapsama o ayın gerçekleşen tüketimi üzerinde ölçülür. (Bütün geçmişi kullanmak bandı gereksiz genişletiyor:
     2024'ün ilk aylarındaki model az mevsim görmüştü, hataları bugünkü modeli temsil etmiyor; ilk denemede
     %80 hedefli bant %94 kapsadı.)
  3. Seçim: hedef %80; yüzdelik çiftleri denenir, 2025 zamana sıralı kapsaması %80'e en yakın olan seçilir.
     Sitede kullanılan bant, seçilen yüzdeliklerin son 12 ayın (2025) hatalarından hesaplanan değeridir.
Sınırlama: bayram ayları (Nisan, Haziran) zayıf kalabilir; ay ay sonuç raporlanır.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd, xgboost as xgb
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from egit import takvim, oznitelik
from ortak import ROOT, DATA, hava, epias_saatlik_2yil

t25 = pd.read_csv(DATA / "hava_tahmin" / "tahmin_2gun_once_2025.csv", parse_dates=["time"])
def tahmin(c):
    a = pd.read_csv(DATA / "hava_tahmin" / f"{c}_2gun_once_2024.csv", skiprows=3, parse_dates=["time"]).set_index("time")
    a.columns = ["t", "rh", "cc", "rad", "ws"]
    b = t25[t25.sehir == c].set_index("time")[["t", "rh", "cc", "rad", "ws"]]
    return pd.concat([a, b]).sort_index()

df = epias_saatlik_2yil(); idx = df.index
cal = takvim(idx)
Xo = pd.concat([cal, oznitelik(idx, hava)], axis=1)
Xf = pd.concat([cal, oznitelik(idx, tahmin)], axis=1)[Xo.columns]
P = dict(n_estimators=400, max_depth=5, learning_rate=0.05, subsample=0.8, colsample_bytree=0.8, min_child_weight=5, n_jobs=2, random_state=42)
aylar = pd.date_range("2024-03-01", "2025-12-01", freq="MS")
ONB = ROOT / "results" / "14_aralik_tahminler.csv"
if ONB.exists():
    p = pd.read_csv(ONB, index_col=0, parse_dates=True).iloc[:, 0]
else:
  pred = []
  for a in aylar:
    b = a + pd.offsets.MonthBegin(1)
    tr = idx < a - pd.Timedelta(hours=48); te = (idx >= a) & (idx < b)
    mdl = xgb.XGBRegressor(**P).fit(Xo[tr], df.y[tr])
    pred.append(pd.Series(mdl.predict(Xf[te]), index=idx[te]))
    print(a.strftime("%Y-%m"), flush=True)
  p = pd.concat(pred).dropna(); p.rename("tahmin").to_csv(ONB)
p = p.dropna(); y = df.y.loc[p.index]; e = ((y - p) / p).dropna()
ayk = e.index.to_period("M")

def sirali(lo_, hi_):
    ayl = {}
    for a in aylar[aylar >= "2025-01-01"]:
        m = a.to_period("M"); once = e[(ayk < m) & (ayk >= m - 12)]; g = e[ayk == m]
        lo, hi = np.quantile(once, [lo_, hi_])
        ayl[str(m)] = round(float(((g >= lo) & (g <= hi)).mean()) * 100, 1)
    return round(float(np.mean(list(ayl.values()))), 1), ayl

aday = {}
for q in [0.25, 0.20, 0.175, 0.15, 0.125, 0.10, 0.075]:
    aday[f"{q*100:g}–{100-q*100:g}"] = sirali(q, 1 - q)
secim = min(aday, key=lambda k: abs(aday[k][0] - 80))
q = float(secim.split("–")[0]) / 100
son12 = e[e.index >= "2025-01-01"]
lo, hi = np.quantile(son12, [q, 1 - q])
mape25 = float((abs(y - p) / y)[y.index >= "2025-01-01"].mean() * 100)
out = {"yontem": "zamana sıralı: aylık yeniden eğitim (48 saat boşluk), eğitim gerçekleşen hava, test 2 gün önceki gerçek tahmin; "
                 "2025'in her ayı için bant yalnız önceki ayların hatalarından",
       "model": "canlı model öznitelikleri (takvim + 7 şehir hava, gecikmeli tüketim yok), 2024–2025",
       "mape_2025_tahminle_%": round(mape25, 2),
       "aday_yuzdelikler_2025_sirali_kapsama": {k: {"ortalama_%": v[0], "aylik_%": v[1]} for k, v in aday.items()},
       "secilen_yuzdelik": secim,
       "secilen_kapsama_2025_ortalama_%": aday[secim][0], "secilen_kapsama_2025_aylik_%": aday[secim][1],
       "en_zayif_ay": min(aday[secim][1].items(), key=lambda kv: kv[1]),
       "site_bandi": {"alt": round(float(lo), 4), "ust": round(float(hi), 4)},
       "onceki_surum": {"yontem": "bir ayı dışarıda bırak, yalnız 2024 modeli", "ortalama_%": 82.1, "haziran_%": 46.1, "nisan_%": 57.6},
       "saat": int(len(e)), "bant_hesap_saat": int(len(son12))}
json.dump(out, open(ROOT / "results" / "14_tahmin_araligi.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
