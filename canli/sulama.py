"""Kullanım senaryosu dayanağı: sulama elektriği ile FAO-56 ET0 ilişkisi (İzmir 2025, aylık) ve Manisa payı."""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from ortak import hava, epias_il, ROOT

def et0_cekirdek(tmax, tmin, ea, u2, rs, lat, J, z=50):
    """FAO-56 Penman-Monteith, Denklem 6 (mm/gün). ea kPa, u2 m/s (2 m), rs MJ/m²/gün, lat derece, J yılın günü.
    Doğrulama: tests/test_et0.py, FAO-56 Örnek 18 (Uccle, 6 Temmuz) → 3,9 mm/gün."""
    tm = (tmax + tmin) / 2
    P = 101.3 * ((293 - 0.0065 * z) / 293) ** 5.26; g = 0.000665 * P
    es = lambda T: 0.6108 * np.exp(17.27 * T / (T + 237.3))
    es_ = (es(tmax) + es(tmin)) / 2
    D = 4098 * es(tm) / (tm + 237.3) ** 2
    phi = np.radians(lat); dr = 1 + 0.033 * np.cos(2 * np.pi * J / 365); dl = 0.409 * np.sin(2 * np.pi * J / 365 - 1.39)
    ws = np.arccos(-np.tan(phi) * np.tan(dl))
    Ra = 24 * 60 / np.pi * 0.082 * dr * (ws * np.sin(phi) * np.sin(dl) + np.cos(phi) * np.cos(dl) * np.sin(ws))
    Rso = (0.75 + 2e-5 * z) * Ra; Rns = 0.77 * rs
    Rnl = 4.903e-9 * ((tmax + 273.16) ** 4 + (tmin + 273.16) ** 4) / 2 * (0.34 - 0.14 * np.sqrt(ea)) * (1.35 * np.clip(rs / Rso, 0.3, 1) - 0.35)
    Rn = Rns - Rnl
    et0 = (0.408 * D * Rn + g * 900 / (tm + 273) * u2 * (es_ - ea)) / (D + g * (1 + 0.34 * u2))
    return np.maximum(et0, 0), {"Ra": Ra, "Rso": Rso, "Rnl": Rnl, "Rn": Rn, "D": D, "g": g, "es": es_}


def et0_gunluk(h, lat, z=50):
    """Saatlik Open-Meteo verisinden günlük ET0 (mm/gün). Gerçek buhar basıncı günlük ortalama nemden (FAO-56 Denk. 19)."""
    d = pd.DataFrame({"tmax": h.t.resample("D").max(), "tmin": h.t.resample("D").min(), "rh": h.rh.resample("D").mean(),
                      "u10": h.ws.resample("D").mean() / 3.6, "rs": h.rad.resample("D").sum() * 0.0036})
    es = lambda T: 0.6108 * np.exp(17.27 * T / (T + 237.3))
    ea = (es(d.tmax) + es(d.tmin)) / 2 * d.rh / 100
    u2 = d.u10 * 4.87 / np.log(67.8 * 10 - 5.42)
    v, _ = et0_cekirdek(d.tmax, d.tmin, ea, u2, d.rs, lat, d.index.dayofyear.values, z)
    return pd.Series(v, index=d.index)

if __name__ == "__main__":
    il = epias_il()
    iz = il[(il.il == "izmir") & (il.segment == "Tarımsal Sulama")].set_index("ay").toplam.sort_index()
    e = et0_gunluk(hava("izmir").loc["2025"], 38.49)
    em = e.groupby(e.index.month).sum()
    r = float(np.corrcoef(iz.values, em.loc[iz.index].values)[0, 1])
    mn = il[il.il == "manisa"].pivot_table(index="ay", columns="segment", values="toplam", aggfunc="sum")
    pay_tem = float(mn.loc[7, "Tarımsal Sulama"] / mn.loc[7].sum() * 100)
    kat = float((mn.loc[7, "Tarımsal Sulama"] / 31) / (mn.loc[4, "Tarımsal Sulama"] / 30))
    em_m = et0_gunluk(hava("manisa").loc["2025"], 38.63).groupby(lambda t: t.month).mean()
    out = {"izmir_sulama_MWh_2025": iz.round(0).astype(int).tolist(), "izmir_et0_mm_ay_2025": em.round(0).astype(int).tolist(),
           "korelasyon_r": round(r, 2), "manisa_temmuz_sulama_payi_%": round(pay_tem, 1),
           "manisa_sulama_gunluk_kat_nisan_temmuz": round(kat, 1), "manisa_et0_gunluk_ort_mm": em_m.round(1).tolist()}
    json.dump(out, open(ROOT / "results" / "10_sulama_et0.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False))
