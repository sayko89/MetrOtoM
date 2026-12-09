"""FAO-56 Örnek 18 (Uccle/Brüksel, 6 Temmuz) ile ET₀ doğrulaması.
Kaynak: Allen vd. (1998), FAO Irrigation and Drainage Paper 56, Bölüm 4, Örnek 18. https://www.fao.org/4/x0490e/x0490e08.htm
Beklenen: Ra 41,09; Rso 30,90; Rnl 3,71; Rn 13,28 MJ/m²/gün; ET₀ 3,9 mm/gün.
Çalıştırma: python tests/test_et0.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "canli")); sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from sulama import et0_cekirdek

et0, ara = et0_cekirdek(tmax=21.5, tmin=12.3, ea=1.409, u2=2.078, rs=22.07, lat=50.80, J=187, z=100)
beklenen = {"Ra": 41.09, "Rso": 30.90, "Rnl": 3.71, "Rn": 13.28}
for k, v in beklenen.items():
    assert abs(float(ara[k]) - v) < 0.05, (k, float(ara[k]), v)
    print(f"{k}: {float(ara[k]):.2f} (FAO-56: {v})")
assert abs(float(et0) - 3.88) < 0.05, float(et0)
print(f"ET0: {float(et0):.2f} mm/gün (FAO-56: 3,88 ≈ 3,9) ✓")
