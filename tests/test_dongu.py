"""Kapalı döngü modülünün davranış testleri: python3 -m pytest tests/test_dongu.py (ya da doğrudan çalıştırın)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "canli"))
from dongu import bildirim_etkisi, katsayi_guncelle, TEPKI, ERISIM, MESKEN_PAYI

saatler = [("2025-07-15", h) for h in range(24)] + [("2025-07-16", h) for h in range(24)]
tahmin = [1000.0] * 48

def test_yalniz_pencere_ve_gun():
    duz, az = bildirim_etkisi(saatler, tahmin, "2025-07-16")
    beklenen = 1000 * TEPKI * ERISIM * MESKEN_PAYI
    assert all(a == 0 for a in az[:24])
    assert all(abs(az[24 + h] - beklenen) < 1e-9 for h in range(13, 18))
    assert all(az[24 + h] == 0 for h in list(range(13)) + list(range(18, 24)))
    assert abs(sum(az) - 5 * beklenen) < 1e-9 and abs(duz[24 + 14] - (1000 - beklenen)) < 1e-9

def test_geri_tepme_enerjiyi_korur():
    _, az = bildirim_etkisi(saatler, tahmin, "2025-07-16", geri_tepme=1.0)
    assert abs(sum(az)) < 1e-9  # tam geri tepmede toplam enerji değişmez, yalnız saat kayar

def test_oran_yaklasik_yuzde_yarim():
    assert 0.004 < TEPKI * ERISIM * MESKEN_PAYI < 0.006

def test_katsayi_guncelleme():
    assert abs(katsayi_guncelle(0.038, 0.02, 10) - 0.029) < 1e-9
    assert katsayi_guncelle(0.038, 0.038, 30) == 0.038

if __name__ == "__main__":
    for f in [test_yalniz_pencere_ve_gun, test_geri_tepme_enerjiyi_korur, test_oran_yaklasik_yuzde_yarim, test_katsayi_guncelleme]:
        f(); print("geçti:", f.__name__)
