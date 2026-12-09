"""Analiz 23 – Katılım duyarlılığı: abonelerin yalnız %1, %3 ya da %6'sı bildirime uyarsa ne kazanılır?

Hakem eleştirisi: bildirimlerin tüketim davranışına etkisi belirsiz. Burada ekstra donanım olmadan, yalnız mobil bildirimle
ulaşılabilecek muhafazakâr katılım bantlarını test ediyoruz. Her senaryo bildirimsiz duruma (baz) göre bağımsız hesaplanır.

Girdiler (hepsi repodaki önceki analizlerden ya da kaynaktan):
- Bildirim günleri: Analiz 21'in seçtiği kural (18:00–22:00 penceresi, haftada en fazla 2 gün, gün öncesi fiyata göre):
  2024 Haziran–Eylül'de 37 gün.
- Pencere enerjisi: beş ilin 2025 Haziran–Eylül mesken tüketimi (EPİAŞ, data/epias_il), görevli payı %98,7 (Analiz 20),
  18–22'nin yaz günündeki payı %18,3 (GDZ ve ADM mesken profil katsayıları, Analiz 19; şablon, gerçek pay pilotta ölçülecek).
- Uyan abonenin tepkisi: pencere tüketiminde %5–8 azaltma/kaydırma (varsayım). Kıyas: Brandon ve ark. (2019) uyarı alan
  TÜM hanelerde ortalama %3,8 ölçtü; yani %3 katılım × %5–8 tepki (≈ %0,15–0,24 ortalama) literatürden çok daha ihtiyatlı.
- Abone faturası: mesken yüksek kademe 3,92 TL/kWh (2026, 240 kWh üstü; yaz faturaları çoğunlukla bu kademede),
  alt sınır 3,24 TL/kWh (EPDK, 100 kWh tüketen meskenin toplam faturası 323,8 TL, Nisan 2026).
- Perakendeci fiyat değeri: Analiz 21'de akşam penceresi + fiyata göre gün seçimi azalan MWh başına 496 TL; bu yalnız saatlik
  uzlaştırılan hacimde geçerli (Analiz 19). Meskende saatlik ölçülen pay %5 varsayıldı (Analiz 24 ile aynı).
- Fatura itirazı: Gediz + Aydem 2025'te 17.818 (Analiz 22); uyarıya uyan abonede itiraz olasılığı %15 (kontrol gruplu
  çalışma) ile %22 (vaka çalışması) azalır (Analiz 22).
Dengesizlik: Analiz 21'de %0,5 düzeyindeki etkinin dengesizliğe katkısı yazlık toplamın ±%0,1'i içinde kaldı; bu
senaryolardaki etki daha küçük olduğundan ayrı bir dengesizlik kazancı yazılmadı (gürültü düzeyinde).
"""
import json
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from ortak import DATA, RESULTS

ROOT = RESULTS.parent
E = pd.read_csv(DATA / "epias_il" / "il_segment_aylik_2023_2026.csv")
mesken_yaz = E[(E.yil == 2025) & E.ay.between(6, 9)].mesken.sum()          # MWh, Haz–Eyl, 5 il
GUN_YAZ, GUN_BILDIRIM = 122, len(json.load(open(RESULTS / "21_bildirim_zamanlamasi.json"))["gunler"]["aksam_18_22_fiyat"])
GOREVLI, PENCERE_PAY, SAAT = 0.987, 0.183, 4
pencere_mwh = mesken_yaz * GOREVLI / GUN_YAZ * PENCERE_PAY * GUN_BILDIRIM   # bildirim günlerinde 18–22 mesken enerjisi
TL_UST, TL_ALT, FIYAT_DEGER, SAATLIK_PAY = 3.92, 3.238, 495.8, 0.05
ITIRAZ, ITIRAZ_ETKI = 17818, (0.15, 0.22)

# Kaynak (sosyal) maliyet: bildirim günlerinde 18–22 ortalama PTF (2024, Analiz 7 çıktısı). Abone faturası tasarrufu kısmen
# transferdir (perakendecinin geliri ve vergi/dağıtım bedeli); toplumun gerçek kazancı üretilmeyen enerjinin marjinal maliyetidir.
_r = pd.read_csv(RESULTS / "07_tahminle_tahminler.csv", parse_dates=["Tarih"]).set_index("Tarih")
_g = pd.to_datetime(json.load(open(RESULTS / "21_bildirim_zamanlamasi.json"))["gunler"]["aksam_18_22_fiyat"])
PTF_PENCERE = float(_r[_r.index.normalize().isin(_g) & (_r.index.hour >= 18) & (_r.index.hour < 22)].ptf.mean())
rows = []
for ad, p in [("Kötümser", 0.01), ("Gerçekçi", 0.03), ("İyimser", 0.06)]:
    for tepki in (0.05, 0.08):
        az = pencere_mwh * p * tepki
        rows.append(dict(senaryo=ad, katilim=p, tepki=tepki, azalan_MWh=round(az, 1),
                         pik_dusus_MW_ortalama=round(az / GUN_BILDIRIM / SAAT, 2),
                         abone_fatura_tasarrufu_TL_ust=round(az * 1000 * TL_UST),
                         abone_fatura_tasarrufu_TL_alt=round(az * 1000 * TL_ALT),
                         perakendeci_fiyat_degeri_TL=round(az * SAATLIK_PAY * FIYAT_DEGER),
                         kaynak_tasarrufu_TL=round(az * PTF_PENCERE),
                         onlenen_itiraz_alt=round(ITIRAZ * p * ITIRAZ_ETKI[0]),
                         onlenen_itiraz_ust=round(ITIRAZ * p * ITIRAZ_ETKI[1])))
