# Pazar büyüklüğü: iki yönden kontrol (10 Aralık 2026)

Rakip analizi ve hedef pazar yönteminde olduğu gibi pazar iki yoldan hesaplanır; iki yol birbirini tutmalı. Hesap: [`analysis/30_pazar_capraz_kontrol.py`](../analysis/30_pazar_capraz_kontrol.py).

## Aşağıdan yukarı: ne satıyoruz?

| | |
|---|---|
| Fiyat | Abone başına yıllık 1 TL lisans (**varsayım**, müşteriyle sınanmadı: [varsayım P2](varsayim-kaydi.md)) |
| İlk hedef | Aydem Perakende ~1,73 mn + Gediz Perakende ~3 mn abone (Capital 500; tarih belirtilmemiş) |
| Gelir | **≈4,7 mn TL/yıl** |
| Tüm Türkiye (21 görevli şirket) | 52,6 mn tüketici × 1 TL ≈ 52,6 mn TL/yıl (EPDK, Temmuz 2026) |

## Yukarıdan aşağı: müşteri ne kadar değer elde eder?

| | |
|---|---|
| Aydem + Gediz görevli portföyü | **16,7 TWh** (EPİAŞ 2025, Analiz 20) |
| MWh başına tahmin kazancı | 1,63 TL (2024), **1,77 TL** (2025): yaklaşık dengesizlik maliyetinde düşüş ÷ tüketim, Türkiye geneli, 2 gün önceki gerçek hava tahminiyle (Analiz 27) |
| Bütün portföy kazansa | 16,7 TWh × 1,77 ≈ **29,6 mn TL/yıl** (üst sınır) |
| Yalnız saatlik uzlaştırılabilecek hacim kazansa | Ticarethane + tarımsal sulama 5,0 TWh × 1,77 ≈ **8,8 mn TL/yıl** (bu da bir üst sınır: bu segmentlerde 10 MWh altı aboneler hâlâ profilde) |

Neden iki sınır: Mesken abonesinin büyük kısmı profille uzlaştırılıyor; aylık okuma resmî şablona göre saatlere dağıtılıyor (Analiz 19, 20). Bu abonelerde saatlik tahmin iyileşmesi dengesizliğe doğrudan yansımaz; değer aylık hacim tahmininde ve abone tarafındadır.

## Kontrol: iki yol birbirini tutuyor mu?

| Lisans geliri (4,7 mn TL) karşılaştırması | Oran |
|---|---|
| Bütün portföy değeri (29,6 mn TL) | **%16** |
| Saatlik segment değeri (8,8 mn TL) | **%54** |

**Okuma:**
- Bütün portföy kazanıyorsa fiyat makul: müşteri ödediğinin yaklaşık 6 katını kazanır.
- Yalnız saatlik ölçülen hacim kazanıyorsa, 1 TL/abone fiyatı yaratılan değerin yarısından fazlası; müşteri için zayıf bir teklif.
- Yani iki yol ancak profilli meskende de değer varsa tutuyor: aylık hacim tahmini, yaz itirazlarının azalması (2025'te 17.818 itiraz, Analiz 22) ve 2027'de yüksek tüketimli aboneyi elde tutmak. Bunların hiçbiri henüz ölçülmedi.

## Ne yapıyoruz?

1. **Sunumdaki "Yalnız İzmir'de ≈13 mn TL/yıl" rakamı üst sınırdır.** Analiz 8, kazanç oranını İzmir'in serbest olmayan bütün tüketimine (7,9 TWh, mesken dahil) uyguluyor. 8,8 ve 29,6 mn TL/yıl da iki farklı hacim varsayımıyla üst sınırdır (alt sınır değil). Ana sunumda bunun yerine ölçülebilir birim kullanılıyor: MWh başına ≈1,8 TL (2025 testi); gerçek TL/MWh farkı pilotta şirketin kendi portföyünde ölçülecek. Senaryolar sorulursa "farklı hacim varsayımlarıyla ölçekleme" diye anlatılır.
2. **Fiyatı tek yapıya bağlamamak.** Varsayım kaydındaki yedek yol: sonuca bağlı fiyat (kazanılan dengesizlik bedelinden pay) ya da saatlik ölçülen hacme göre fiyat. Lisansın yalnız saatlik hacimden karşılanması için MWh başına 0,95 TL gerekir; bu, MWh başına kazancın (1,77 TL) yarısından fazlası.
3. **Pilotta ölçülecek:** Ticarethane ve sulamada 10 MWh üstü (saatlik uzlaştırılan) hacmin gerçek payı ve profilli meskende aylık hacim tahmininin değeri. Fiyat bu iki sayıyla kesinleşir.

## Sınırlar

- MWh başına kazanç Türkiye geneli tüketimden ve yaklaşık dengesizlik formülünden geliyor; şirketin gerçek dengesizlik faturası değil.
- Abone sayıları tarih belirtilmemiş bir kaynaktan; mentorlara ve şirkete teyit ettirilecek.
- 16,7 TWh EPİAŞ hacmi, şirketlerin sürdürülebilirlik raporlarından türetilen satış rakamından yüksek; pazar için EPİAŞ hacmi, şirket satışı için şirketin kendi rakamı kullanılmalı (Analiz 20).
