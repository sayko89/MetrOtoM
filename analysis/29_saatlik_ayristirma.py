"""Analiz 29 – Aylık toplamdan saatlik profile: yöntemi gerçeğin bilindiği yerde sınamak.

Sorun: Bölge (il) için yalnız aylık tüketim açık (EPİAŞ il bazlı). Saatlik bölgesel tüketim yok, resmî profil
katsayıları da sıcağı taşımıyor (Analiz 19). Önerilen yol: aylık toplamı saatlik hava ve takvimle saatlere bölmek
(zamansal ayrıştırma; Denton tipi orantılı uyarlama). Bu yöntemi bölgede doğrulayamayız, ama Türkiye geneli için
saatlik gerçek bilindiği için orada sınayabiliriz: ulusal saatlik tüketimi "bilmiyormuş gibi" yapıp yalnız aylık
toplamdan geri kurarız ve gerçekle karşılaştırırız.

Yöntem:
  1. Hedef: her saatin, kendi ayının ortalamasına oranı (log). Model bu "şekli" öğrenir, düzeyi değil.
  2. Model 2024 ile eğitilir, 2025'te hiç görmediği aylarda sınanır (saatlik gerçek yalnız doğrulama için kullanılır).
  3. Her ay için tahmin edilen şekil, o ayın gerçek aylık toplamına ölçeklenir: saatlerin toplamı aylık toplama eşit.
Karşılaştırılan şekiller:
  düz      : ayın her saati eşit (bilgi yok)
  takvim   : saat, haftanın günü, tatil, yılın günü (resmî profile benzer bir şablon)
  takvim+hava : takvim + 7 şehrin gerçekleşen saatlik havası (Analiz 7 öznitelikleri)
Ölçüler: saatlik MAPE, günlük MAPE, yaz (Haz–Eyl), sıcak günler, akşam 18–22.
Çalışma süresi ~1 dk.
"""
import json
import numpy as np
import pandas as pd
import xgboost as xgb
from ortak import RESULTS, SEHIRLER, hava, epias_saatlik_2yil

df = epias_saatlik_2yil()
idx = df.index
W = {"istanbul": .45, "ankara": .2, "izmir": .15, "manisa": .05, "aydin": .05, "denizli": .05, "bodrum": .05}


def hissedilen(t, rh, ws):
    e = rh / 100 * 6.105 * np.exp(17.27 * t / (237.7 + t))
    return t + 0.33 * e - 0.70 * (ws / 3.6) - 4.0


wx = pd.DataFrame(index=idx)
for c in SEHIRLER:
    m = hava(c).reindex(idx)
    at = hissedilen(m.t, m.rh, m.ws)
    wx[f"{c}_t"], wx[f"{c}_at"], wx[f"{c}_rh"], wx[f"{c}_rad"], wx[f"{c}_cc"] = m.t, at, m.rh, m.rad, m.cc
    wx[f"{c}_cdh"] = (at - 22).clip(lower=0)
    wx[f"{c}_hdh"] = (15 - m.t).clip(lower=0)
    wx[f"{c}_t_lag2"] = m.t.shift(2)
    wx[f"{c}_t_24"] = m.t.rolling(24, min_periods=1).mean()
    wx[f"{c}_cdh_72"] = wx[f"{c}_cdh"].rolling(72, min_periods=1).mean()
for v in ["t", "at", "cdh", "hdh", "rad"]:
    wx[f"nat_{v}"] = sum(W[c] * wx[f"{c}_{v}"] for c in W)

hol2 = pd.to_datetime(["2024-01-01", "2024-04-23", "2024-05-01", "2024-05-19", "2024-07-15", "2024-08-30", "2024-10-29"]
                      + [f"2024-04-{d:02d}" for d in range(10, 13)] + [f"2024-06-{d}" for d in range(16, 20)]
                      + ["2025-01-01", "2025-03-30", "2025-03-31", "2025-04-01", "2025-04-23", "2025-05-01", "2025-05-19",
                         "2025-06-06", "2025-06-07", "2025-06-08", "2025-06-09", "2025-07-15", "2025-08-30", "2025-10-29"])
hol1 = pd.to_datetime(["2024-04-08", "2024-04-09", "2024-04-13", "2024-04-14", "2024-06-15", "2024-06-20",
                       "2024-06-21", "2024-10-28", "2024-12-31", "2025-03-29", "2025-06-05", "2025-10-28", "2025-12-31"])
