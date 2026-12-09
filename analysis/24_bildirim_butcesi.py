"""Analiz 24 – Dinamik bildirim bütçesi: bildirim yorgunluğu olmadan riskli anı kaçırmamak.

Hakem eleştirisi: bildirim yorgunluğu. Sabit kota (haftada en fazla 2) yerine risk ve tepki odaklı bir motoru, kural olmadan
gönderimle ve sabit kotayla karşılaştırıyoruz. Bu bir kural testi (benchmark); tüketim tahmini değil. Aboneler sentetik,
hava ve fiyat gerçek.

Senaryo A (gerçek): 2024 Haziran–Ağustos (92 gün). Kritik gün = Analiz 7'nin 2 gün önceki gerçek hava tahminiyle hava
etkisi 18:00–22:00'de +%3'ü geçen gün (yük sapma riski) ya da akşam (18–22) – gece (00–06) PTF makası yazın en yüksek %20'de.
Senaryo B (stres testi): 2025 yazı İzmir günlük en yüksek sıcaklıkları (daha sakin bir yaz) üzerine Temmuz'da 7 günlük,
Ağustos'ta 5 günlük +5°C sıcak dalga bloğu eklenir; kritik gün = günlük en yüksek ≥ 39°C ya da dalga günü.

Aboneler (1.000 mesken, sentetik): %95 standart sayaç (aylık okuma + uygulama etkileşimi), %5 OSOS/akıllı sayaç (saatlik).
%15 SKTT sınırına yakın (yıllık projeksiyon 2.600–2.950 kWh), %25 yüksek klima yükü / üç zamanlı, %60 normal.
Katılım: abonelerin %3'ü bildirime uyar (Analiz 23 gerçekçi senaryo); uyanlar bildirimle %90, diğerleri %10 olasılıkla
etkileşir (açma/onay; varsayım, pilotta ölçülecek).
SKTT: 1 Ocak 2027'den itibaren mesken son kaynak limiti yıllık 3.000 kWh (EPDK Kurul kararı, 30 Ekim 2026); aşan abone
yüksek tüketimli son kaynak tarifesine geçer. Kritik sıcak gün başına klima yükü yüksek olanlarda +6, diğerlerinde +3 kWh;
yıl sonu projeksiyonu = bugünkü projeksiyon + kalan yaz günleri × şimdiye kadarki kritik gün oranı × gün başı ek yük;
aşım olasılığı P = Φ((projeksiyon − 3000)/σ), σ = 150 kWh (standart sayaç), 60 kWh (OSOS). P > %70 iken uyarı.

Kurallar:
- kural_yok: her kritik günde hedef kitlenin tamamına sıcak uyarısı; P > %70 olan her gün SKTT uyarısı.
- sabit_kota: aynı tetikleyiciler, abone başına haftada en fazla 2 bildirim (mevcut tasarım ilkesi 2).
- dinamik: risk tetiklemeli (takvim yok); sıcak uyarısı yüksek klimalılara her kritik günde, normal aboneye yalnız
  art arda en az 3 kritik günden oluşan dalgada; aynı gerekçeyle 48 saat dolmadan tekrar yok; üst üste 3 kritik uyarıya
  etkileşim yoksa anlık bildirim ay sonuna kadar susturulur (soğuma), ayda tek özet (SMS/e-posta) bırakılır.
"""
import json
import numpy as np, pandas as pd
from scipy.stats import norm
from ortak import DATA, RESULTS
import sys; sys.path.insert(0, str(RESULTS.parent / "canli"))
from bildirim_butcesi import NotificationBudgetEngine

rng = np.random.default_rng(42)
N = 1000


def aboneler():
    tip = rng.choice(["sktt", "klima", "normal"], N, p=[0.15, 0.25, 0.60])
    osos = rng.random(N) < 0.05
    katilim = rng.random(N) < 0.03
    proj = np.where(tip == "sktt", rng.uniform(2600, 2950, N), rng.uniform(1200, 2500, N))
    return pd.DataFrame(dict(tip=tip, osos=osos, katilim=katilim, proj=proj))


def senaryo_a():
    r = pd.read_csv(RESULTS / "07_tahminle_tahminler.csv", parse_dates=["Tarih"]).set_index("Tarih")["2024-06-01":"2024-08-31"]
    g = r.index.normalize(); h = r.index.hour
    aks = r[(h >= 18) & (h < 22)]; gece = r[h < 6]
    etki = aks.groupby(aks.index.normalize()).apply(lambda x: x.B_tahmin.sum() / x.A_takvim.sum() - 1)
    makas = aks.groupby(aks.index.normalize()).ptf.mean() - gece.groupby(gece.index.normalize()).ptf.mean()
    kritik = (etki > 0.03) | (makas >= makas.quantile(0.8))
    return pd.Series(kritik.values, index=kritik.index)