T = pd.DataFrame(rows)
T.to_csv(RESULTS / "23_katilim_duyarlilik.csv", index=False)
ozet = T.groupby("senaryo", sort=False).agg(
    katilim=("katilim", "first"), azalan_MWh_min=("azalan_MWh", "min"), azalan_MWh_max=("azalan_MWh", "max"),
    tasarruf_TL_min=("abone_fatura_tasarrufu_TL_alt", "min"), tasarruf_TL_max=("abone_fatura_tasarrufu_TL_ust", "max"),
    pik_MW_max=("pik_dusus_MW_ortalama", "max"), itiraz_min=("onlenen_itiraz_alt", "min"), itiraz_max=("onlenen_itiraz_ust", "max"),
    perakendeci_TL_max=("perakendeci_fiyat_degeri_TL", "max"),
    kaynak_TL_min=("kaynak_tasarrufu_TL", "min"), kaynak_TL_max=("kaynak_tasarrufu_TL", "max"))
g = ozet.loc["Gerçekçi"]
X = (g.tasarruf_TL_min + g.tasarruf_TL_max) / 2 / 1e6
out = {"girdiler": {"bildirim_gunu": GUN_BILDIRIM, "pencere": "18:00–22:00", "bildirim_gunlerinde_pencere_enerjisi_MWh": round(pencere_mwh),
                    "tepki_araligi": [0.05, 0.08], "TL_kWh": [TL_ALT, TL_UST], "perakendeci_TL_MWh": FIYAT_DEGER,
                    "saatlik_uzlastirma_payi_mesken": SAATLIK_PAY, "pencere_PTF_TL_MWh_2024": round(PTF_PENCERE), "itiraz_2025": ITIRAZ, "itiraz_etkisi": ITIRAZ_ETKI},
       "senaryolar": json.loads(ozet.reset_index().to_json(orient="records", force_ascii=False)),
       "manset_gercekci": {"abone_tasarrufu_mn_TL": round(X, 1), "onlenen_itiraz": [int(g.itiraz_min), int(g.itiraz_max)],
                           "pik_dusus_MW": float(g.pik_MW_max)},
       "sonuc": ("Katılım %3 iken yazın 37 bildirim gününde yaklaşık {:.0f}–{:.0f} MWh daha az tüketiliyor; bu abonelerin faturasında "
                 "yılda ~{} mn TL. Perakendeciye doğrudan fiyat değeri küçük (yalnız saatlik ölçülen mesken payı: en fazla {:,.0f} TL); "
                 "önlenen itiraz yılda {}–{}. Pik düşüşü bölge ölçeğinde birkaç MW: bu katılımda şebeke etkisi iddia etmiyoruz."
                 ).format(g.azalan_MWh_min, g.azalan_MWh_max, "X_TR", g.perakendeci_TL_max, int(g.itiraz_min), int(g.itiraz_max)).replace(",", ".").replace("X_TR", f"{X:.1f}".replace(".", ",")),
       "not": "Değerler katılım ve tepkiyle doğrusal ölçeklenir. Abone tasarrufu üst sınırdır (tüketim azaltma varsayımı; geceye kaydırmada tek zamanlı abonenin faturası değişmez)."}
# --- literatür kalibrasyonu: katılım × tepki yerine erişim × ITT (bildirim alan TÜM abonelerdeki ortalama etki) ---
ERISIM = {"dar_%5": 0.05, "varsayim_%20": 0.20, "genis_%56": 0.56}   # E Source 4–7% uygulama indirme; J.D. Power 2023 ABD %56 uygulama kullanımı
ITT = {"zirve_odakli_rapor_%1,4": 0.014, "zirve_uyarisi_%3,8": 0.038, "odullu_uygulama_%6": 0.06}  # ACEEE 2026 RCT; Brandon 2019; Bailey vd. 2025
kal = {}
for ea, e in ERISIM.items():
    for ia, t in ITT.items():
        az = pencere_mwh * e * t
        kal[f"{ea}__{ia}"] = {"ortalama_etki_yuzde": round(e * t * 100, 3), "azalan_MWh": round(az),
                              "abone_tasarrufu_mn_TL": [round(az * 1000 * TL_ALT / 1e6, 1), round(az * 1000 * TL_UST / 1e6, 1)]}
