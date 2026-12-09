"""Olay kalite kuralları: python3 tests/test_olay_kalite.py"""
import sys, pathlib
from datetime import datetime, timedelta
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "canli"))
from olay_kalite import kontrol, gecerli_katilim

t0 = datetime(2026, 7, 14, 17, 0, 0)
def ev(a, b, o, s): return {"abone_anahtari": a, "bildirim_id": b, "olay": o, "zaman": t0 + timedelta(seconds=s)}

def test_temiz_akis():
    o = [ev("a", "1", "ulasti", 0), ev("a", "1", "acildi", 600), ev("a", "1", "yaptim", 640)]
    assert kontrol(o) == {} and gecerli_katilim(o) == 1.0

def test_acilmadan_ve_hiz():
    o = [ev("b", "1", "ulasti", 0), ev("b", "1", "yaptim", 5), ev("c", "1", "ulasti", 0), ev("c", "1", "acildi", 10), ev("c", "1", "yaptim", 11)]
    b = kontrol(o)
    assert "acilmadan_yaptim" in b[("b", "1")] and "insan_disi_hiz" in b[("c", "1")]
    assert gecerli_katilim(o) == 0.0

def test_sira_ve_osos():
    o = [ev("d", "1", "acildi", 0), ev("d", "1", "ulasti", 30), ev("e", "2", "ulasti", 0), ev("e", "2", "acildi", 60), ev("e", "2", "yaptim", 120)]
    b = kontrol(o, osos_azalma={("e", "2"): 0.0})
    assert "sira_disi" in b[("d", "1")] and "osos_celiskisi" in b[("e", "2")]

def test_yogun_akis():
    o = [ev("f", str(i), "ulasti", i) for i in range(25)]
    assert all("yogun_akis" in v for v in kontrol(o).values())

if __name__ == "__main__":
    for f in [test_temiz_akis, test_acilmadan_ve_hiz, test_sira_ve_osos, test_yogun_akis]:
        f(); print("geçti:", f.__name__)
