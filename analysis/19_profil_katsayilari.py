"""Analiz 19 – Resmî profil katsayıları havayı taşıyor mu?

Soru: Saatlik sayacı olmayan aboneler, dağıtım şirketinin profil katsayılarıyla uzlaştırılır
(uzlaştırılan saatlik tüketim = aylık okuma × o saatin katsayısı). Bu katsayılar gerçekleşen havayı
yansıtıyorsa sentetik bir "Ege saatlik portföyü" kurmak ve modeli onda test etmek anlamlı olurdu; yansıtmıyorsa
böyle bir test döngüsel olur (havayı serinin içine biz koymuş oluruz).

Veri: EPİAŞ Şeffaflık, Çarpan Değeri (profil katsayısı) servisi, POST /electricity-service/v1/consumption/data/multiple-factor
  distributionId: 1024 = GDZ (İzmir, Manisa), 1005 = ADM (Aydın, Denizli, Muğla); meterReadingType 3 = tek zamanlı;
  subscriberProfileGroup: 89 = Mesken-AG, 73 = Ticarethane-AG, 88 = Tarımsal Sulama-AG; 2025'in 12 ayı, saatlik.
  Günlük ortalama sıcaklık: Open-Meteo arşivi (GDZ için İzmir, ADM için Aydın, Denizli, Bodrum ortalaması).
Yöntem: Her ay için günlük katsayı toplamı ile günlük sıcaklık korelasyonu; ayrıca haftanın günü etkisi
  (ay içinde aynı haftagününün ortalamasına göre sapma) arındırılarak tüm yıl birleşik korelasyon.

Çalıştırma: EPİAŞ hesabıyla alınan TGT, EPIAS_TGT ortam değişkeninde olmalı. 9 Aralık 2026'daki çalıştırma
tarayıcıdaki oturumla aynı sorgularla yapıldı; sonuç results/19_profil_katsayilari.json.
"""
import json, os
import numpy as np, pandas as pd, requests
from ortak import RESULTS

API = "https://seffaflik.epias.com.tr/electricity-service/v1/consumption/data/multiple-factor"
DAG = {1024: ("GDZ", [(38.4886, 27.1099)]), 1005: ("ADM", [(37.8559, 27.8686), (37.8559, 29.0751), (37.0826, 27.4637)])}
GRP = {89: "mesken", 73: "ticarethane_AG", 88: "tarimsal_sulama_AG"}


def katsayi(dist, grp, ay):
    r = requests.post(API, headers={"TGT": os.environ["EPIAS_TGT"]}, timeout=60,
                      json={"period": f"2025-{ay:02d}-01T00:00:00+03:00", "distributionId": dist,
                            "meterReadingType": 3, "subscriberProfileGroup": grp})
    r.raise_for_status()
    d = pd.DataFrame(r.json()["items"])
    return pd.Series(d.multiplier.values, index=pd.to_datetime(d.time.str[:19]))


def sicaklik(noktalar):
    s = []
    for la, lo in noktalar:
        j = requests.get("https://archive-api.open-meteo.com/v1/archive", timeout=60, params=dict(
            latitude=la, longitude=lo, start_date="2025-01-01", end_date="2025-12-31",
            daily="temperature_2m_mean", timezone="Europe/Istanbul")).json()["daily"]
        s.append(pd.Series(j["temperature_2m_mean"], index=pd.to_datetime(j["time"])))
    return pd.concat(s, axis=1).mean(axis=1)


if __name__ == "__main__":
    out = {}
    for dist, (ad, nokta) in DAG.items():
        T = sicaklik(nokta)
        for grp, seg in GRP.items():
            aylik, ra, rb = [], [], []
            for ay in range(1, 13):
                k = katsayi(dist, grp, ay)
                g = k.resample("D").sum(); t = T.reindex(g.index)
                aylik.append(round(float(np.corrcoef(g, t)[0, 1]), 2))
                w = g.index.dayofweek
                ra += list(g / g.groupby(w).transform("mean") - 1); rb += list(t - t.groupby(w).transform("mean"))
            out[f"{ad}_{seg}"] = {"aylik_r_gunluk_katsayi_sicaklik": aylik,
                                  "haftagunu_arindirilmis_r": round(float(np.corrcoef(ra, rb)[0, 1]), 3)}
    json.dump(out, open(RESULTS / "19_profil_katsayilari.json", "w"), ensure_ascii=False, indent=1)
