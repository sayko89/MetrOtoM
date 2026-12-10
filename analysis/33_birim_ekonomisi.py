"""Analiz 33 - Birim ekonomisi ve duyarlılık (TAHMİN).

Girdiler (hepsi repo içinden ya da açıkça varsayım):
- Fayda: 1,77 TL/MWh (2025 ön test, Analiz 27/30).
- Hacim: Aydem + Gediz saatlik ölçülen hacim ~5 TWh (Analiz 30); 3 ve 8 TWh duyarlılık için.
- Gider: 2. yıl 3,0 mn TL (finans planı).
- Şirket başı hizmet maliyeti (varsayım): bulut/veri 0,15 mn TL (plandaki 0,30'un yarısı)
  + destek 0,5 kişi x 45 bin TL x 12 ay = 0,27 mn TL -> 0,42 mn TL/yıl.
- Gelir modeli (10 Aralık mentor geri bildirimi): bir ana gelir = ölçülen kazançtan pay (kullandıkça öde),
  bir yan gelir = abone başına ücret (şirket öder, ~1 TL/aktif abone/yıl). Ücretli pilot ve ayrı kurulum yok;
  pilot BİGG / TENMAK TUGEP ile.
Çıktı: results/33_birim_ekonomisi.json
"""
import json, math, pathlib

FAYDA = 1.77            # TL/MWh
GIDER_Y2 = 3.0          # mn TL
SIRKET_HIZMET = 0.15 + 0.5 * 45_000 * 12 / 1e6   # mn TL/yıl/şirket
KURULUM_Y2 = 0.0        # mn TL; ayrı kurulum geliri yok (v2)
PAYLAR = [0.15, 0.25, 0.35]
HACIMLER = [3, 5, 8]    # TWh (iki şirketin lisanslı hacmi toplamı)

tablo = []
for p in PAYLAR:
    for h in HACIMLER:
        lisans = p * FAYDA * h  # TWh*TL/MWh = mn TL
        gelir = lisans + KURULUM_Y2
        net = gelir - GIDER_Y2
        tablo.append({"fayda_payi": p, "TL_MWh": round(p * FAYDA, 2), "hacim_TWh": h,
                      "lisans_mn_TL": round(lisans, 2), "gelir_y2_mn_TL": round(gelir, 2),
                      "net_y2_mn_TL": round(net, 2), "basabas_y2": net >= 0})

# Şirket başı (temel: %25, 2,5 TWh/şirket)
lisans_sirket = 0.25 * FAYDA * 2.5
brut_marj = (lisans_sirket - SIRKET_HIZMET) / lisans_sirket
# Sabit gider (şirket başı hizmet dışı) ve başabaş şirket sayısı
sabit = GIDER_Y2 - 2 * SIRKET_HIZMET
katki = lisans_sirket - SIRKET_HIZMET
basabas_sirket = sabit / katki
# Kaç TWh'de (temel %25) başabaş?
basabas_twh = (GIDER_Y2 - KURULUM_Y2) / (0.25 * FAYDA)

out = {
    "etiket": "TAHMİN - gerçek veriyle (şirketin tahmini, portföy hacmi) temellendirilecek",
    "girdiler": {"fayda_TL_MWh": FAYDA, "gider_y2_mn_TL": GIDER_Y2,
                 "sirket_basi_hizmet_mn_TL": round(SIRKET_HIZMET, 2),
                 "kurulum_y2_mn_TL": KURULUM_Y2},
    "sirket_basi_temel": {"hacim_TWh": 2.5, "lisans_mn_TL": round(lisans_sirket, 2),
                          "hizmet_maliyeti_mn_TL": round(SIRKET_HIZMET, 2),
                          "brut_marj_%": round(100 * brut_marj, 1),
                          "katki_mn_TL": round(katki, 2)},
    "sabit_gider_mn_TL": round(sabit, 2),
    "basabas_sirket_sayisi": round(basabas_sirket, 2),
    "basabas_hacim_TWh_pay25": round(basabas_twh, 2),
    "duyarlilik": tablo,
}
p = pathlib.Path(__file__).resolve().parents[1] / "results" / "33_birim_ekonomisi.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(json.dumps({k: v for k, v in out.items() if k != "duyarlilik"}, ensure_ascii=False, indent=1))
for r in tablo:
    print(r["fayda_payi"], r["hacim_TWh"], r["lisans_mn_TL"], r["gelir_y2_mn_TL"], r["net_y2_mn_TL"])

# --- 3. yıl: şirket sayısına göre (TAHMİN) ---
# Gider 3. yıl 4,90 mn TL (finans planı, 6 kişi; 4 şirkete kadar hizmet dahil kabul),
# 4'ün üstündeki her şirket için +0,42 hizmet. Yeni şirket başı kurulum 0,2.
# Bildirim modülü: 1 mn aktif abone x ~1 TL = 1,0 mn TL (varsayım, ayrı satır).
GIDER_Y3 = 4.90
yil3 = []
for n in [3, 4, 6]:
    lisans = n * lisans_sirket
    kurulum = 0.0
    gider = GIDER_Y3 + max(n - 4, 0) * SIRKET_HIZMET
    net = lisans + kurulum - gider
    yil3.append({"sirket": n, "lisans": round(lisans, 2), "kurulum": round(kurulum, 2),
                 "gider": round(gider, 2), "net_bildirimsiz": round(net, 2),
                 "net_bildirimli": round(net + 1.0, 2)})
out["yil3_sirket_sayisina_gore"] = yil3
# Ekip maliyeti (finans planı): kişi başı aylık işveren maliyeti
out["ekip_kisi_basi_aylik_TL"] = {"yil1": round(0.67e6 / 4 / 12), "yil2": round(2.16e6 / 4 / 12),
                                  "yil3": round(3.60e6 / 6 / 12)}
p.write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(yil3, out["ekip_kisi_basi_aylik_TL"])
