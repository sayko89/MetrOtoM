"""Analiz 21 – Bildirimi hangi güne harcamalı? Sıcaklığa göre mi, perakendecinin maliyetine göre mi?

Soru: Haftada en fazla 2 bildirim kuralı (docs/bildirim-tasarimi.md) bildirimi kıt bir kaynak yapıyor. Aynı tahminden hem
aboneye hem perakendeciye değer üretmek için bildirim, perakendecinin en pahalı saatlerine harcanmalı. Bu kural sıcaklığa
göre seçimden daha fazla değer üretir mi? Ve bildirimin etkisini tahmine geri yansıtmak (kapalı döngü) dengesizliği ne kadar
değiştirir?

Veri: Analiz 7'nin 2024 Mart–Aralık saatlik çıktısı (Türkiye geneli tüketim, PTF, SMF, 2 gün önceki gerçek hava
tahminiyle MetrOtoM tahmini B_tahmin ve hava girdisiz tahmin A_takvim).
Bildirim etkisi: uyarı günü 13:00–18:00 tüketimi k = 0,038 × 0,20 × 0,656 ≈ %0,5 düşer (canli/dongu.py; Brandon ve ark. 2019).
Bildirim bir gün önce öğleden sonra gider; o saatte ertesi günün gün öncesi PTF'si açıklanmış olur (GÖP ~13:30), yani fiyat
seçimde kullanılabilir.

Stratejiler (her ISO haftasında en fazla 2 gün; yalnız Haziran–Eylül):
- sicaklik: tahmin edilen hava etkisi (B_tahmin − A_takvim, 13–18) en büyük 2 gün
- fiyat: 13–18 ortalama PTF'nin ayın ortalama PTF'sinden farkı en büyük 2 gün
- sicak_ve_fiyat: hava etkisi +%3'ü geçen günler arasından fiyata göre en iyi 2 gün (yoksa gönderme)
- rastgele: rastgele 2 gün (1.000 tekrar ortalaması)
Değer ölçüsü: azalan MWh × (o saatin PTF'si − ayın ortalama PTF'si). Perakendecinin ortalama alım maliyetinin üstündeki
saatlerde azalan tüketim kazançtır; altındakinde satış kaybıdır. Ayrıca açık ve kapalı döngüde yaklaşık dengesizlik maliyeti.
"""
import json
import numpy as np, pandas as pd
from ortak import RESULTS

K = 0.038 * 0.20 * 0.656
r = pd.read_csv(RESULTS / "07_tahminle_tahminler.csv", parse_dates=["Tarih"]).set_index("Tarih")
r["ay_ptf"] = r.ptf.groupby(r.index.to_period("M")).transform("mean")
yaz0 = r["2024-06-01":"2024-09-30"].copy()
yaz0["gun"] = yaz0.index.normalize()
SAAT_PROFILI = (yaz0.ptf - yaz0.ay_ptf).groupby(yaz0.index.hour).mean().round(0)


def hazirla(bas, son):
    global yaz, w
    yaz = yaz0.copy(); yaz["pencere"] = (yaz.index.hour >= bas) & (yaz.index.hour < son)
    w = yaz[yaz.pencere].groupby("gun").agg(B=("B_tahmin", "sum"), A=("A_takvim", "sum"), ptf=("ptf", "mean"), ay=("ay_ptf", "mean"))
    w["hava_etkisi"] = w.B / w.A - 1
    w["fiyat_farki"] = w.ptf - w.ay
    w["hafta"] = w.index.isocalendar().week.values


def sec(skor, kosul=None):
    d = w if kosul is None else w[kosul]
    return d.groupby("hafta", group_keys=False).apply(lambda g: g.nlargest(2, skor)).index if len(d) else []


def deger(gunler):
    m = yaz[yaz.gun.isin(gunler) & yaz.pencere]
    az = m.y * K
    return float((az * (m.ptf - m.ay_ptf)).sum()), float(az.sum())


def dengesizlik(y, poz, ptf, smf):
    e = y - poz
    return float((e.clip(lower=0) * (np.maximum(ptf, smf) * 1.03 - ptf) + (-e).clip(lower=0) * (ptf - np.minimum(ptf, smf) * 0.97)).sum())


out = {"varsayim_k": round(K, 4), "donem": "2024 Haziran–Eylül, Türkiye geneli (Analiz 7 çıktısı)", "stratejiler": {}, "gunler": {},
       "yaz_saatlik_PTF_eksi_ay_ortalamasi_TL_MWh": {int(k): float(v) for k, v in SAAT_PROFILI.items()}}
