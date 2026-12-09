# Aylık hava özetleri (il_aylik_2023_2026.csv)

Open-Meteo Historical Weather API (archive-api.open-meteo.com), günlük değerlerden aylığa toplandı; 9 Aralık 2026'da tarayıcıdan çekildi. Noktalar: İzmir, Manisa, Aydın, Denizli il merkezleri ve Muğla için Bodrum (diğer analizlerle aynı koordinatlar).

Sütunlar: t_ort (günlük ortalama sıcaklıkların ortalaması, °C), tmax_ort, hdd18 = Σmax(0, 18 − Tort), cdd22 = Σmax(0, Tort − 22) (derece-gün), et0_mm (FAO-56 referans evapotranspirasyon toplamı), yagis_mm, sicak_gun_35 (Tmax ≥ 35 °C gün sayısı). Eksik gün yok.