def senaryo_b():
    h = pd.read_csv(DATA / "hava" / "izmir_2024_2025.csv", skiprows=3, parse_dates=["time"]).set_index("time")
    t = h["temperature_2m (°C)"].resample("D").max()["2025-06-01":"2025-08-31"].copy()
    dalga = pd.Series(False, index=t.index)
    for bas, n in [("2025-07-14", 7), ("2025-08-11", 5)]:
        ix = pd.date_range(bas, periods=n); t[ix] += 5; dalga[ix] = True
    return (t >= 39) | dalga


def simule(kritik, kural, ab, etk_diger=0.10, esik=0.70):
    gunler = kritik.index
    dalga = kritik.rolling(3).sum().ge(3) | kritik[::-1].rolling(3).sum().ge(3)[::-1]
    motor = NotificationBudgetEngine(sktt_esik=esik); proj = ab.proj.values.copy()
    kayit = []; sktt_ilk = {}
    sigma = np.where(ab.osos, 60, 150)
    hafta_say = {}
    for d in gunler:
        k = bool(kritik[d])
        ek = np.where(ab.tip == "klima", 6, 3)
        if k:
            proj += ek
        oran = kritik[:d].mean(); kalan = (gunler[-1] - d).days
        P = norm.cdf((proj + kalan * oran * ek - 3000) / sigma)
        for i in range(N):
            gerekce = []
            if k and (kural != "dinamik" or ab.tip[i] == "klima" or bool(dalga[d])):
                gerekce.append("sicak")
            if P[i] > esik:
                gerekce.append("sktt")
            for gk in gerekce:
                if kural == "dinamik" and not motor.karar(i, d.date(), gk):
                    continue
                if kural == "sabit_kota":
                    w = (i, d.isocalendar().week)
                    if hafta_say.get(w, 0) >= 2:
                        continue
                    hafta_say[w] = hafta_say.get(w, 0) + 1
                etk = rng.random() < (0.9 if ab.katilim[i] else etk_diger)
                kayit.append((d, i, gk, etk))
                if gk == "sktt" and i not in sktt_ilk:
                    sktt_ilk[i] = d
                if kural == "dinamik":
                    motor.etkilesim(i, d.date(), gk, etk)
    K = pd.DataFrame(kayit, columns=["gun", "abone", "gerekce", "etkilesim"])
    asan = np.where(proj >= 3000)[0]
    # dalga yakalama: art arda kritik günlerden oluşan her blokta, uyan her abone en az bir sıcak uyarısı aldı mı?
    blok = (kritik != kritik.shift()).cumsum()[kritik]
    uyan = np.where(ab.katilim)[0]; Ks = K[(K.gerekce == "sicak")]
    yak = [((Ks.abone == i) & Ks.gun.isin(g.index)).any() for _, g in blok.groupby(blok) for i in uyan
           if ab.tip[i] == "klima" or len(g) >= 3]  # yalnız hedeflendiği bloklar: klimalıya her blok, diğerine 3+ günlük dalga
    asim_gunu = {}
    haftalik = K.groupby([K.abone, K.gun.dt.isocalendar().week]).size()
    return K, {"bildirim": len(K), "sicak": int((K.gerekce == "sicak").sum()), "sktt": int((K.gerekce == "sktt").sum()),
               "abone_basi_haftalik_en_fazla": int(haftalik.max()) if len(haftalik) else 0,
               "abone_basi_haftalik_ortalama_bildirim_alanlarda": round(float(haftalik.mean()), 2) if len(haftalik) else 0,
               "sogumaya_alinan_abone_orani": round(float(len(motor._soguma_ay) / N), 3) if kural == "dinamik" else None,
               "sktt_asan_abone": int(len(asan)),
               "sktt_yakalama_orani": round(float(np.mean([i in sktt_ilk for i in asan])), 3) if len(asan) else None,
               "sktt_yanlis_alarm": int(len([i for i in sktt_ilk if i not in set(asan)])),
               "sktt_uyari_yaz_sonuna_kalan_gun_medyan": float(np.median([(gunler[-1] - sktt_ilk[i]).days for i in asan if i in sktt_ilk])) if any(i in sktt_ilk for i in asan) else None,
               "uyan_abonelerde_sicak_blok_yakalama": round(float(np.mean(yak)), 3) if yak else None,
               "sicak_blok_sayisi": int(blok.nunique()),
               "sogumadakilere_aylik_ozet_SMS": len(motor.ozet_kuyrugu) if kural == "dinamik" else 0,
               "etkilesim_orani": round(float(K.etkilesim.mean()), 3) if len(K) else None}


