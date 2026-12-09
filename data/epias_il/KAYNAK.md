# EPİAŞ il bazında aylık tüketim

`il_segment_aylik_2023_2026.csv`: EPİAŞ Şeffaflık Platformu, "Tüketim Miktarları" servisi (`/v1/consumption/data/consumption-quantity`), İzmir, Manisa, Aydın, Denizli ve Muğla için Ocak 2023 – Ekim 2026 (5 il × 46 ay). 9 Aralık 2026'da kullanıcının EPİAŞ hesabıyla, tarayıcıda çekildi. Her hücre MWh ve üç tüketici türünün toplamı: serbest tüketici + serbest tüketici hakkı olmayan + hakkını kullanmayan. Kasım 2026 ay bitmediği için alınmadı.

Doğrulama: Daha önce indirilen 2025 Nisan ve Temmuz xlsx dosyalarıyla (bu klasördeki `*_2025-04.xlsx`, `*_2025-07.xlsx`) mesken, ticarethane ve tarımsal sulama değerleri 20/20 birebir aynı.

Not: Muğla Eylül 2023 aydınlatma değeri (63.188) diğer aylardan ~8 kat yüksek; kaynaktaki bir kayıt hatası olabilir, aydınlatma analizlerde kullanılmıyor.

`gorevli_portfoy_2025.csv`: Aynı servisten 2025'in 12 ayı, beş il toplamı, tüketici türü kırılımıyla (MWh). GDZ = İzmir + Manisa, ADM = Aydın + Denizli + Muğla. `serbest`: tedarikçisini seçmiş serbest tüketici (ikili anlaşma); `st_hakki_yok` + `st_kullanmayan`: görevli tedarik şirketinden (Gediz / Aydem Perakende) alan tüketiciler. `gorevli_tem_agu`: görevli kısmın Temmuz + Ağustos toplamı.
