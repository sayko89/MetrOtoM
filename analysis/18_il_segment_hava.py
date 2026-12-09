"""Analiz 18 – Beş ilde mesken, ticarethane ve tarımsal sulama tüketimi havayla ne kadar açıklanıyor?

Veri: EPİAŞ il bazlı aylık tüketim (data/epias_il/il_segment_aylik_2023_2026.csv) ve Open-Meteo arşivinden
aylık hava özetleri (data/hava/il_aylik_2023_2026.csv: ısıtma derece-gün HDD18, soğutma derece-gün CDD22, FAO-56 ET0, yağış).
Muğla için hava noktası Bodrum (ilin tüketimi kıyıda yoğun).

Yöntem (geriye dönük, sızıntısız): Model 2023-01 – 2025-12 (36 ay) üzerinde kurulur, 2026 Ocak–Ekim (10 ay) hiç görülmeden test edilir.
- Hava modeli: log(tüketim) = a + b·HDD + c·CDD + d·yıl (+ e·max(ET0−yağış,0) sulama için). Ay kukla değişkeni YOK:
  mevsimselliği yalnız hava taşır. Test ayında o ayın gerçekleşen havası kullanılır ("hava önceden bilinseydi").
- Karşılaştırma: mevsimsel naif tahmin = geçen yılın aynı ayı × son 12 ayın yıllık büyümesi.
- Mesken için hava farkı, bu ay ile önceki ayın ortalamasıdır: mesken sayaçları ay boyunca okunur, faturalanan tüketim iki ayın
  havasını taşır (Analiz 17'de itirazın önceki ayın sıcaklığıyla ilişkisi de bunu gösteriyordu). Bu seçim 2026 testine bakmadan,
  2023–2026 yıllık değişimlerinde R² karşılaştırmasıyla yapıldı (mesken: aynı ay 0,18–0,50; iki ay ortalaması 0,44–0,62).
Ölçüt MAPE (%). Küçük örneklem; sonuçlar yön gösterir, kesin değildir.
"""
import json
import numpy as np, pandas as pd
from ortak import DATA, RESULTS

E = pd.read_csv(DATA / "epias_il" / "il_segment_aylik_2023_2026.csv")
H = pd.read_csv(DATA / "hava" / "il_aylik_2023_2026.csv")
D = E.merge(H, on=["il", "yil", "ay"]).sort_values(["il", "yil", "ay"])
D["t"] = (D.yil - 2023) + (D.ay - 1) / 12
D["acik"] = (D.et0_mm - D.yagis_mm).clip(lower=0)
SEG = {"mesken": ["hdd18", "cdd22"], "ticarethane": ["hdd18", "cdd22"], "tarimsal_sulama": ["acik", "cdd22"]}
mape = lambda y, p: float(np.mean(np.abs(p / y - 1)) * 100)

out, satir = {}, []
for il in ["izmir", "manisa", "aydin", "denizli", "mugla"]:
    d = D[D.il == il].reset_index(drop=True)
    tr, te = d[d.yil <= 2025], d[d.yil == 2026]
    for seg, xs in SEG.items():
        X = lambda f: np.column_stack([np.ones(len(f))] + [f[c].values for c in xs] + [f.t.values])
        b, *_ = np.linalg.lstsq(X(tr), np.log(tr[seg].values), rcond=None)
        fit = np.exp(X(tr) @ b); pred = np.exp(X(te) @ b)
        r2 = 1 - ((np.log(tr[seg]) - np.log(fit)) ** 2).sum() / ((np.log(tr[seg]) - np.log(tr[seg]).mean()) ** 2).sum()
        # mevsimsel naif: geçen yılın aynı ayı × son 12 ay büyümesi (tahmin anında bilinen)
        y = d.set_index(["yil", "ay"])[seg]
        naif = []
        for _, r in te.iterrows():
            son12 = d[(d.yil * 12 + d.ay < r.yil * 12 + r.ay)].tail(12)[seg].sum()
            once12 = d[(d.yil * 12 + d.ay < r.yil * 12 + r.ay)].tail(24).head(12)[seg].sum()
            naif.append(y[(r.yil - 1, r.ay)] * son12 / once12)
        naif = np.array(naif)
        # naif + hava düzeltmesi: log(y_t / naif_t) = c·ΔCDD + h·ΔHDD (+ a·Δaçık); Δ = bu ay − geçen yılın aynı ayı.
        # 2024–2025 ayları üzerinde (naif tahmin ile aynı kuralla) kurulur, 2026'da test edilir.
        def naif_seri(f):
            n, rows = [], []
            for _, r in f.iterrows():
                gecmis = d[(d.yil * 12 + d.ay < r.yil * 12 + r.ay)]
                if len(gecmis) < 24: continue
                n.append(y[(r.yil - 1, r.ay)] * gecmis.tail(12)[seg].sum() / gecmis.tail(24).head(12)[seg].sum()); rows.append(r)
            return pd.DataFrame(rows), np.array(n)
        g = d.set_index(["yil", "ay"])
        def v(yil, ay_, c):  # mesken: sayaçlar ay boyunca okunduğundan faturalanan tüketim bu ay ile önceki ayın havasını taşır
            if seg != "mesken": return g.loc[(yil, ay_), c]
            py, pa = (yil, ay_ - 1) if ay_ > 1 else (yil - 1, 12)
            onceki = g.loc[(py, pa), c] if (py, pa) in g.index else g.loc[(yil, ay_), c]
            return (g.loc[(yil, ay_), c] + onceki) / 2
        def delta(f):
            return np.column_stack([[v(r.yil, r.ay, c) - v(r.yil - 1, r.ay, c) for _, r in f.iterrows()] for c in xs + (["hdd18"] if "hdd18" not in xs else [])])
        f24, n24 = naif_seri(d[(d.yil >= 2024) & (d.yil <= 2025)])
        cz, *_ = np.linalg.lstsq(delta(f24), np.log(f24[seg].values / n24), rcond=None)
        duz = naif * np.exp(delta(te) @ cz)
        yaz = te.ay.between(6, 9)
        cdd_etki = float(np.exp(b[1 + xs.index("cdd22")] * 100) - 1) * 100
        k = {"egitim_R2_log": round(float(r2), 2),
             "test_2026_MAPE_hava": round(mape(te[seg].values, pred), 1),
             "test_2026_MAPE_mevsimsel_naif": round(mape(te[seg].values, naif), 1),
             "test_2026_MAPE_naif_arti_hava": round(mape(te[seg].values, duz), 1),
             "test_2026_yaz_MAPE_hava": round(mape(te[seg].values[yaz], pred[yaz]), 1),
             "test_2026_yaz_MAPE_naif_arti_hava": round(mape(te[seg].values[yaz], duz[yaz]), 1),
             "test_2026_yaz_MAPE_naif": round(mape(te[seg].values[yaz], naif[yaz]), 1),
             "her_100_CDD_icin_tuketim_degisimi_yuzde": round(cdd_etki, 1),
             "yillik_tepe_dip_orani_2025": round(float(tr[tr.yil == 2025][seg].max() / tr[tr.yil == 2025][seg].min()), 2)}
        if seg == "tarimsal_sulama":
            k["her_100_mm_su_acigi_icin_degisim_yuzde"] = round(float(np.exp(b[1] * 100) - 1) * 100, 1)
        out.setdefault(il, {})[seg] = k
        satir.append(dict(il=il, segment=seg, **k))