out["literatur_kalibrasyonu"] = kal
out["refah_notu"] = ("Abone faturası tasarrufu ile toplumsal kazanç aynı şey değil: faturadaki tasarrufun bir kısmı perakendecinin gelirinden, dağıtım "
                     "bedelinden ve vergiden transferdir. Gerçek kaynak tasarrufu üretilmeyen enerjinin marjinal maliyeti: bildirim günlerinde 18–22 "
                     "ortalama PTF {} TL/MWh (2024). %3 katılımda kaynak tasarrufu {}–{} mn TL.").format(
    round(PTF_PENCERE), f'{ozet.loc["Gerçekçi"].kaynak_TL_min / 1e6:.1f}'.replace(".", ","), f'{ozet.loc["Gerçekçi"].kaynak_TL_max / 1e6:.1f}'.replace(".", ","))
out["literatur_notu"] = ("Gerçekçi senaryomuzun ortalama etkisi (%3 × %5–8 = %0,15–0,24), literatürde ölçülen bildirim-alan-herkes etkisinin "
                         "(%1,4–3,8) %20 erişimle çarpımının (%0,28–0,76) altında: ihtiyatlı uçtayız. Asıl belirsizlik tepki değil erişim "
                         "(uygulama kullanımı ve bildirim izni); pilotta ilk ölçülecek büyüklük bu.")
json.dump(out, open(RESULTS / "23_katilim_duyarlilik.json", "w"), ensure_ascii=False, indent=1)

# --- sunum grafiği ---
for f in font_manager.findSystemFonts():
    if "Inter" in f: font_manager.fontManager.addfont(f)
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 15})
fig, ax = plt.subplots(figsize=(16, 9), dpi=150)
fig.patch.set_facecolor("white")
lbl = [f"{s}\n%{int(r.katilim*100)} katılım" for s, r in ozet.iterrows()]
lo, hi = ozet.tasarruf_TL_min / 1e6, ozet.tasarruf_TL_max / 1e6
renk = ["#9DB4CC", "#E8590C", "#9DB4CC"]
bars = ax.bar(lbl, hi, color=renk, width=0.55, zorder=3)
ax.bar(lbl, lo, color="white", alpha=0.35, width=0.55, zorder=4)
for b, l, h, (s, r) in zip(bars, lo, hi, ozet.iterrows()):
    ax.text(b.get_x() + b.get_width() / 2, h + max(hi) * 0.02, f"{l:.1f}–{h:.1f} mn TL".replace(".", ","), ha="center", fontsize=17, fontweight="bold", color="#1A2433")
    ax.text(b.get_x() + b.get_width() / 2, h + max(hi) * 0.085, f"{int(r.itiraz_min)}–{int(r.itiraz_max)} önlenen itiraz", ha="center", fontsize=13.5, color="#4A5565")
ax.set_ylabel("Abonelerin yıllık fatura tasarrufu (mn TL)", color="#4A5565")
ax.set_ylim(0, max(hi) * 1.45)
for sp in ["top", "right", "left"]: ax.spines[sp].set_visible(False)
ax.grid(axis="y", color="#E6E9EE", zorder=0); ax.tick_params(axis="y", colors="#6B7685", length=0); ax.tick_params(axis="x", length=0, labelsize=16)
ax.set_title("Bildirim katılımı düşük olsa bile ölçülebilir kazanç", loc="left", fontsize=24, fontweight="bold", color="#1A2433", pad=60)
ax.text(0, 1.06, "Aydem + Gediz mesken aboneleri · yaz 18:00–22:00 · 37 bildirim günü · bildirimsiz duruma göre", transform=ax.transAxes, color="#6B7685", fontsize=14)
msg = (f"Abonelerin %97'si bildirimi görmezden gelse bile\nyılda ~{X:.1f} mn TL abone faturası tasarrufu ve {int(g.itiraz_min)}–{int(g.itiraz_max)} önlenen fatura itirazı").replace(".", ",", 1)
ax.text(0.985, 0.97, msg, transform=ax.transAxes, ha="right", va="top", fontsize=16, color="#1A2433",
        bbox=dict(boxstyle="round,pad=0.8", facecolor="#FFF1E8", edgecolor="#E8590C", linewidth=1.5))
fig.text(0.06, 0.03, "Metodolojik Not: Senaryolar, ekstra donanım kurulumu olmadan yalnızca mobil bildirim yönlendirmesiyle gerçekleşebilecek muhafazakâr "
         "katılım bantlarını (%1–%6) test etmektedir.\nUyan abonede tepki %5–8 (varsayım); tarife 3,24–3,92 TL/kWh (EPDK 2026); itiraz etkisi %15–22 (Analiz 22). "
         "Açık renk: aralığın alt ucu. Kaynak: Analiz 23, github.com/sayko89/MetrOtoM", fontsize=11.5, color="#6B7685")
plt.subplots_adjust(left=0.07, right=0.97, top=0.82, bottom=0.17)
(ROOT / "figures" / "sunum").mkdir(parents=True, exist_ok=True)
fig.savefig(ROOT / "figures" / "sunum" / "katilim_duyarlilik.png", dpi=150)
print(json.dumps(out, ensure_ascii=False, indent=1))
