"""Analiz 9 - Sunum simülasyonları.

(a) Sıcak hava dalgası haftası (15-21 Temmuz 2024): Analiz 7'nin 2 gün önceki
    gerçek hava tahminiyle ürettiği saatlik tahminler, gerçekleşen tüketim ve
    birikimli yaklaşık dengesizlik maliyeti.
(b) Fatura / 3.000 kWh simülasyonu: İzmir 2025 mesken aylık tüketim profiliyle
    ölçeklenmiş VARSAYIMSAL haneler. Gerçek abone verisi değildir.
"""
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from ortak import RESULTS, FIGURES, GUN

INK, MUT, OR, BL, GR = "#14213D", "#8A93A3", "#EB6834", "#2A78D6", "#B8BEC8"
plt.rcParams.update({"font.family": "Inter", "font.size": 12, "axes.edgecolor": "#C9CED6",
                     "axes.labelcolor": INK, "xtick.color": MUT, "ytick.color": MUT,
                     "axes.spines.top": False, "axes.spines.right": False})
OUT = FIGURES / "sunum"
OUT.mkdir(exist_ok=True)
res = {}

# (a) Sıcak hava dalgası haftası
r = pd.read_csv(RESULTS / "07_tahminle_tahminler.csv", parse_dates=["Tarih"], index_col="Tarih")


def maliyet(col):
    e = r.y - r[col]
    return (e.clip(lower=0) * (np.maximum(r.ptf, r.smf) * 1.03 - r.ptf)
            + (-e).clip(lower=0) * (r.ptf - np.minimum(r.ptf, r.smf) * 0.97))


r["cA"], r["cB"] = maliyet("A_takvim"), maliyet("B_tahmin")
w = r["2024-07-15":"2024-07-21 23:00"]
mape = lambda p: float((abs(w.y - w[p]) / w.y).mean() * 100)
res["sicak_hafta_15_21_temmuz_2024"] = {
    "maks_hissedilen_C": round(float(w.nat_at.max()), 1),
    "MAPE_hava_girdisiz_%": round(mape("A_takvim"), 2),
    "MAPE_metrotom_2gun_once_tahmin_%": round(mape("B_tahmin"), 2),
    "dengesizlik_hava_girdisiz_mn_TL": round(w.cA.sum() / 1e6, 1),
    "dengesizlik_metrotom_mn_TL": round(w.cB.sum() / 1e6, 1),
    "maliyet_degisim_%": round((w.cB.sum() / w.cA.sum() - 1) * 100, 1),
    "not": "Türkiye geneli tüketim; tek bir hafta seçilmiştir. Tüm test dönemi ortalaması için Analiz 7'ye bakınız.",
}

fig, ax = plt.subplots(figsize=(8.6, 3.4), dpi=200)
ax.plot(w.index, w.y / 1000, color=INK, lw=2.4, label="Gerçekleşen tüketim")
ax.plot(w.index, w.A_takvim / 1000, color=GR, lw=2, label="Hava girdisiz model")
ax.plot(w.index, w.B_tahmin / 1000, color=OR, lw=2, label="MetrOtoM (2 gün önceki hava tahmini)")
ax.fill_between(w.index, w.y / 1000, w.A_takvim / 1000, color=GR, alpha=.25, lw=0)
ax.set_ylabel("Saatlik tüketim (GWh)")
gun = ["Pzt 15", "Sal 16", "Çar 17", "Per 18", "Cum 19", "Cmt 20", "Paz 21"]
ax.set_xticks(pd.date_range("2024-07-15 12:00", periods=7, freq="D"), gun)
ax.tick_params(axis="x", length=0)
ax.grid(axis="y", color="#EEF0F3")
ax.legend(frameon=False, loc="upper left", ncol=3, fontsize=10.5, bbox_to_anchor=(0, 1.13))
fig.tight_layout(); fig.savefig(OUT / "sim_hafta.png", transparent=False, facecolor="white"); plt.close()

fig, ax = plt.subplots(figsize=(4.2, 3.4), dpi=200)
ca, cb = w.cA.cumsum() / 1e6, w.cB.cumsum() / 1e6
ax.plot(w.index, ca, color=GR, lw=2.4); ax.plot(w.index, cb, color=OR, lw=2.4)
ax.fill_between(w.index, cb, ca, color=OR, alpha=.12, lw=0)
ax.text(w.index[-1], ca.iloc[-1], " " + f"{ca.iloc[-1]:.1f}".replace(".", ","), color=MUT, va="center", fontsize=12, fontweight="bold")
ax.text(w.index[-1], cb.iloc[-1], " " + f"{cb.iloc[-1]:.1f}".replace(".", ","), color=OR, va="center", fontsize=12, fontweight="bold")
ax.set_ylabel("Birikimli maliyet (milyon TL)")
ax.set_xticks(pd.date_range("2024-07-15 12:00", periods=7, freq="D"), ["P", "S", "Ç", "P", "C", "C", "P"])
ax.tick_params(axis="x", length=0); ax.grid(axis="y", color="#EEF0F3")
ax.set_xlim(w.index[0], w.index[-1] + pd.Timedelta(hours=30))
fig.tight_layout(); fig.savefig(OUT / "sim_maliyet.png", facecolor="white"); plt.close()

