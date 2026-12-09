"""Analiz 17 – Fatura itirazları ve şikâyetler sıcakla birlikte artıyor mu? (Gediz ve Aydem Perakende kamuya açık raporları)

Hipotez H3: fatura kaynaklı başvurular en sıcak aydan sonra artar.
Veri: data/gediz/ (12-B aylık ticari kalite göstergeleri, şikâyet özet raporları), EPİAŞ il bazlı İzmir mesken 2025,
Open-Meteo İzmir aylık sıcaklık. Gediz'in hizmet bölgesi İzmir ve Manisa; İzmir göstergesi temsilî olarak kullanılır.
Aydem bloğu (data/aydem/): aynı göstergeler; hizmet bölgesi Aydın, Denizli, Muğla. Sıcaklık Aydın ve Denizli ortalaması,
tüketim üç ilin EPİAŞ mesken toplamı (data/epias_il/il_segment_aylik_2023_2026.csv).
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

# --- Aydem Perakende (İzmir dışındaki üç il: Aydın, Denizli, Muğla) ---
ka = pd.read_csv(DATA / "aydem" / "ticari_kalite_12B_aylik.csv")
ka["itiraz"] = ka.fatura_odeme_itirazi_1 + ka.fatura_odeme_itirazi_2
sa = pd.read_csv(DATA / "aydem" / "sikayet_ozet_aylik.csv")
sa["k2_binde"] = sa.K2_fatura_tutari / sa.rapordaki_tuketici_sayisi * 1000
Ta = (hava("aydin").t.resample("MS").mean() + hava("denizli").t.resample("MS").mean()) / 2
ay = {}
for y in [2023, 2024, 2025]:
    v = ka[ka.yil == y].set_index("ay").itiraz
    ay[f"itiraz_{y}"] = {"aylik": v.tolist(), "tepe_ay": int(v.idxmax()), "agustos_haziran_orani": round(float(v[8] / v[6]), 2),
                         "en_yuksek_uc_ay": sorted(int(m) for m in v.nlargest(3).index)}
va25 = ka[ka.yil == 2025].set_index("ay").itiraz.values
E = pd.read_csv(DATA / "epias_il" / "il_segment_aylik_2023_2026.csv")
mes3 = E[(E.il.isin(["aydin", "denizli", "mugla"])) & (E.yil == 2025)].groupby("ay").mesken.sum().sort_index()
mes2 = E[(E.il.isin(["izmir", "manisa"])) & (E.yil == 2025)].groupby("ay").mesken.sum().sort_index()
ay["korelasyon"] = {"2025_itiraz_ile_uc_il_mesken_tuketimi_ayni_ay": r(va25, mes3.values),
                    "2025_itiraz_ile_uc_il_mesken_tuketimi_onceki_ay": r(va25[1:], mes3.values[:-1]),
                    "2025_itiraz_ile_sicaklik_ayni_ay": r(va25, Ta["2025"].values),
                    "not": "Mesken tüketimi hem yazın (soğutma) hem kışın (ısınma) yükseliyor; itiraz da öyle. Sıcaklıkla doğrusal ilişki bu yüzden zayıf, tüketimle güçlü."}
out["korelasyon"]["2025_gediz_itiraz_ile_izmir_manisa_mesken_ayni_ay"] = r(v25, mes2.values)
sa25 = sa[sa.ay.str.startswith("2025")].reset_index(drop=True)
ay["sikayet_K2_binde_2025"] = {"aylik": sa25.k2_binde.round(2).tolist(), "agustos": round(float(sa25.k2_binde[7]), 2),
                              "yil_medyani": round(float(sa25.k2_binde.median()), 2)}
ay["ekim_2024_kirilmasi"] = "Fatura Ödeme İtirazları 1, Gediz'de olduğu gibi Aydem'de de Ekim 2024'te ~1.300'den ~300'e düşüyor; iki şirkette aynı ay olması tanım/süreç değişikliğine işaret ediyor."
out["aydem"] = ay
out["iki_sirket_ozet"] = "2025'te iki şirketin de fatura itirazı tepe ayı Ağustos; K2 (fatura tutarı) şikâyeti de iki şirkette Ağustos 2025'te yılın en yüksek değerinde."
json.dump(out, open(RESULTS / "17_fatura_itiraz.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
