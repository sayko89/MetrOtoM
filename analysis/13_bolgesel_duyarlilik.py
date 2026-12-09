"""Analiz 13 – Ege'nin hava duyarlılığı Türkiye geneline göre ne kadar güçlü?

Hakem sorusu: ön test Türkiye geneliyle yapıldı; Ege portföyünde (sulama, turizm) kazanç korunur mu?
Yöntem: Nisan → Temmuz günlük ortalama tüketim artışı. Türkiye geneli EPİAŞ 2024 saatlik veriden,
iller EPİAŞ il bazlı 2025 aylık veriden (yıllar farklı; mevsimsel oran karşılaştırması).
İzmir için 12 aylık profil Türkiye profiliyle karşılaştırılır (Nisan = 1).
"""
import json
import pandas as pd
from ortak import RESULTS, epias_il, epias_saatlik

y = epias_saatlik().y.resample("MS").sum(); tr = y / y.index.days_in_month; tr_prof = (tr / tr.iloc[3]).round(3)
il = epias_il()
gun = lambda ay: 30 if ay in (4, 6, 9, 11) else 31
il["gunluk"] = il.toplam / il.ay.map(gun)
p = il[il.ay.isin([4, 7])].pivot_table(index=["il", "segment"], columns="ay", values="gunluk", aggfunc="sum")
seg = p.groupby(level="segment").sum(); seg["artis_%"] = (seg[7] / seg[4] - 1) * 100
top = p.groupby(level="il").sum(); top["artis_%"] = (top[7] / top[4] - 1) * 100
ege = p.sum(); ege_art = (ege[7] / ege[4] - 1) * 100
iz = il[il.il == "izmir"].groupby("ay").gunluk.sum(); iz_prof = (iz / iz.loc[4]).round(3)
out = {"turkiye_2024_nisan_temmuz_artis_%": round(float((tr.iloc[6] / tr.iloc[3] - 1) * 100), 1),
       "ege_5_il_2025_nisan_temmuz_artis_%": round(float(ege_art), 1),
       "il_bazli_artis_%": top["artis_%"].round(1).to_dict(),
       "segment_bazli_artis_5_il_%": seg["artis_%"].round(1).to_dict(),
       "izmir_profil_nisan1": iz_prof.tolist(), "turkiye_profil_nisan1": tr_prof.tolist(),
       "not": "Türkiye 2024, iller 2025 verisi; oranlar mevsimsel karşılaştırmadır."}
json.dump(out, open(RESULTS / "13_bolgesel_duyarlilik.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
