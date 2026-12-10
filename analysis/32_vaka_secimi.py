"""Analiz 32 – Sunumdaki vakalar nasıl seçildi? (seçimi kurala bağlamak ve yeniden üretilebilir kılmak)

Vaka 1 – En sıcak hafta (2025): Haziran–Eylül 2025'te ulusal ağırlıklı hissedilen sıcaklığın (nat_at) 7 günlük
ortalaması en yüksek olan hafta. Kural sonuçtan önce: hafta, dengesizlik sonucuna bakılmadan sıcaklıkla seçilir.
Vaka 2 – O haftanın en sıcak 48 saati: haftanın içinde nat_at günlük en yüksek değerinin en büyük olduğu ardışık iki gün.
Vaka 3 – "Yazın en sıcak %20 günü": her yıl Haziran–Eylül günlük en yüksek nat_at'ın üst %20'si (Analiz 27 tanımı).
Vaka 4 – Muğla (bölgesel): Analiz 25'te gerekçesiyle seçildi (büyük il, kıyı–iç iklim farkı, turizme duyarlı ticarethane).
Veri: results/27_iki_yil_tahminler.csv (Analiz 27 tahminleri; dengesizlik formülü Analiz 27 ile aynı).
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

R = Path(__file__).resolve().parents[1] / "results"
r = pd.read_csv(R / "27_iki_yil_tahminler.csv", index_col=0, parse_dates=True)

def deng(x, col):
    e = x.y - x[col]
    return float((e.clip(lower=0) * (np.maximum(x.ptf, x.smf) * 1.03 - x.ptf)
                  + (-e).clip(lower=0) * (x.ptf - np.minimum(x.ptf, x.smf) * 0.97)).sum())

out = {}
y = r["2025-06-01":"2025-09-30"]
gun = y.nat_at.resample("D").mean()
h7 = gun.rolling(7).mean()
son = h7.idxmax(); bas = son - pd.Timedelta(days=6)
w = r[bas:son + pd.Timedelta(hours=23)]
a, b = deng(w, "A_takvim"), deng(w, "B_tahmin")
out["en_sicak_hafta_2025"] = {"bas": str(bas.date()), "son": str(son.date()), "nat_at_7g_ort": round(float(h7.max()), 2),
                              "dengesizlik_A_mn_TL": round(a / 1e6, 1), "dengesizlik_B_mn_TL": round(b / 1e6, 1),
                              "degisim_%": round((b / a - 1) * 100, 1),
                              "gunluk_degisim_%": {str(d.date()): round((deng(g, "B_tahmin") / deng(g, "A_takvim") - 1) * 100, 1)
                                                    for d, g in w.groupby(w.index.normalize())}}
gm = w.nat_at.resample("D").max()
iki = gm.rolling(2).sum(); s = iki.idxmax(); d0 = s - pd.Timedelta(days=1)
w2 = r[d0:s + pd.Timedelta(hours=23)]
a2, b2 = deng(w2, "A_takvim"), deng(w2, "B_tahmin")
out["en_sicak_48_saat"] = {"bas": str(d0.date()), "son": str(s.date()), "dengesizlik_A_mn_TL": round(a2 / 1e6, 1),
                           "dengesizlik_B_mn_TL": round(b2 / 1e6, 1), "degisim_%": round((b2 / a2 - 1) * 100, 1)}
for yil in (2024, 2025):
    g = r[r.index.year == yil].nat_at.resample("D").max()[f"{yil}-06-01":f"{yil}-09-30"]
    out[f"sicak_gun_esigi_{yil}"] = {"esik_nat_at_C": round(float(g.quantile(.8)), 1), "gun_sayisi": int((g >= g.quantile(.8)).sum())}
json.dump(out, open(R / "32_vaka_secimi.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
