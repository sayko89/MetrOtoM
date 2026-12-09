"""Analiz 26 – Derece-saat eşiğinin seçimi ve ısı birikimi öznitelikleri.

Sorular:
  1. Soğutma derece-saati eşiği (hissedilen sıcaklık) neden 22? Eşiği elle seçmek yerine veriden seçelim.
  2. Termal gecikmeye 1 saat gecikme, ısı birikimine 24/48/72 saatlik toplam ve art arda sıcak gün sayısı
     eklenince 2 gün önceki tahminle yapılan ön test iyileşiyor mu?

Yöntem:
  - Korelasyon (betimsel): 2024 Haziran–Eylül, her gün için ulusal ağırlıklı derece-saat toplamı ile
    haftanın günü etkisi çıkarılmış günlük ortalama tüketim. Bayramlar dışarıda. Eşikler 18–28 °C.
    Saatlik korelasyon da raporlanır; gün içi döngüye boğulduğu için karar günlük olandan verilir.
  - Sızıntısız seçim: Analiz 7 ön testinde her hafta eşik yalnız o haftadan önceki eğitim verisiyle seçilir.
  - Sabit eşikler 20, 22, 24, 26 ve geniş ısı birikimi seti aynı ön testte (eğitim gerçekleşen hava,
    test 2 gün önceki tahmin) karşılaştırılır.
Sıcak gün: MGM tanımı, günlük en yüksek sıcaklık ≥ 30 °C (ulusal ağırlıklı).
Çalışma süresi ~8 dk.
"""
import json
import numpy as np
import pandas as pd
import xgboost as xgb

from pathlib import Path
kod = Path(__file__).with_name("07_tahminle_ontest.py").read_text()
exec(kod[:kod.index("res = obs.loc")])  # Analiz 7: veri, öznitelik, takvim, backtest

W = {"istanbul": .45, "ankara": .2, "izmir": .15, "manisa": .05, "aydin": .05, "denizli": .05, "bodrum": .05}
ESIKLER = list(range(18, 29))
BAYRAM = set(hol1) | set(hol2)


def ulusal_at(kaynak):
    return sum(w * hissedilen(*[kaynak(c).reindex(idx)[k] for k in ("t", "rh", "ws")]) for c, w in W.items())


def ulusal_t(kaynak):
    return sum(w * kaynak(c).reindex(idx).t for c, w in W.items())


def gunluk_artik(y):
    """Günlük ortalama tüketimden haftanın günü ortalamasını çıkar (bayramlar hariç)."""
    g = y.resample("D").mean()
    g = g[~g.index.isin(BAYRAM)]
    return g - g.groupby(g.index.dayofweek).transform("mean")


def esik_korelasyon(at, y, maske_gun):
    out = {}
    art = gunluk_artik(y)
    for e in ESIKLER:
        dh = (at - e).clip(lower=0)
        g = dh.resample("D").sum().reindex(art.index)
        m = art.index.isin(maske_gun)
        out[e] = float(np.corrcoef(g[m], art[m])[0, 1]) if g[m].std() > 0 else np.nan
    return out


# 1) Betimsel korelasyon, 2024 yazı
at_obs = ulusal_at(hava)
yaz_gun = pd.date_range("2024-06-01", "2024-09-30", freq="D")
kor_gunluk = esik_korelasyon(at_obs, df.y, yaz_gun)
yaz_saat = (idx >= "2024-06-01") & (idx < "2024-10-01")
kor_saatlik = {e: float(np.corrcoef((at_obs[yaz_saat] - e).clip(lower=0), df.y[yaz_saat])[0, 1]) for e in ESIKLER}
en_iyi = max(kor_gunluk, key=kor_gunluk.get)


# 2) Öznitelikler: eşiğe göre derece-saat, geniş ısı birikimi
def ek_oznitelik(kaynak, esik, genis):
    wx = oznitelik(kaynak).copy()
    for c in SEHIRLER:
        at = wx[f"{c}_at"]
        wx[f"{c}_cdh"] = (at - esik).clip(lower=0)
        wx[f"{c}_cdh_72"] = wx[f"{c}_cdh"].rolling(72, min_periods=1).mean()
    wx["nat_cdh"] = sum(W[c] * wx[f"{c}_cdh"] for c in W)
    wx["nat_cdh_72"] = wx.nat_cdh.rolling(72, min_periods=1).mean()
    if genis:
        t = ulusal_t(kaynak)
        wx["nat_t_lag1"] = t.shift(1)
        wx["nat_t_lag2"] = t.shift(2)
        for n in (24, 48, 72):
            wx[f"nat_cdh_top{n}"] = wx.nat_cdh.rolling(n, min_periods=1).sum()
        sicak = (t.resample("D").max() >= 30).astype(int)
        seri = sicak.groupby((sicak != sicak.shift()).cumsum()).cumsum() * sicak  # art arda sıcak gün
        wx["ardisik_sicak_gun"] = seri.reindex(idx.normalize()).values
    return wx