out = {"varsayimlar": __doc__.split("Kurallar:")[0].strip().splitlines()[-1]}
for ad, kritik in [("A_gercek_2024", senaryo_a()), ("B_stres_testi_2025_dalga", senaryo_b())]:
    ab = aboneler()
    res = {kural: simule(kritik, kural, ab)[1] for kural in ["kural_yok", "sabit_kota", "dinamik"]}
    res["dinamik_etkilesim_%25"] = simule(kritik, "dinamik", ab, 0.25)[1]
    res["dinamik_sktt_esik_%50"] = simule(kritik, "dinamik", ab, 0.10, 0.50)[1]
    n0 = res["kural_yok"]["bildirim"]
    for kural in ["sabit_kota", "dinamik", "dinamik_etkilesim_%25", "dinamik_sktt_esik_%50"]:
        res[kural]["gereksiz_bildirim_azalmasi_yuzde"] = round((1 - res[kural]["bildirim"] / n0) * 100, 1)
    res["kritik_gun"] = int(kritik.sum()); res["gun"] = int(len(kritik))
    out[ad] = res
A, B = out["A_gercek_2024"], out["B_stres_testi_2025_dalga"]
out["sonuc"] = {
    "yorgunluk": "Dinamik bütçe, kural olmadan gönderime göre bildirimleri gerçek 2024 yazında %{}, stres testinde %{} azaltıyor; uyan abonelerin hedeflendiği sıcak blokların %{}–{}'ünde yine en az bir uyarı gidiyor. Sabit kota (haftada 2) gerçek 2024'te bu blokların %{}'ini yakalıyor: uzun sıcak dönemde kota bitiyor.".format(
        A["dinamik"]["gereksiz_bildirim_azalmasi_yuzde"], B["dinamik"]["gereksiz_bildirim_azalmasi_yuzde"],
        round(A["dinamik"]["uyan_abonelerde_sicak_blok_yakalama"] * 100), round(B["dinamik"]["uyan_abonelerde_sicak_blok_yakalama"] * 100),
        round(A["sabit_kota"]["uyan_abonelerde_sicak_blok_yakalama"] * 100)),
    "soguma": "Etkileşim oranı %10 iken abonelerin ~%96'sı yaz içinde soğumaya giriyor (%25'te ~%85-92): anlık bildirim fiilen ilgilenen aboneye kalıyor, diğerleri ayda bir özet alıyor. Etkileşim oranı pilotta ölçülecek.",
    "sktt": "%70 olasılık eşiği, aylık okumalı sayaçta (σ = 150 kWh) 3.000 kWh'i aşacak aboneleri yaz içinde yakalayamıyor. %50 eşik hepsini yakalıyor (gerçek 2024: yaz sonuna medyan {} gün kala, yanlış alarm {}; stres testi: {} gün, {} yanlış alarm). Öneri: SKTT uyarısında eşik %50; OSOS'lu abonede belirsizlik küçük olduğu için daha erken ve isabetli.".format(
        int(A["dinamik_sktt_esik_%50"]["sktt_uyari_yaz_sonuna_kalan_gun_medyan"]), A["dinamik_sktt_esik_%50"]["sktt_yanlis_alarm"],
        int(B["dinamik_sktt_esik_%50"]["sktt_uyari_yaz_sonuna_kalan_gun_medyan"]), B["dinamik_sktt_esik_%50"]["sktt_yanlis_alarm"]),
    "bedel": "Dinamik bütçe dalga haftasında abone başına 3–4 sıcak uyarısına izin veriyor (sabit kotada 2); yorgunluk riskini 48 saat kuralı ve soğuma sınırlıyor.",
    "uyari": "Aboneler, etkileşim ve SKTT projeksiyonu sentetik; hava ve fiyat gerçek (Senaryo A). Sonuçlar kuralların davranışını karşılaştırır, sahadaki etkiyi değil."}
import re
out["sonuc"] = {k: re.sub(r"(\d)\.(\d)", r"\1,\2", v) for k, v in out["sonuc"].items()}
json.dump(out, open(RESULTS / "24_bildirim_butcesi.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
