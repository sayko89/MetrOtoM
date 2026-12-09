"""Dinamik bildirim bütçesi motoru (Analiz 24).

Sabit aylık/haftalık kota yerine risk ve tepki odaklı kurallar:
1. Risk tetikleme: bildirim takvime göre değil, kritik eşik aşılınca gider (sıcak/dengesizlik riski ya da SKTT aşım olasılığı).
2. 48 saat kuralı: aynı aboneye aynı gerekçeyle 48 saat dolmadan tekrar anlık bildirim yok.
3. Soğuma: üst üste 3 kritik sıcak uyarısına etkileşim (açma/onay; OSOS'ta saatlik kaydırma) yoksa anlık bildirim ay sonuna kadar
   susturulur; o ay için tek özet (SMS/e-posta) planlanır.
SKTT eşiği: Analiz 24'e göre aylık okumalı sayaçta %70 olasılık eşiği aşacak aboneyi yaz içinde yakalayamıyor; varsayılan %50.
"""
from dataclasses import dataclass, field
from datetime import date

SKTT_LIMIT_KWH = 3000      # 2027 mesken son kaynak limiti (EPDK, 30.10.2026)


@dataclass
class NotificationBudgetEngine:
    bekleme_saat: int = 48
    soguma_esigi: int = 3
    sktt_esik: float = 0.50
    _son: dict = field(default_factory=dict)
    _sessiz_ust_uste: dict = field(default_factory=dict)
    _soguma_ay: dict = field(default_factory=dict)
    ozet_kuyrugu: set = field(default_factory=set)

    def sogumada(self, abone, gun: date) -> bool:
        return self._soguma_ay.get(abone) == (gun.year, gun.month)

    def karar(self, abone, gun: date, gerekce: str) -> bool:
        """gerekce: 'sicak' ya da 'sktt'. True dönerse anlık bildirim gönderilir."""
        if self.sogumada(abone, gun):
            self.ozet_kuyrugu.add((abone, gun.year, gun.month))
            return False
        onceki = self._son.get((abone, gerekce))
        if onceki is not None and (gun - onceki).days * 24 < self.bekleme_saat:
            return False
        self._son[(abone, gerekce)] = gun
        return True

    def sktt_gerekli(self, asim_olasiligi: float) -> bool:
        return asim_olasiligi > self.sktt_esik

    def etkilesim(self, abone, gun: date, gerekce: str, oldu: bool):
        """Uygulama içi açma/onay ya da OSOS'ta ölçülen kaydırma geri bildirimi."""
        if gerekce != "sicak":
            return
        n = 0 if oldu else self._sessiz_ust_uste.get(abone, 0) + 1
        self._sessiz_ust_uste[abone] = n
        if n >= self.soguma_esigi:
            self._soguma_ay[abone] = (gun.year, gun.month)
            self._sessiz_ust_uste[abone] = 0
