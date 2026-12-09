"""Panel üretimi (GES'li abone senaryosu): sitedeki basit modelin iki aşamalı doğrulaması.

1) Girdi doğrulaması: Open-Meteo 2025 Manisa güneş ışınımı, MGM'nin resmi uzun yıllar güneşlenme
   süresinden (1930–2025) FAO-56 Ångström denklemiyle (Denk. 35) hesaplanan ışınımla aylık karşılaştırılır.
2) Model doğrulaması: sitedeki basit model (aylık eğim katsayısı + PVWatts sıcaklık kaybı), fizik tabanlı
   pvlib referans zinciriyle (Erbs ayrıştırma → Hay-Davies eğik yüzey → SAPM hücre sıcaklığı → PVWatts DC
   → PVWatts evirici) 2025'in her günü için karşılaştırılır.
Panel: 1 kWp, 30° eğim, güneye bakan, %14 sistem kaybı (PVWatts varsayılanı), evirici verimi %96.
Çıktı: results/15_gunes_dogrulama.json ve sitedeki katsayılar.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd, pvlib
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from ortak import ROOT, hava

LAT, LON, Z = 38.6292, 27.4286, 70
EGIM, KAYIP, EVR, GAMMA = 30, 0.14, 0.96, -0.004
MGM_GUNESLENME = [2.7, 3.7, 5.1, 6.2, 8.1, 10.1, 10.8, 10.2, 8.6, 6.2, 3.9, 2.3]  # saat/gün, MGM Manisa 1930–2025

h = hava("manisa").loc["2025"].copy()
h.index = h.index.tz_localize("Europe/Istanbul", nonexistent="shift_forward", ambiguous="NaT")
h = h[h.index.notna()]
# --- 1) Girdi doğrulaması (Ångström, FAO-56 Denk. 35, as=0,25 bs=0,50)
ay_rs_om = (h.rad.resample("D").sum() * 0.0036).groupby(lambda t: t.month).mean()  # MJ/m²/gün
def ra_N(J):
    phi = np.radians(LAT); dr = 1 + 0.033 * np.cos(2 * np.pi * J / 365); dl = 0.409 * np.sin(2 * np.pi * J / 365 - 1.39)
    ws = np.arccos(-np.tan(phi) * np.tan(dl))
    return 24 * 60 / np.pi * 0.082 * dr * (ws * np.sin(phi) * np.sin(dl) + np.cos(phi) * np.cos(dl) * np.sin(ws)), 24 / np.pi * ws
ort_J = [17, 47, 75, 105, 135, 162, 198, 228, 258, 288, 318, 344]  # FAO-56 aylık temsilî günler
ay_rs_mgm = []
for m, J in enumerate(ort_J):
    Ra, N = ra_N(J); ay_rs_mgm.append((0.25 + 0.5 * MGM_GUNESLENME[m] / N) * Ra)
ay_rs_mgm = pd.Series(ay_rs_mgm, index=range(1, 13))
girdi_fark = ((ay_rs_om / ay_rs_mgm - 1) * 100).round(1)
# --- 2) pvlib referansı
sp = pvlib.solarposition.get_solarposition(h.index, LAT, LON, altitude=Z)
erb = pvlib.irradiance.erbs(h.rad, sp.zenith, h.index)
dni_extra = pvlib.irradiance.get_extra_radiation(h.index)
poa = pvlib.irradiance.get_total_irradiance(EGIM, 180, sp.apparent_zenith, sp.azimuth, erb["dni"], h.rad, erb["dhi"],
                                            dni_extra=dni_extra, model="haydavies", albedo=0.2)["poa_global"].fillna(0)
tc_ref = pvlib.temperature.sapm_cell(poa, h.t, h.ws / 3.6, **pvlib.temperature.TEMPERATURE_MODEL_PARAMETERS["sapm"]["open_rack_glass_polymer"])
pdc = pvlib.pvsystem.pvwatts_dc(poa, tc_ref, 1000, GAMMA) * (1 - KAYIP)
pac = pvlib.inverter.pvwatts(pdc, 1000 / EVR).clip(lower=0) / 1000  # kW
ref_gun = pac.resample("D").sum()
# --- Sitedeki basit model: aylık eğim katsayısı k_ay = Σpoa/Σghi (2025'ten), hücre sıcaklığı NOCT yaklaşımı
k_ay = (poa.groupby(poa.index.month).sum() / h.rad.groupby(h.index.month).sum()).round(3)
def basit(ghi, t, ay):
    g = ghi * k_ay.loc[ay].values
    tc = t + g * (45 - 20) / 800
    return np.clip(g / 1000 * (1 + GAMMA * (tc - 25)) * (1 - KAYIP) * EVR, 0, None)
bas = pd.Series(basit(h.rad.values, h.t.values, h.index.month), index=h.index)
bas_gun = bas.resample("D").sum()
ok = ref_gun > 0.2
gunluk_hata = float((abs(bas_gun[ok] - ref_gun[ok]) / ref_gun[ok]).mean() * 100)
# saatlik "en verimli saatler" tutarlılığı: günün en üretken 4 saatinin örtüşmesi
def tepe(s):
    return s.groupby(s.index.date).apply(lambda d: set(d.nlargest(4).index.hour))
ortusme = float(np.mean([len(a & b) / 4 for a, b in zip(tepe(bas), tepe(pac))]))
out = {"girdi_dogrulama": {"aciklama": "Open-Meteo 2025 / MGM güneşlenmesinden Ångström ile ışınım, aylık fark %",
                           "openmeteo_MJ": ay_rs_om.round(2).tolist(), "mgm_angstrom_MJ": ay_rs_mgm.round(2).tolist(),
                           "fark_%": girdi_fark.tolist(), "yillik_fark_%": round(float((ay_rs_om.mean() / ay_rs_mgm.mean() - 1) * 100), 1)},
       "pvlib_referans_yillik_kWh_kWp": round(float(ref_gun.sum()), 0),
       "basit_model_yillik_kWh_kWp": round(float(bas_gun.sum()), 0),
       "basit_model_gunluk_ortalama_hata_%": round(gunluk_hata, 1),
       "en_verimli_4_saat_ortusmesi_%": round(ortusme * 100, 1),
       "site_egim_katsayilari": k_ay.tolist(),
       "varsayimlar": {"egim": EGIM, "yon": "güney", "sistem_kaybi": KAYIP, "evirici": EVR, "gamma": GAMMA}}
json.dump(out, open(ROOT / "results" / "15_gunes_dogrulama.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
