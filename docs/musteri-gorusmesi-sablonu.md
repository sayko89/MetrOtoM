# Müşteri görüşmesi şablonu

Henüz hiç müşteri görüşmesi yapmadık. Bu en büyük boşluğumuz: [varsayım kaydındaki](varsayim-kaydi.md) en riskli üç varsayımın ikisi (P2 ödeme isteği, V1 veri) yalnız görüşmeyle sınanabilir. Bu şablon üç görüşme türü içindir. Her görüşme, hangi varsayımı sınadığını ve [değer önerisi kanvasındaki](deger-onerisi-kanvasi.md) hangi acıyı doğruladığını kaydeder.

| Görüşme | Kimle | Süre | Hedef sayı | Sınadığı varsayımlar |
|---|---|---|---|---|
| A | Aydem ve Gediz Perakende portföy (enerji alım, tahmin) ekibi | 25–30 dk | Her şirketten 1–2 kişi | PA1–PA3, T1, V1, P2 |
| B | Aydem ve Gediz Perakende müşteri ilişkileri (çağrı merkezi, itiraz, ticari kalite) ekibi | 20–25 dk | Her şirketten 1–2 kişi | MA1–MA3, P1, P2 |
| C | Ege'de mesken abonesi (tercihen bir kısmı klimalı, bir kısmı üç zamanlı tarifeli) | 10 dk | 8–10 kişi | AA1–AA3, A1, A2, A3 |

## Görüşme kuralları

1. **Önce dinle, sonra göster.** İlk 15 dakika ürünü anlatmayın; karşı tarafın bugün nasıl çalıştığını öğrenin. Demo sona kalır.
2. **Geçmişi sor, geleceği değil.** "Kullanır mıydınız?" yerine "Son sıcak dalgada ne yaptınız?" Hayalî cevap değil, yaşanmış olay arıyoruz.
3. **Rakam iste.** "Çok itiraz geliyor" değil, "Ağustos'ta kaç itiraz geldi?" Bilmiyorsa "Kim bilir?" diye sorun.
4. **Övgü veri değildir.** "Güzel fikir" not edilir ama sinyal sayılmaz. Sinyal, bir sonraki adımı kabul etmektir: veri, toplantı, tanıştırma, imza.
5. **Kişisel veri yok.** Abone görüşmelerinde isim, adres, abone numarası alınmaz. Notlarda yalnız rol ve il yazılır. Doldurulmuş notlar herkese açık bu depoya konmaz; ekip klasöründe tutulur.
6. **İki kişi girin.** Biri sorar, biri not alır. Görüşmeden sonraki 30 dakika içinde not formunu doldurun.

---

## A. Portföy ekibi

**Açılış (1 dk):** "Ege'de hava tahminini tüketim tahminine çeviren bir proje üzerinde çalışıyoruz. Size bir şey satmak için değil, işinizi nasıl yaptığınızı anlamak için buradayız. Yaklaşık 25 dakika sürer."

**Bugünkü iş (10 dk)**
1. Ertesi günün tüketim tahminini nasıl yapıyorsunuz? Hangi veriler giriyor, kim karar veriyor? *(PA2)*
2. Hava tahmini bu sürece nerede, nasıl giriyor? Hangi kaynaktan? *(PA2)*
3. Saatlik ölçülen portföy ile profilli portföyün payı ne? Profilli tarafta sıcak günü nasıl ele alıyorsunuz? *(PA3)*