# (b) Fatura / 3.000 kWh simülasyonu (varsayımsal haneler)
iz = json.load(open(RESULTS / "04_izmir_aylik.json"))["aylik_gunluk_tuketim_MWh"]["Mesken"]
aylik = pd.Series({int(k): v for k, v in iz.items()}).sort_index() * GUN
pay = aylik / aylik.sum()
TAM = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
ay = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
haneler = {"Hane A · 2.700 kWh/yıl": (2700, BL), "Hane B · 3.300 kWh/yıl": (3300, OR)}
res["fatura_simulasyonu"] = {"izmir_mesken_aylik_pay_%": (pay * 100).round(1).tolist()}
fig, ax = plt.subplots(figsize=(7.4, 3.6), dpi=200)
for ad, (yil, c) in haneler.items():
    kum = (pay * yil).cumsum()
    ax.plot(range(12), kum, color=c, lw=2.6, marker="o", ms=5, label=ad)
    asim = kum[kum > 3000]
    res["fatura_simulasyonu"][ad] = {"aylik_kWh": (pay * yil).round(0).tolist(),
                                    "sinir_asim_ayi": TAM[asim.index[0] - 1] if len(asim) else None}
    if len(asim):
        i = asim.index[0] - 1
        ax.annotate(f"Sınır {TAM[i]}'da aşılıyor", (i, kum.iloc[i]), xytext=(i - 4.2, kum.iloc[i] + 130),
                    color=c, fontsize=11, fontweight="bold", arrowprops=dict(arrowstyle="-", color=c))
ax.axhline(3000, color=INK, lw=1.4, ls="--")
ax.text(0, 3060, "2027 yıllık sınırı · 3.000 kWh", color=INK, fontsize=11)
ax.axvspan(5.5, 6.5, color=OR, alpha=.10, lw=0)
ax.text(6, 300, "MetrOtoM\nuyarısı", ha="center", color=OR, fontsize=10.5, fontweight="bold")
ax.set_xticks(range(12), ay); ax.tick_params(axis="x", length=0)
ax.set_ylabel("Yıl başından birikimli kWh"); ax.set_ylim(0, 3700)
ax.grid(axis="y", color="#EEF0F3"); ax.legend(frameon=False, loc="lower right", fontsize=10.5)
fig.tight_layout(); fig.savefig(OUT / "sim_fatura.png", facecolor="white"); plt.close()

# (c) Termal gecikme ve segment duyarlılığı grafikleri
tg = json.load(open(RESULTS / "02_termal_gecikme.json"))
fig, axs = plt.subplots(1, 2, figsize=(8.2, 3.0), dpi=200)
h = tg["saat_gecikmesi_korelasyon"]; x = [int(k) for k in h]; y = list(h.values())
axs[0].bar(x, y, color=[OR if v == max(y) else "#F5C3AD" for v in y], width=.7)
axs[0].set_xlabel("Gecikme (saat)"); axs[0].set_ylabel("Korelasyon"); axs[0].set_title("Saatlik gecikme", fontsize=12, color=INK, loc="left")
g = tg["son_n_gun_CDD_korelasyon"]; x2 = list(g.keys()); y2 = list(g.values())
axs[1].bar(range(len(x2)), y2, color=[BL if v > .25 else "#B9D3F2" for v in y2], width=.7)
axs[1].set_xticks(range(len(x2)), x2); axs[1].axhline(0, color="#C9CED6", lw=1)
axs[1].set_xlabel("Son kaç günün sıcaklığı (gün)"); axs[1].set_title("Isı birikimi", fontsize=12, color=INK, loc="left")
for a in axs: a.grid(axis="y", color="#EEF0F3"); a.tick_params(axis="x", length=0)
fig.tight_layout(); fig.savefig(OUT / "termal_gecikme.png", facecolor="white"); plt.close()

sg = json.load(open(RESULTS / "03_segment_duyarlilik.json"))["segment_gunluk_degisim_%"]
seg = ["Sanayi", "Mesken", "Ticarethane", "Tarımsal Sulama"]
fig, ax = plt.subplots(figsize=(5.2, 3.0), dpi=200)
vals = [sg[s] for s in seg]
ax.barh(seg, vals, color=[GR, OR, OR, BL], height=.6)
for i, v in enumerate(vals):
    ax.text(v + 8, i, f"+%{v:.0f}" if v < 100 else f"~{(1 + v / 100):.0f} kat", va="center", fontsize=12, fontweight="bold", color=INK)
ax.set_xlim(0, 640); ax.set_xticks([]); ax.spines["bottom"].set_visible(False); ax.tick_params(axis="y", length=0)
fig.tight_layout(); fig.savefig(OUT / "segment.png", facecolor="white"); plt.close()

json.dump(res, open(RESULTS / "09_simulasyon.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
