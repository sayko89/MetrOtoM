"""Kapalı döngü: aboneye giden bildirimin beklenen etkisini perakendecinin tahminine geri yansıtır.

Neden: MetrOtoM aynı tahminden hem perakendeciye pozisyon önerisi hem aboneye bildirim üretiyor. Bildirim tüketimi
değiştirirse ve tahmin bunu bilmezse, kendi bildirimimiz kendi tahminimizi yanıltır. Bu modül bildirimin beklenen etkisini
tahminden düşer; pilotta kontrol grubuyla ölçülen gerçek tepki, literatürden gelen başlangıç katsayısının yerine geçer.

Başlangıç katsayıları (kaynaklar docs/bildirim-tasarimi.md):
- TEPKI = 0.038: Brandon, List, Metcalfe, Price, Rundhammer (2019, PNAS) – sıcak günden bir önceki öğleden sonra gelen
  uyarı, uyarılı günde 13:00–18:00 tüketimini %3,8 azalttı (42.100 hane, randomize). Aralık 0.02–0.04 (tasarım dokümanı).
- PENCERE = 18–22: Analiz 21'e göre yazın 13–18 güneş yüzünden ucuz (PTF ay ortalamasının altında), 18–22 pahalı ve üç zamanlı
  tarifenin puant dilimiyle örtüşüyor. Brandon ve ark. etkiyi 13–18 için ölçtü; 18–22'de aynı tepkiyi varsayıyoruz (pilotta ölçülecek).
- ERISIM = 0.20: bildirimi alan mesken abonesi payı. VARSAYIM; pilotta uygulama kullanım ve bildirim izni oranından
  ölçülecek (docs/pilot-veri-talebi.md, Öncelik 2).
- MESKEN_PAYI = 0.656: meskenin görevli portföydeki payı, EPİAŞ 2025 beş il (Analiz 20).
- GERI_TEPME = 0.0: pencere dışına kayan tüketim. Brandon ve ark. uyarı sonrası artış bulmadı; pilotta ölçülecek.
Profilli abonede etki saatlik uzlaştırmaya değil ay toplamına yansır (Analiz 19); saatlik ölçülen abonede saatlik pozisyona.
"""
TEPKI, ERISIM, MESKEN_PAYI, GERI_TEPME = 0.038, 0.20, 0.656, 0.0
PENCERE = range(18, 22)  # 18:00–22:00 başlangıç saatleri


def bildirim_etkisi(saatler, tahmin_mwh, bildirim_gunu, tepki=TEPKI, erisim=ERISIM, pay=MESKEN_PAYI, geri_tepme=GERI_TEPME):
    """saatler: (tarih, saat) çiftleri; tahmin_mwh: aynı uzunlukta portföy tahmini; bildirim_gunu: uyarının geçerli olduğu tarih.
    Döner: (düzeltilmiş tahmin, saat başı beklenen azalma MWh). Geri tepme, azalan enerjinin pencereden sonraki 2 saate (22–24) eşit dağılan payıdır."""
    oran = tepki * erisim * pay
    azalma = [t * oran if (g == bildirim_gunu and s in PENCERE) else 0.0 for (g, s), t in zip(saatler, tahmin_mwh)]
    toplam = sum(azalma)
    geri = [0.0] * len(azalma)
    if geri_tepme and toplam:
        sonra = [i for i, (g, s) in enumerate(saatler) if g == bildirim_gunu and s in (22, 23)]
        for i in sonra:
            geri[i] = toplam * geri_tepme / len(sonra)
    duz = [t - a + b for t, a, b in zip(tahmin_mwh, azalma, geri)]
    return duz, [a - b for a, b in zip(azalma, geri)]


def katsayi_guncelle(eski, olculen, n_gun, n_onceki=0):
    """Pilotta her ölçümden sonra tepki katsayısını gün sayısıyla ağırlıklı ortalamayla günceller (önsel = literatür, 10 gün ağırlık)."""
    w0 = max(n_onceki, 10)
    return (eski * w0 + olculen * n_gun) / (w0 + n_gun)
