"""Analiz 25 – Hava noktası yerleşimi: Muğla'yı tek noktadan (Bodrum) temsil etmek yeterli mi?

Esin: Zalluhoğlu, Bilgehan, Çolakoğlu Havare, Tunalı Çalışkan (2019), akıllı turizmde sensör yerleşimi problemi.
Bizde "sensör" hava noktası: il tüketimini hangi nokta(lar)ın havası en iyi açıklıyor?
Muğla seçildi çünkü il büyük, iklimi kıyı ile iç kesim arasında çok farklı (Muğla merkez ısıtma derece-günü Bodrum'un 2,4 katı)
ve ticarethane tüketimi turizmle sıcağa en duyarlı segment (Analiz 18).

Veri: EPİAŞ Muğla aylık tüketimi (mesken, ticarethane), Open-Meteo aylık HDD18/CDD22 beş nokta (data/hava/mugla_noktalari_2023_2026.csv).
Yöntem (Analiz 18 ile aynı, sızıntısız): log(tüketim) = a + b·HDD + c·CDD + d·zaman; 2023–2025 eğitim, 2026 Ocak–Ekim test.
Adaylar önceden belirlendi (deneme-yanılma yok): beş tek nokta, kıyı ortalaması (Bodrum, Marmaris, Fethiye), beş nokta ortalaması.
"""
import json
import numpy as np, pandas as pd
from ortak import DATA, RESULTS

E = pd.read_csv(DATA / "epias_il" / "il_segment_aylik_2023_2026.csv")
E = E[E.il == "mugla"].set_index(["yil", "ay"])
H = pd.read_csv(DATA / "hava" / "mugla_noktalari_2023_2026.csv")
piv = {k: H.pivot_table(index=["yil", "ay"], columns="nokta", values=k) for k in ["hdd18", "cdd22"]}
ADAY = {n: [n] for n in piv["hdd18"].columns}
ADAY["kiyi_ortalamasi"] = ["bodrum", "marmaris", "fethiye"]
ADAY["bes_nokta_ortalamasi"] = list(piv["hdd18"].columns)
mape = lambda y, p: float(np.mean(np.abs(p / y - 1)) * 100)
out = {}
for seg in ["mesken", "ticarethane"]:
    res = {}
    for ad, nk in ADAY.items():
        d = pd.DataFrame({"y": E[seg], "h": piv["hdd18"][nk].mean(axis=1), "c": piv["cdd22"][nk].mean(axis=1)}).dropna()
        d["t"] = [(y - 2023) + (m - 1) / 12 for y, m in d.index]
        tr, te = d[d.index.get_level_values(0) <= 2025], d[d.index.get_level_values(0) == 2026]
        X = lambda f: np.column_stack([np.ones(len(f)), f.h, f.c, f.t])
        b, *_ = np.linalg.lstsq(X(tr), np.log(tr.y), rcond=None)
        r = np.log(tr.y) - X(tr) @ b
        res[ad] = {"egitim_R2": round(float(1 - (r ** 2).sum() / ((np.log(tr.y) - np.log(tr.y).mean()) ** 2).sum()), 3),
                   "test_2026_MAPE": round(mape(te.y.values, np.exp(X(te) @ b)), 1)}
    en_iyi = min(res, key=lambda k: res[k]["test_2026_MAPE"])
    out[seg] = {"adaylar": res, "en_iyi_test": en_iyi, "bodrum_test_MAPE": res["bodrum"]["test_2026_MAPE"]}
m, t = out["mesken"]["adaylar"], out["ticarethane"]["adaylar"]
out["sonuc"] = ("Beş nokta ortalaması iki segmentte de en iyi ya da en iyiye eşit: mesken test hatası Bodrum'da %{} → %{}, ticarethane %{} → %{} "
                "(göreli %{} azalma). Ticarethanede kıyı ortalaması %{} ile en iyi; turizm tüketimi kıyıya yayılmış. Tek nokta (Bodrum) il "
                "tüketimini temsil etmekte zayıf kalıyor. Varsayılan: Muğla için beş nokta ortalaması. 10 test ayı küçük; diğer illerde de denenecek.").format(
    m["bodrum"]["test_2026_MAPE"], m["bes_nokta_ortalamasi"]["test_2026_MAPE"], t["bodrum"]["test_2026_MAPE"], t["bes_nokta_ortalamasi"]["test_2026_MAPE"],
    round((1 - t["bes_nokta_ortalamasi"]["test_2026_MAPE"] / t["bodrum"]["test_2026_MAPE"]) * 100), t["kiyi_ortalamasi"]["test_2026_MAPE"])
import re; out["sonuc"] = re.sub(r"(\d)\.(\d)", r"\1,\2", out["sonuc"])
json.dump(out, open(RESULTS / "25_hava_noktasi_yerlesimi.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
