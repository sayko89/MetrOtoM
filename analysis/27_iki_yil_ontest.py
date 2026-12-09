"""Analiz 27 – İki yıllık ön test (2024 + 2025), gerçek hava tahminiyle.

Soru: Analiz 7'deki kazanç ikinci bir yılda (2025) da sürüyor mu?
Veri: EPİAŞ Türkiye geneli saatlik gerçek zamanlı tüketim, PTF, SMF (2024 ve 2025);
Open-Meteo gerçekleşen hava (Archive) ve 2 gün önceki model koşusu (Previous Runs, previous_day2), 7 şehir.
Yöntem: Analiz 7'nin aynısı, süre uzatıldı. Genişleyen pencere, haftalık yeniden eğitim, 48 saat önceden;
eğitim gerçekleşen havayla, test haftası 2 gün önceki tahminle. Test: 1 Mart 2024 – 31 Aralık 2025.
  A_takvim : takvim + ≥48 saat gecikmeli tüketim (hava yok)
  B_gercek : A + gerçekleşen hava (üst sınır)
  B_tahmin : A + 2 gün önceki hava tahmini (gerçek çalışma koşulu)
Dengesizlik maliyeti yaklaşık: açık pozisyon max(PTF,SMF)·1,03 − PTF, fazla pozisyon PTF − min(PTF,SMF)·0,97.
Çalışma süresi ~30 dk (2 çekirdek).
"""
import json
import numpy as np
import pandas as pd
import xgboost as xgb
from ortak import DATA, RESULTS, SEHIRLER, hava

# --- Tüketim ve fiyat, iki yıl
y24 = pd.read_excel(DATA / "epias" / "gercek_zamanli_tuketim_2024.xlsx").set_index("Tarih")["Tüketim Miktarı(MWh)"]
p24 = pd.read_excel(DATA / "epias" / "ptf_2024.xlsx").set_index("Tarih")["PTF (TL/MWh)"]
s24 = pd.read_excel(DATA / "epias" / "smf_2024.xlsx").set_index("Tarih")["SMF (TL/MWh)"]
d24 = pd.concat([y24.rename("y"), p24.rename("ptf"), s24.rename("smf")], axis=1)
d24 = d24[d24.index < "2025-01-01"]
d25 = pd.read_csv(DATA / "epias" / "saatlik_2025.csv", parse_dates=["time"]).set_index("time")
df = pd.concat([d24, d25]).sort_index()
df = df[~df.index.duplicated()]
idx = pd.date_range("2024-01-01", "2025-12-31 23:00", freq="h")
df = df.reindex(idx)
assert df.y.isna().sum() < 5, df.y.isna().sum()
df = df.interpolate(limit=3)


def hissedilen(t, rh, ws_kmh):
    e = rh / 100 * 6.105 * np.exp(17.27 * t / (237.7 + t))
    return t + 0.33 * e - 0.70 * (ws_kmh / 3.6) - 4.0


t25 = pd.read_csv(DATA / "hava_tahmin" / "tahmin_2gun_once_2025.csv", parse_dates=["time"])


def tahmin(sehir):
    a = pd.read_csv(DATA / "hava_tahmin" / f"{sehir}_2gun_once_2024.csv", skiprows=3, parse_dates=["time"]).set_index("time")
    a.columns = ["t", "rh", "cc", "rad", "ws"]
    b = t25[t25.sehir == sehir].set_index("time")[["t", "rh", "cc", "rad", "ws"]]
    return pd.concat([a, b]).sort_index()


W = {"istanbul": .45, "ankara": .2, "izmir": .15, "manisa": .05, "aydin": .05, "denizli": .05, "bodrum": .05}


def oznitelik(kaynak):
    wx = pd.DataFrame(index=idx)
    for c in SEHIRLER:
        m = kaynak(c).reindex(idx)
        at = hissedilen(m.t, m.rh, m.ws)
        wx[f"{c}_t"], wx[f"{c}_at"], wx[f"{c}_rh"], wx[f"{c}_rad"], wx[f"{c}_cc"] = m.t, at, m.rh, m.rad, m.cc
        wx[f"{c}_cdh"] = (at - 22).clip(lower=0)
        wx[f"{c}_hdh"] = (15 - m.t).clip(lower=0)
        wx[f"{c}_t_lag2"] = m.t.shift(2)
        wx[f"{c}_t_24"] = m.t.rolling(24, min_periods=1).mean()
        wx[f"{c}_cdh_72"] = wx[f"{c}_cdh"].rolling(72, min_periods=1).mean()
    for v in ["t", "at", "cdh", "hdh", "rad"]:
        wx[f"nat_{v}"] = sum(W[c] * wx[f"{c}_{v}"] for c in W)
    wx["nat_cdh_72"] = wx.nat_cdh.rolling(72, min_periods=1).mean()
    return wx