**Son sıcak dalga (8 dk)**
4. Temmuz 2025'teki sıcak dalgayı hatırlıyor musunuz (22–28 Temmuz)? O hafta tahmin ne kadar şaştı? *(PA1)*
5. Dengesizlik maliyetinizin yıllık büyüklüğü kabaca nedir? Yazın payı ne? *(PA1, T1)*
6. Tahmin hatasını hangi ölçütle izliyorsunuz (MAPE, dengesizlik TL'si, başka)? Kime raporlanıyor? *(PK1)*

**Satın alma (4 dk)**
7. Daha önce dışarıdan tahmin ya da veri hizmeti aldınız mı? Karar kimde, süreç ne kadar sürdü? *(P2)*
8. Yeni bir aracı denemek için hangi kanıtı görmeniz gerekir? *(P2)*

**Gösterim (3 dk):** Demo, "Geçmişte doğrula → Temmuz 2025 → Cum 25": 48 saatlik yanlış tahmin bedeli −%51. Sonra sorun: "Bu sizin portföyünüzde de çıkar mı? Neden çıkmaz?"

**Son soru (bkz. aşağıda):** "Siz bize nasıl katkı sağlarsınız?"

---

## B. Müşteri ilişkileri ekibi

**Bugünkü iş (8 dk)**
1. Yaz faturası itirazları ne zaman başlıyor, ne zaman zirve yapıyor? *(MA1)*
2. 2025 Ağustos'ta kaç itiraz ve çağrı geldi? Bir itirazın size maliyeti (çağrı süresi, iş gücü) ne? *(MA2)*
3. Ticari kalite raporlarında hangi gösterge sizi en çok zorluyor? *(MK1)*

**Fatura şoku (7 dk)**
4. Yüksek fatura gelmeden aboneyi uyardığınız oldu mu? Ne oldu? *(MG1)*
5. Uygulamanızı aktif kullanan mesken abonesi oranı nedir? Bildirim izni verenlerin oranı? *(A1, en kritik soru)*
6. 2027'de 3.000 kWh sınırı için hazırlık yapıyor musunuz? Bu abonelerin kaçının ayrılmasından endişe ediyorsunuz? *(MA3)*

**Gösterim (3 dk):** Demo, abone ekranı ve sınır uyarısı. "Bu bildirim sizin uygulamanızdan gitse itirazlarda fark yaratır mı? Ne ters gidebilir?" *(P1)*

**Son soru:** "Siz bize nasıl katkı sağlarsınız?"

---

## C. Mesken abonesi (kısa, 10 dk)

Önce izin: "Elektrik faturasıyla ilgili bir öğrenci projesi için 10 dakikalık sorular. İsim ya da adres almıyoruz."

1. Hangi ildesiniz; evde klima var mı; tarifeniz tek zamanlı mı, üç zamanlı mı? *(profil)*
2. Geçen yaz bir fatura sizi şaşırttı mı? Ne yaptınız (ödediniz, itiraz ettiniz, aradınız)? *(AA1, MA1)*
3. Elektrik şirketinizin mobil uygulaması telefonunuzda var mı? Bildirimleri açık mı? *(A1)*
4. Hangi uygulamaların bildirimlerini kapattınız? Neden? *(A3)*
5. "Yarın 18:00–22:00 arası çok sıcak ve pahalı; klimayı 26°C'de tutun" diye bir mesaj gelse ne yapardınız? Son bir yıl içinde böyle bir uyarıya uyduğunuz oldu mu? *(A2; yaşanmış davranışı sorun)*
6. 3.000 kWh sınırını duydunuz mu? Yıllık tüketiminizi biliyor musunuz? *(AA2)*

Son soru, abone için: "Pilot başlarsa bildirimleri denemeye gönüllü olur musunuz?" (Evet diyenin yalnız ilini ve tarifesini not edin; iletişim bilgisi pilot başlayınca şirket üzerinden alınır.)

---

## Son soru: "Siz bize nasıl katkı sağlarsınız?"

Güven Karaöz'ün önerisi: her görüşme bununla biter. Açık uçlu sorun, cevap gelmezse sırayla seçenek sunun. Her seçenek bir varsayımı sınar ve bir bağlılık düzeyidir.

| Düzey | Hedef cevap | Sınadığı | Sonraki adım |
|---|---|---|---|
| 1 | Bizi doğru kişiyle tanıştırmak | Kanal | Tanıştırma e-postası, tarih |
| 2 | Kendi tahmin hatalarını ya da itiraz sayılarını toplulaştırılmış paylaşmak | PA1, MA2 | Tek sayfalık veri isteği |
| 3 | Anonim, toplulaştırılmış saatlik tüketim (4 haftalık geriye dönük test için) | V1, T1 | [Pilot veri talebi](pilot-veri-talebi.md), veri protokolü |
| 4 | Pilot bölge ya da sınırlı abone grubu (kontrol gruplu bildirim denemesi) | A1, A2, P1 | Pilot tasarımı toplantısı |
| 5 | Niyet mektubu: "Sonuçlar eşiği geçerse ücretli pilotu değerlendiririz" | P2 | Mektup taslağını biz hazırlarız |

Cevap "bilmiyorum" ise: "Sizin yerinizde olsak 4 haftalık geriye dönük bir test için hangi veriyi istemek makul olur?"
Cevap "hayır" ise nedenini sorun ve not edin; bu da veridir.

---

## Not formu (her görüşmeden sonra)

| Alan | Doldurun |
|---|---|
| Tarih, görüşme türü (A/B/C) | |
| Rol ve kurum (isim yok) | |
| Görüşmeyi kim yaptı, kim not aldı | |
| En önemli üç cümle (mümkünse aynen) | |
| Doğrulanan acılar (kod) | |
| Çürüyen ya da beklenmedik bulgular | |
| Rakamlar (itiraz sayısı, dengesizlik TL'si, uygulama kullanımı…) | |
| Son soruya cevap ve bağlılık düzeyi (0–5) | |
| Etkilenen varsayımlar ve yönü (güçlendi / zayıfladı) | |
| Sonraki adım, sorumlu, tarih | |

Her görüşmeden sonra [varsayım kaydının](varsayim-kaydi.md) "Durum" ve "Bugünkü kanıt" sütunları güncellenir. 5 görüşmede bir kanvas gözden geçirilir.

---

## İlk fırsatlar

- **10 Aralık mentor görüşmesi (Elif Tunalı Çalışkan, Murat Ödemiş):** Mentorlar müşteri değil; onlara düzey 1'i sorun: "Aydem ya da Gediz Perakende'de portföy veya müşteri ilişkileri tarafında bizi kimle tanıştırabilirsiniz?" Murat Bey'e ayrıca: "Bu soruları sizce bir enerji şirketinde kime sormalıyız, ilk görüşmede neyi sormamalıyız?"
- **Kamp:** Aydem/Gediz tarafından gelen jüri ve mentorlar düzey 1–3 için en kısa yol. Gediz verisi talebi kamp tarafında zaten açık; görüşmede bunun takibi istenebilir.
- **Abone görüşmeleri:** Ekipten her biri Ege'den 2–3 tanıdık mesken abonesiyle C görüşmesini yapabilir; en ucuz ve hızlı başlangıç bu.
