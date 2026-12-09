"""Analiz 30 – Pazar büyüklüğünü iki yönden kontrol.

Yukarıdan aşağı: müşterinin (Aydem + Gediz Perakende) ne kadar değer elde edebileceği.
  Görevli portföy 16,75 TWh (EPİAŞ 2025, Analiz 20) × MWh başına tahmin kazancı (Analiz 27, 2025, Türkiye geneli).
  Alt ve üst sınır: kazanç yalnız saatlik uzlaştırılan hacimde mi, yoksa bütün portföyde mi?
Aşağıdan yukarı: abone başı yıllık lisans (1 TL, varsayım) × hedef abone (Aydem ~1,73 mn + Gediz ~3 mn).
Kontrol: lisans geliri, müşterinin elde ettiği değerin yüzde kaçı?
"""
import json
import pandas as pd
from ortak import RESULTS

r = pd.read_csv(RESULTS / "27_iki_yil_tahminler.csv", index_col=0, parse_dates=True)
seg = json.load(open(RESULTS / "20_cift_kullanim_haritasi.json"))["segmentler"]
k27 = json.load(open(RESULTS / "27_iki_yil_ontest.json"))

out = {}
for yil in ("2024", "2025"):
    d = r[r.index.year == int(yil)]
    tl = k27[yil]["tum_test"]["dengesizlik_B_tahmin_tasarruf_mn_TL"] * 1e6
    out[f"MWh_basina_kazanc_TL_{yil}"] = round(tl / d.y.sum(), 2)
oran = out["MWh_basina_kazanc_TL_2025"]

gorevli = sum(v["gorevli"] for v in seg.values())                       # TWh
saatlik_ust = seg["Ticarethane"]["gorevli"] + seg["Tarımsal Sulama"]["gorevli"]  # 10 MWh üstü payı bilinmiyor: üst sınır
abone = 1.73e6 + 3.0e6
lisans = abone * 1.0

deger = {"saatlik_segment_ust_sinir": saatlik_ust * 1e6 * oran,          # TL/yıl
         "butun_portfoy": gorevli * 1e6 * oran}
out["yukaridan_asagi"] = {
    "gorevli_portfoy_TWh": round(gorevli, 2),
    "saatlik_uzlastirilabilecek_hacim_ust_sinir_TWh": round(saatlik_ust, 2),
    "deger_mn_TL_yil": {k: round(v / 1e6, 1) for k, v in deger.items()},
}
out["asagidan_yukari"] = {"abone": int(abone), "lisans_TL_abone_yil": 1.0, "gelir_mn_TL_yil": round(lisans / 1e6, 2)}
out["lisansin_degere_orani_%"] = {k: round(lisans / v * 100, 0) for k, v in deger.items()}
out["lisans_yalniz_saatlik_hacimden_karsilansa_MWh_basina_TL"] = round(lisans / (saatlik_ust * 1e6), 2)
tr = lambda x: f"{x:.1f}".replace(".", ",")
out["sonuc"] = (f"Aşağıdan yukarı: 4,73 mn TL/yıl. Yukarıdan aşağı, MWh başına {oran:.2f} TL kazançla (2025): bütün görevli "
                f"portföyde {tr(deger['butun_portfoy']/1e6)} mn TL, yalnız saatlik uzlaştırılabilecek hacimde (ticarethane + sulama, "
                f"üst sınır) {tr(deger['saatlik_segment_ust_sinir']/1e6)} mn TL. Lisans geliri bütün portföy değerinin %16'sı, "
                f"saatlik segment değerinin ise %54'ü. İki yol ancak profilli meskende de değer (aylık hacim tahmini, itiraz, "
                f"elde tutma) varsa birbirini tutuyor; yalnız saatlik dengesizlik kazancına dayanan bir fiyat için 1 TL/abone yüksek.").replace("1.77", "1,77")
json.dump(out, open(RESULTS / "30_pazar_capraz_kontrol.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