def veri(esik, genis):
    o = pd.concat([cal, lag, ek_oznitelik(hava, esik, genis), df], axis=1).dropna(subset=FA + ["y"])
    f = pd.concat([cal, lag, ek_oznitelik(tahmin, esik, genis), df], axis=1).dropna(subset=FA + ["y"])
    return o, f


def backtest2(o, f, feats, secim=None, start="2024-03-01", end="2025-01-01"):
    """secim verilirse: her hafta eşik eğitim verisiyle seçilir; o, f eşik → veri sözlüğüdür."""
    preds, secilen = [], {}
    for a in pd.date_range(start, end, freq="7D"):
        b = min(a + pd.Timedelta(days=7), pd.Timestamp(end))
        sinir = a - pd.Timedelta(hours=48)
        if secim:
            tr_gun = pd.date_range("2024-01-01", sinir.normalize() - pd.Timedelta(days=1))
            k = esik_korelasyon(at_obs[idx < sinir], df.y[df.index < sinir], tr_gun)
            k = {e: v for e, v in k.items() if e in secim and np.isfinite(v)}
            e = max(k, key=k.get) if k else 22
            secilen[str(a.date())] = e
            oo, ff = o[e], f[e]
        else:
            oo, ff = o, f
        tr = oo[oo.index < sinir]
        te = ff[(ff.index >= a) & (ff.index < b)]
        if len(te):
            m = xgb.XGBRegressor(**PARAMS).fit(tr[feats], tr.y)
            preds.append(pd.Series(m.predict(te[feats]), index=te.index))
    return pd.concat(preds), secilen


res = obs.loc[obs.index >= "2024-03-01", ["y", "ptf", "smf"]].copy()
res["nat_at"] = sum(w * hava(c)["at"].reindex(res.index) for c, w in W.items())
SABIT = [20, 22, 24, 26]
VERI = {e: veri(e, False) for e in SABIT}
for e in SABIT:
    o, f = VERI[e]
    res[f"esik_{e}"], _ = backtest2(o, f, FA + FW)
    print("eşik", e, flush=True)
res["esik_ic_secim"], secilen = backtest2({e: VERI[e][0] for e in SABIT}, {e: VERI[e][1] for e in SABIT}, FA + FW, secim=SABIT)
print("iç seçim", flush=True)
e_g = 22 if en_iyi not in SABIT else en_iyi
og, fg = veri(e_g, True)
FG = FW + ["nat_t_lag1", "nat_t_lag2", "nat_cdh_top24", "nat_cdh_top48", "nat_cdh_top72", "ardisik_sicak_gun"]
res["genis_birikim"], _ = backtest2(og, fg, FA + FG)
print("geniş", flush=True)


def mape(a, p): return float(np.mean(np.abs(a - p) / a) * 100)


def dengesizlik(r, col):
    e = r.y - r[col]
    return float((e.clip(lower=0) * (np.maximum(r.ptf, r.smf) * 1.03 - r.ptf)
                  + (-e).clip(lower=0) * (r.ptf - np.minimum(r.ptf, r.smf) * 0.97)).sum())


gunluk = res.nat_at.resample("D").max(); yaz = gunluk["2024-06-01":"2024-09-30"]; sicak = yaz[yaz >= yaz.quantile(.8)].index
segs = {"tum_test_mar_ara": res, "sicak_hava_dalgasi_gunleri": res[res.index.normalize().isin(sicak)]}
kol = [f"esik_{e}" for e in SABIT] + ["esik_ic_secim", "genis_birikim"]
out = {"korelasyon_gunluk_yaz_2024": {e: round(v, 3) for e, v in kor_gunluk.items()},
       "korelasyon_saatlik_yaz_2024": {e: round(v, 3) for e, v in kor_saatlik.items()},
       "en_yuksek_gunluk_korelasyon_esigi": en_iyi,
       "ic_secimde_secilen_esikler": pd.Series(secilen).value_counts().to_dict(),
       "ardisik_sicak_gun_max_2024": int(og.ardisik_sicak_gun.max())}
for n, r in segs.items():
    ref = dengesizlik(r, "esik_22")
    out[n] = {m: {"MAPE": round(mape(r.y, r[m]), 2), "dengesizlik_esik22e_gore_%": round((dengesizlik(r, m) / ref - 1) * 100, 1)} for m in kol}
res.to_csv(RESULTS / "26_esik_tahminler.csv")
json.dump(out, open(RESULTS / "26_esik_ve_isi_birikimi.json", "w"), ensure_ascii=False, indent=1, default=str)
print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