rng = np.random.default_rng(0)
for pad, (bas, son) in {"ogle_13_18": (13, 18), "aksam_18_22": (18, 22)}.items():
  hazirla(bas, son)
  S = {"sicaklik": sec("hava_etkisi"), "fiyat": sec("fiyat_farki"), "sicak_ve_fiyat": sec("fiyat_farki", w.hava_etkisi > 0.03)}
  rast = [deger(w.groupby("hafta", group_keys=False).apply(lambda g: g.sample(min(2, len(g)), random_state=int(rng.integers(1e9)))).index)[0] for _ in range(1000)]
  out["stratejiler"][f"{pad}_rastgele_fiyat_degeri_TL"] = round(float(np.mean(rast)))
  for ad, g in S.items():
      v, mwh = deger(g)
      m = yaz.gun.isin(g) & yaz.pencere
      y2 = yaz.y - np.where(m, yaz.y * K, 0)
      acik = dengesizlik(y2, yaz.B_tahmin, yaz.ptf, yaz.smf)
      kapali = dengesizlik(y2, yaz.B_tahmin - np.where(m, yaz.B_tahmin * K, 0), yaz.ptf, yaz.smf)
      yarim = dengesizlik(yaz.y - np.where(m, yaz.y * K / 2, 0), yaz.B_tahmin - np.where(m, yaz.B_tahmin * K, 0), yaz.ptf, yaz.smf)
      out["stratejiler"][f"{pad}_{ad}"] = {"bildirim_gunu": len(g), "azalan_MWh": round(mwh), "fiyat_degeri_TL": round(v),
                                "MWh_basina_deger_TL": round(v / mwh, 1) if mwh else None,
                                "ortalama_pencere_PTF_farki_TL_MWh": round(float(w.loc[g, "fiyat_farki"].mean()), 1) if len(g) else None,
                                "yaz_dengesizlik_TL_acik_dongu": round(acik), "yaz_dengesizlik_TL_kapali_dongu": round(kapali),
                                "kapali_dongu_tepki_yariya_inerse_TL": round(yarim)}
  out["gunler"].update({f"{pad}_{k}": [str(d.date()) for d in v] for k, v in S.items()})
taban = dengesizlik(yaz.y, yaz.B_tahmin, yaz.ptf, yaz.smf)
out["yaz_dengesizlik_TL_bildirimsiz"] = round(taban)
out["not"] = ("TL değerleri Türkiye geneli tüketim üzerinden ve basitleştirilmiş dengesizlik kuralıyla (%3 marj) hesaplandı; büyüklük değil "
              "stratejilerin sıralaması ve oranları anlamlıdır. k (%0,5) pilotta ölçülecek; değer k ile doğrusal ölçeklenir. "
              "Profilli abonede saatlik fiyat farkı uzlaştırmaya yansımaz (Analiz 19); bu değer saatlik ölçülen hacim için geçerlidir.")
st = out["stratejiler"]
out["sonuc"] = {
    "pencere": "Yaz öğleden sonrası (13–18) güneş üretimi yüzünden ucuz: sıcak günlerde PTF ay ortalamasının 200–1.000 TL/MWh altında. "
               "13–18'e sıcaklığa göre bildirim perakendeciye MWh başına {:.0f} TL kaybettiriyor; 18–22 penceresi {:.0f} TL kazandırıyor.".format(
                   -st["ogle_13_18_sicaklik"]["MWh_basina_deger_TL"], st["aksam_18_22_sicaklik"]["MWh_basina_deger_TL"]),
    "secim": "Akşam penceresinde günü gün öncesi fiyata göre seçmek MWh başına {:.0f} TL, sıcaklığa göre seçmek {:.0f} TL (%{:.0f} fark). "
             "Sıcaklığa göre seçim rastgele seçimden iyi değil ({} mn TL'ye karşı rastgele {} mn TL).".format(
                 st["aksam_18_22_fiyat"]["MWh_basina_deger_TL"], st["aksam_18_22_sicaklik"]["MWh_basina_deger_TL"],
                 (st["aksam_18_22_fiyat"]["MWh_basina_deger_TL"] / st["aksam_18_22_sicaklik"]["MWh_basina_deger_TL"] - 1) * 100,
                 f'{st["aksam_18_22_sicaklik"]["fiyat_degeri_TL"] / 1e6:.1f}'.replace(".", ","), f'{st["aksam_18_22_rastgele_fiyat_degeri_TL"] / 1e6:.1f}'.replace(".", ",")),
    "kapali_dongu": "Etki %0,5 iken açık ve kapalı döngü arasındaki dengesizlik farkı yazlık toplamın ±%0,1'i içinde: bugünkü erişimde "
                    "döngünün dengesizliğe etkisi gürültü düzeyinde. Döngü erişim büyüdükçe (bildirim alan abone payı) önem kazanır; "
                    "asıl işlevi tepkiyi ölçüp katsayıyı güncellemek.",
    "abone_tarafi": "18–22, üç zamanlı tarifenin puant dilimi (17–22) ile örtüşüyor: üç zamanlı abone bu saatte azaltınca kendi faturası da düşüyor, "
                    "teşvikler hizalanıyor. Tek zamanlı abonede fatura etkisi yok; ona yıllık sınır uyarısı ve kampanya/puan.",
    "uyari": "Brandon ve ark. (2019) etkisi 13–18 için ölçüldü; 18–22 için aynı tepkiyi varsaydık, pilotta ölçülecek."}
json.dump(out, open(RESULTS / "21_bildirim_zamanlamasi.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "gunler"}, ensure_ascii=False, indent=1))
