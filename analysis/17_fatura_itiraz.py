"""Analiz 17 – Fatura itirazları ve şikâyetler sıcakla birlikte artıyor mu? (Gediz Perakende kamuya açık raporları)

Hipotez H3: fatura kaynaklı başvurular en sıcak aydan sonra artar.
Veri: data/gediz/ (12-B aylık ticari kalite göstergeleri, şikâyet özet raporları), EPİAŞ il bazlı İzmir mesken 2025,
Open-Meteo İzmir aylık sıcaklık. Gediz'in hizmet bölgesi İzmir ve Manisa; İzmir göstergesi temsilî olarak kullanılır.
"""
import json
import numpy as np, pandas as pd
from ortak import DATA, RESULTS, hava, epias_il

k = pd.read_csv(DATA / "gediz" / "ticari_kalite_12B_aylik.csv")
k["itiraz"] = k.fatura_odeme_itirazi_1 + k.fatura_odeme_itirazi_2
s = pd.read_csv(DATA / "gediz" / "sikayet_ozet_aylik.csv")
s["k2_binde"] = s.K2_fatura_tutari / s.rapordaki_tuketici_sayisi * 1000
T = hava("izmir").t.resample("MS").mean()
il = epias_il(); mes = il[(il.il == "izmir") & (il.segment == "Mesken")].set_index("ay").toplam.sort_index()
r = lambda a, b: round(float(np.corrcoef(a, b)[0, 1]), 2)
out = {}
for y in [2023, 2024, 2025]:
    v = k[k.yil == y].set_index("ay").itiraz
    out[f"itiraz_{y}"] = {"aylik": v.tolist(), "tepe_ay": int(v.idxmax()), "agustos_haziran_orani": round(float(v[8] / v[6]), 2)}
v25 = k[k.yil == 2025].set_index("ay").itiraz.values; t25 = T["2025"].values
v24 = k[(k.yil == 2024) & (k.ay <= 9)].set_index("ay").itiraz.values; t24 = T["2024"].values[:9]
out["korelasyon"] = {
    "2025_itiraz_ile_izmir_mesken_tuketimi_ayni_ay": r(v25, mes.values),
    "2025_itiraz_ile_sicaklik_ayni_ay": r(v25, t25),
    "2024_oca_eyl_itiraz_ile_onceki_ay_sicaklik": r(v24[1:], t24[:-1]),
    "2024_oca_eyl_itiraz_ile_ayni_ay_sicaklik": r(v24, t24),
    "not": "12 ve 9 aylık küçük örneklem; ilişki nedensellik kanıtı değil. Ekim 2024'teki tanım kırılması nedeniyle 2024 Ocak–Eylül ayrı alındı."}
s25 = s[s.ay.str.startswith("2025")].reset_index(drop=True)
out["sikayet_K2_binde_2025"] = {"aylik": s25.k2_binde.round(2).tolist(), "agustos": round(float(s25.k2_binde[7]), 2),
                               "yil_medyani": round(float(s25.k2_binde.median()), 2)}
s26 = s[s.ay.str.startswith("2026")]
out["2026_K10_ikili_anlasma_kurma_sikayeti"] = dict(zip(s26.ay, s26.K10_ikili_anlasma_kurma.fillna(0).astype(int)))
out["2026_rapordaki_tuketici_sayisi"] = dict(zip(s26.ay, s26.rapordaki_tuketici_sayisi))
json.dump(out, open(RESULTS / "17_fatura_itiraz.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
