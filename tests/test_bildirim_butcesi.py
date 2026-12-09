"""Dinamik bildirim bütçesi kuralları: python3 tests/test_bildirim_butcesi.py"""
import sys, pathlib
from datetime import date, timedelta
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "canli"))
from bildirim_butcesi import NotificationBudgetEngine

d0 = date(2026, 7, 14)

def test_48_saat():
    e = NotificationBudgetEngine()
    assert e.karar(1, d0, "sicak")
    assert not e.karar(1, d0 + timedelta(days=1), "sicak")
    assert e.karar(1, d0 + timedelta(days=1), "sktt")          # farklı gerekçe engellenmez
    assert e.karar(1, d0 + timedelta(days=2), "sicak")

def test_soguma_ve_ozet():
    e = NotificationBudgetEngine()
    for k in range(3):
        g = d0 + timedelta(days=2 * k)
        assert e.karar(7, g, "sicak"); e.etkilesim(7, g, "sicak", False)
    g = d0 + timedelta(days=6)
    assert not e.karar(7, g, "sicak") and (7, 2026, 7) in e.ozet_kuyrugu
    assert e.karar(7, date(2026, 8, 1), "sicak")                 # yeni ayda soğuma biter

def test_etkilesim_sayaci_sifirlar():
    e = NotificationBudgetEngine()
    for k, oldu in enumerate([False, False, True, False, False]):
        g = d0 + timedelta(days=2 * k); e.karar(3, g, "sicak"); e.etkilesim(3, g, "sicak", oldu)
    assert not e.sogumada(3, d0 + timedelta(days=10))

def test_sktt_esik():
    e = NotificationBudgetEngine()
    assert e.sktt_gerekli(0.55) and not e.sktt_gerekli(0.45)

if __name__ == "__main__":
    for f in [test_48_saat, test_soguma_ve_ozet, test_etkilesim_sayaci_sifirlar, test_sktt_esik]:
        f(); print("geçti:", f.__name__)