cal = pd.DataFrame(index=idx)
cal["hour"], cal["dow"], cal["doy"], cal["month"] = idx.hour, idx.dayofweek, idx.dayofyear, idx.month
day = idx.normalize()
cal["holiday"] = np.where(day.isin(hol2), 2, np.where(day.isin(hol1), 1, 0))

ay = idx.to_period("M")
ay_ort = df.y.groupby(ay).transform("mean")
hedef = np.log(df.y / ay_ort)
X = pd.concat([cal, wx], axis=1)
egit, test = idx.year == 2024, idx.year == 2025
P = dict(n_estimators=600, max_depth=6, learning_rate=0.04, subsample=0.8, colsample_bytree=0.8,
         min_child_weight=5, n_jobs=2, random_state=42)


def sekil(cols):
    m = xgb.XGBRegressor(**P).fit(X.loc[egit, cols], hedef[egit])
    return pd.Series(np.exp(m.predict(X.loc[test, cols])), index=idx[test])


y = df.y[test]
toplam = y.groupby(y.index.to_period("M")).transform("sum")   # yalnız aylık toplam "biliniyor"
sekiller = {"duz": pd.Series(1.0, index=y.index),
            "takvim": sekil(list(cal.columns)),
            "takvim_hava": sekil(list(cal.columns) + list(wx.columns))}
geri = {k: s / s.groupby(s.index.to_period("M")).transform("sum") * toplam for k, s in sekiller.items()}
for k, g in geri.items():
    assert np.allclose(g.groupby(g.index.to_period("M")).sum(), y.groupby(y.index.to_period("M")).sum())


def mape(a, p): return float(np.mean(np.abs(a - p) / a) * 100)


gun_at = wx.nat_at[test].resample("D").max()
yaz_g = gun_at["2025-06-01":"2025-09-30"]
sicak = yaz_g[yaz_g >= yaz_g.quantile(.8)].index
seg = {"tum_2025": np.ones(len(y), bool),
       "yaz": y.index.month.isin([6, 7, 8, 9]),
       "sicak_gunler": y.index.normalize().isin(sicak),
       "aksam_18_22_yaz": y.index.month.isin([6, 7, 8, 9]) & (y.index.hour >= 18) & (y.index.hour < 22)}
out = {}
for n, m in seg.items():
    out[n] = {k: {"saatlik_MAPE": round(mape(y[m], g[m]), 2)} for k, g in geri.items()}
yd = y.resample("D").sum()
for k, g in geri.items():
    gd = g.resample("D").sum()
    out["tum_2025"][k]["gunluk_MAPE"] = round(mape(yd, gd), 2)
    yz = yd.index.month.isin([6, 7, 8, 9])
    out["yaz"][k]["gunluk_MAPE"] = round(mape(yd[yz], gd[yz]), 2)
    # yaz akşam zirvesinin günü ve büyüklüğü: her gün 18–22 toplamı
    a, p = y[seg["aksam_18_22_yaz"]].resample("D").sum(), g[seg["aksam_18_22_yaz"]].resample("D").sum()
    a, p = a[a > 0], p[a > 0]
    out["aksam_18_22_yaz"][k]["gunluk_aksam_toplami_MAPE"] = round(mape(a, p), 2)
o = out["yaz"]
out["sonuc"] = (f"Yalnız aylık toplam bilinirken 2025 saatlik tüketimi geri kuruldu (model 2024 ile eğitildi). Yazın saatlik hata: "
                f"düz %{o['duz']['saatlik_MAPE']}, takvim şablonu %{o['takvim']['saatlik_MAPE']}, takvim+hava "
                f"%{o['takvim_hava']['saatlik_MAPE']}; günlük hata takvimde %{o['takvim']['gunluk_MAPE']}, havayla "
                f"%{o['takvim_hava']['gunluk_MAPE']}. Sıcak günlerde takvim %{out['sicak_gunler']['takvim']['saatlik_MAPE']}, "
                f"havayla %{out['sicak_gunler']['takvim_hava']['saatlik_MAPE']}.")
import re
out["sonuc"] = re.sub(r"(\d)\.(\d)", r"\1,\2", out["sonuc"])
out["not"] = ("Türkiye geneli sınama. Bölgede aynı yöntem il aylık tüketimi ve ilin saatlik havasıyla çalışır; ama bölgenin "
              "saatlik şekli ulusaldan farklıdır (sanayi payı, sulama, turizm). Bu sınama yöntemin aylık toplamdan saatlik "
              "şekli havayla kurabildiğini gösterir; bölgesel şeklin doğruluğunu göstermez. Bölgesel doğrulama pilotta.")
json.dump(out, open(RESULTS / "29_saatlik_ayristirma.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