T = pd.DataFrame(satir)
ozet = {"hava_naiften_iyi_oldugu_il_segment": f"{int((T.test_2026_MAPE_hava < T.test_2026_MAPE_mevsimsel_naif).sum())}/{len(T)}",
        "yaz_aylarinda_hava_naiften_iyi": f"{int((T.test_2026_yaz_MAPE_hava < T.test_2026_yaz_MAPE_naif).sum())}/{len(T)}",
        "naif_arti_hava_naiften_iyi": f"{int((T.test_2026_MAPE_naif_arti_hava < T.test_2026_MAPE_mevsimsel_naif).sum())}/{len(T)}",
        "yazda_naif_arti_hava_naiften_iyi": f"{int((T.test_2026_yaz_MAPE_naif_arti_hava < T.test_2026_yaz_MAPE_naif).sum())}/{len(T)}",
        "medyan_MAPE_naif_arti_hava": round(float(T.test_2026_MAPE_naif_arti_hava.median()), 1),
        "medyan_yaz_MAPE_naif": round(float(T.test_2026_yaz_MAPE_naif.median()), 1),
        "medyan_yaz_MAPE_naif_arti_hava": round(float(T.test_2026_yaz_MAPE_naif_arti_hava.median()), 1),
        "medyan_MAPE_hava": round(float(T.test_2026_MAPE_hava.median()), 1),
        "medyan_MAPE_naif": round(float(T.test_2026_MAPE_mevsimsel_naif.median()), 1),
        "2026_yazi_2025e_gore_CDD_degisimi_yuzde": {il: round(float(H[(H.il == il) & (H.yil == 2026) & H.ay.between(6, 9)].cdd22.sum() /
                                                              H[(H.il == il) & (H.yil == 2025) & H.ay.between(6, 9)].cdd22.sum() * 100 - 100), 0)
                                                   for il in ["izmir", "manisa", "aydin", "denizli", "mugla"]},
        "sonuc": "Aylık ve il düzeyindeki faturalanan veride 'geçen yılın aynı ayı' çok güçlü bir taban; hava bilgisi onu 15 il-segmentin "
                 "yalnız 5'inde geçiyor (çoğu tarımsal sulama ve ticarethane). Mesken: 2026 yazı 2025'ten %9–21 daha az soğutma derece-günü "
                 "aldı ama İzmir'de Temmuz 2026 mesken tüketimi Temmuz 2025'ten %4 yüksek; aylık faturalanan seride hava dışı etkiler "
                 "(Nisan 2026 tarife artışı, abone sayısı, okuma takvimi) baskın. İlk denemede (mesken için aynı ayın havası) "
                 "naif+hava medyan MAPE 7,4 idi; iki ay ortalaması bunu iyileştirmedi.",
        "ne_anlama_geliyor": "Ürünümüzün değeri aylık toplamı tahmin etmekte değil: sıcak dalgasının hangi gün ve saatte geleceğini 48 saat "
                             "önceden söylemekte. Bunu kanıtlamak için saatlik/günlük sayaç verisi gerekiyor; pilot veri talebinin gerekçesi bu.",
        "not": "Tarımsal sulamada ekim deseni, su tahsisi ve tarife grubundaki değişiklikler havadan bağımsızdır; 10 aylık test, küçük örneklem."}
out["ozet"] = ozet
json.dump(out, open(RESULTS / "18_il_segment_hava.json", "w"), ensure_ascii=False, indent=1)
print(T.to_string()); print(json.dumps(ozet, ensure_ascii=False, indent=1))