wx_obs, wx_fc = oznitelik(hava), oznitelik(tahmin)

# --- Takvim: resmî tatiller (2) ve arife/köprü günleri (1)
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
lag = pd.DataFrame(index=idx)
for L in [48, 72, 96, 168, 336]:
    lag[f"y_l{L}"] = df.y.shift(L)
lag["y_l168_mean"] = df.y.shift(48).rolling(168, min_periods=24).mean()

FA, FW = list(cal.columns) + list(lag.columns), list(wx_obs.columns)
obs = pd.concat([cal, lag, wx_obs, df], axis=1).dropna(subset=FA + ["y"])
fc = pd.concat([cal, lag, wx_fc, df], axis=1).dropna(subset=FA + ["y"])
PARAMS = dict(n_estimators=600, max_depth=6, learning_rate=0.04, subsample=0.8, colsample_bytree=0.8,
              min_child_weight=5, reg_lambda=1.0, n_jobs=2, random_state=42)


def backtest(feats, test_data, start="2024-03-01", end="2026-01-01"):
    preds = []
    for a in pd.date_range(start, end, freq="7D"):
        b = min(a + pd.Timedelta(days=7), pd.Timestamp(end))
        tr = obs[obs.index < a - pd.Timedelta(hours=48)]
        te = test_data[(test_data.index >= a) & (test_data.index < b)]
        if len(te):
            m = xgb.XGBRegressor(**PARAMS).fit(tr[feats], tr.y)
            preds.append(pd.Series(m.predict(te[feats]), index=te.index))
    return pd.concat(preds)


res = obs.loc[obs.index >= "2024-03-01", ["y", "ptf", "smf"]].copy()
res["nat_at"] = sum(w * hava(c)["at"].reindex(res.index) for c, w in W.items())
for k, f, d in [("A_takvim", FA, obs), ("B_gercek", FA + FW, obs), ("B_tahmin", FA + FW, fc)]:
    res[k] = backtest(f, d)
    print(k, "tamam", flush=True)
res.to_csv(RESULTS / "27_iki_yil_tahminler.csv")


def mape(a, p): return float(np.mean(np.abs(a - p) / a) * 100)


def dengesizlik(r, col):
    e = r.y - r[col]
    return float((e.clip(lower=0) * (np.maximum(r.ptf, r.smf) * 1.03 - r.ptf)
                  + (-e).clip(lower=0) * (r.ptf - np.minimum(r.ptf, r.smf) * 0.97)).sum())


out = {}
for yil in (2024, 2025):
    r = res[res.index.year == yil]
    gun = r.nat_at.resample("D").max()
    yaz_g = gun[f"{yil}-06-01":f"{yil}-09-30"]
    sicak = yaz_g[yaz_g >= yaz_g.quantile(.8)].index
    seg = {"tum_test": r, "yaz_haz_eyl": r[(r.index.month >= 6) & (r.index.month <= 9)],
           "sicak_gunler_yazin_en_sicak_%20": r[r.index.normalize().isin(sicak)]}
    out[str(yil)] = {}
    for n, s in seg.items():
        a = dengesizlik(s, "A_takvim")
        out[str(yil)][n] = {m: {"MAPE": round(mape(s.y, s[m]), 2), "dengesizlik_degisim_%": round((dengesizlik(s, m) / a - 1) * 100, 1)}
                            for m in ["A_takvim", "B_gercek", "B_tahmin"]}
        out[str(yil)][n]["dengesizlik_A_mn_TL"] = round(a / 1e6, 1)
        out[str(yil)][n]["dengesizlik_B_tahmin_tasarruf_mn_TL"] = round((a - dengesizlik(s, "B_tahmin")) / 1e6, 1)
out["not"] = "2024 bölümü Analiz 7 ile aynı protokol; 2025 eğitimine 2024'ün tamamı ve 2025'in o haftaya kadarki kısmı girer. Türkiye geneli; dengesizlik maliyeti yaklaşık formülle."
json.dump(out, open(RESULTS / "27_iki_yil_ontest.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
