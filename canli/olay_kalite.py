"""Bildirim olay akışında kalite ve anomali kontrolü.

Esin: Murat Ödemiş'in doktora tezi (Yaşar Üniversitesi, 2021) — siber tehdit istihbaratında kullanıcı davranışını
mobil ve web analitiğiyle belirlemek. Bizde amaç saldırı değil, ölçümün güvenilirliği:
"yaptım" düğmesi ve açılma olayları pilotun katılım ölçüsü ve dinamik bütçenin soğuma sinyali (Analiz 23, 24).
Sahte ya da otomatik olaylar katılımı şişirir, soğumayı yanlış tetikler.

Kurallar (olaylar /bildirim/olay şemasında):
- sira_disi: 'yaptim' ya da 'acildi', aynı bildirim için 'ulasti'dan önce gelmiş.
- acilmadan_yaptim: 'yaptim' var, 'acildi' yok (bildirim içi düğme ancak açılınca görünür).
- insan_disi_hiz: 'acildi' ile 'yaptim' arası < 2 saniye.
- yogun_akis: aynı abone anahtarından 60 saniyede 20'den fazla olay.
- osos_celiskisi: OSOS'lu abonede 'yaptim' var, ama ölçülen pencere tüketimi kendi temel çizgisinden düşük değil (azalma < %1).
Bayraklı olaylar silinmez; katılım ve soğuma hesaplarından dışlanır, oranı izlenir.
"""
from collections import defaultdict
from datetime import datetime

def _t(z):
    return z if isinstance(z, datetime) else datetime.fromisoformat(z)


def kontrol(olaylar, osos_azalma=None):
    """olaylar: dict listesi (abone_anahtari, bildirim_id, olay, zaman). osos_azalma: {(abone, bildirim_id): oran}.
    Döner: {(abone, bildirim_id): set(bayraklar)}"""
    bay = defaultdict(set)
    grup = defaultdict(dict)
    akis = defaultdict(list)
    for o in olaylar:
        k = (o["abone_anahtari"], o["bildirim_id"])
        grup[k].setdefault(o["olay"], _t(o["zaman"]))
        akis[o["abone_anahtari"]].append(_t(o["zaman"]))
    for k, g in grup.items():
        ul = g.get("ulasti")
        for ev in ("acildi", "yaptim"):
            if ev in g and ul and g[ev] < ul:
                bay[k].add("sira_disi")
        if "yaptim" in g and "acildi" not in g:
            bay[k].add("acilmadan_yaptim")
        if "yaptim" in g and "acildi" in g and (g["yaptim"] - g["acildi"]).total_seconds() < 2:
            bay[k].add("insan_disi_hiz")
        if osos_azalma is not None and "yaptim" in g and k in osos_azalma and osos_azalma[k] < 0.01:
            bay[k].add("osos_celiskisi")
    for ab, zs in akis.items():
        zs.sort()
        j = 0
        for i in range(len(zs)):
            while (zs[i] - zs[j]).total_seconds() > 60:
                j += 1
            if i - j + 1 > 20:
                for k in grup:
                    if k[0] == ab:
                        bay[k].add("yogun_akis")
                break
    return dict(bay)


def gecerli_katilim(olaylar, osos_azalma=None):
    """Bayraksız 'yaptim' sayısı / 'ulasti' sayısı."""
    b = kontrol(olaylar, osos_azalma)
    ulasti = {(o["abone_anahtari"], o["bildirim_id"]) for o in olaylar if o["olay"] == "ulasti"}
    yaptim = {(o["abone_anahtari"], o["bildirim_id"]) for o in olaylar if o["olay"] == "yaptim"}
    gecerli = [k for k in yaptim if k in ulasti and not b.get(k)]
    return len(gecerli) / len(ulasti) if ulasti else 0.0
