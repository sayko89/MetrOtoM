"""Canlı demo modeli (2024–2025 verisiyle): takvim + hava öznitelikleri (gecikmeli tüketim yok).

Canlı sayfada güncel EPİAŞ tüketimi olmadığı için Analiz 7'deki gecikmeli tüketim
öznitelikleri çıkarılır; model yalnız takvim ve 7 şehrin hava verisiyle çalışır.
Çıktı: docs/canli/model.json (ağaçlar + öznitelik sırası + normal hava tablosu).
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd, xgboost as xgb
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from ortak import ROOT, SEHIRLER, hava, epias_saatlik_2yil

W = {"istanbul": .45, "ankara": .2, "izmir": .15, "manisa": .05, "aydin": .05, "denizli": .05, "bodrum": .05}
SABIT_TATIL = ["01-01", "04-23", "05-01", "05-19", "07-15", "08-30", "10-29"]
DINI = ([f"2024-04-{d:02d}" for d in range(10, 13)] + [f"2024-06-{d}" for d in range(16, 20)]
        + ["2025-03-30", "2025-03-31", "2025-04-01", "2025-06-06", "2025-06-07", "2025-06-08", "2025-06-09"])
ARIFE = ["2024-04-09", "2024-06-15", "2024-10-28", "2024-12-31", "2025-03-29", "2025-06-05", "2025-10-28", "2025-12-31"]


def hissedilen(t, rh, ws):
    e = rh / 100 * 6.105 * np.exp(17.27 * t / (237.7 + t))
    return t + 0.33 * e - 0.70 * (ws / 3.6) - 4.0


def oznitelik(idx, kaynak):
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


def takvim(idx):
    cal = pd.DataFrame(index=idx)
    cal["hour"], cal["dow"], cal["doy"], cal["month"] = idx.hour, idx.dayofweek, idx.dayofyear, idx.month
    md = idx.strftime("%m-%d"); day = idx.strftime("%Y-%m-%d")
    cal["holiday"] = np.where(md.isin(SABIT_TATIL) | day.isin(DINI), 2, np.where(day.isin(ARIFE), 1, 0))
    return cal


if __name__ == "__main__":
    df = epias_saatlik_2yil()
    idx = df.index
    X = pd.concat([takvim(idx), oznitelik(idx, hava)], axis=1)
    F = list(X.columns)
    P = dict(n_estimators=400, max_depth=5, learning_rate=0.05, subsample=0.8, colsample_bytree=0.8,
             min_child_weight=5, n_jobs=2, random_state=42)
    # Doğrulama: Ekim–Aralık 2025 dışarıda
    cut = "2025-10-01"
    m = xgb.XGBRegressor(**P).fit(X[idx < cut], df.y[idx < cut])
    p = m.predict(X[idx >= cut]); y = df.y[idx >= cut].values
    mape = float(np.mean(np.abs(y - p) / y) * 100)
    print("Ekim–Aralık 2025 dışarıda MAPE %", round(mape, 2))
    m = xgb.XGBRegressor(**P).fit(X, df.y)
    trees = [json.loads(t) for t in m.get_booster().get_dump(dump_format="json")]

    def flat(n):  # [özellik indeksi, eşik, evet, hayır, eksik] ya da yaprak değeri
        if "leaf" in n:
            return round(n["leaf"], 3)
        ch = {c["nodeid"]: c for c in n["children"]}
        return [F.index(n["split"]), round(n["split_condition"], 4), flat(ch[n["yes"]]), flat(ch[n["no"]]), 0 if n["missing"] == n["yes"] else 1]
    base = float(json.loads(m.get_booster().save_config())["learner"]["learner_model_param"]["base_score"].strip("[]"))
    # Normal hava: 2024–2025 ortalaması, şehir × ay × saat
    norm = {}
    for c in SEHIRLER:
        h = hava(c)
        g = h.groupby([h.index.month, h.index.hour])[["t", "rh", "ws", "rad", "cc"]].mean().round(1)
        norm[c] = {v: g[v].unstack().values.tolist() for v in ["t", "rh", "ws", "rad", "cc"]}
    out = {"features": F, "base": base, "trees": [flat(t) for t in trees], "normal": norm,
           "mape_dogrulama": round(mape, 2), "egitim": "EPİAŞ 2024–2025 saatlik Türkiye geneli tüketim + Open-Meteo 7 şehir"}
    dst = ROOT / "docs" / "canli"; dst.mkdir(parents=True, exist_ok=True)
    json.dump(out, open(dst / "model.json", "w"), separators=(",", ":"), ensure_ascii=False)
    # JS doğrulaması için örnek
    s = X.iloc[[5000, 5001]]
    json.dump({"x": s.values.tolist(), "p": m.predict(s).tolist()}, open("/tmp/ornek.json", "w"))
    print("ağaç", len(trees), "boyut KB", (dst / "model.json").stat().st_size // 1024, "base", base)
