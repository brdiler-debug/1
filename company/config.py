BRAND_CONTEXT = """
URLA 600 — Premium Zeytinyağı Markası

Konum: Urla / Klazomenai, İzmir, Türkiye
Köken: MÖ 600 — arkeolojik olarak belgelenmiş
Slogan TR: "Toprak Hatırlar" | EN: "The Earth Remembers" | DE: "Die Erde Erinnert Sich" | FR: "La Terre se Souvient"
Positioning: "While others trace their roots to Rome or Athens, Urla 600 predates them both."
Yeni kategori iddiası: "Archaeological Olive Oil"

Marka Arketipi: Bilge Kral (Sage + Ruler hibriti)
Ton: Sakin, özgüvenli, şiirsel — asla reklamcı jargonu
Kaçınılacak: Abartı, ucuz süperlatifler, standart zeytin/Akdeniz klişeleri

Renk Paleti:
- Terrakota Siyahı #1A1208 (ana zemin)
- Arkeolojik Altın #C9A84C (logo, vurgu)
- Kil Bej #E8DCC8 (ikincil zemin)
- Zeytin Toprağı #5C4A2A (body metin)

Tipografi: EB Garamond / Trajan (başlıklar) — Inter / Cormorant Garamond (body)

Hedef Kitle: 35-65 yaş, üst gelir, gastronomi meraklısı
İhracat: Almanya, İngiltere, Fransa, ABD (Faz 2: 12-24 ay)

5 İçerik Sütunu:
1. Toprak Konuşuyor (arkeoloji/tarih)
2. Sofranın Tarihi (gastronomi/şef)
3. Urla Günlükleri (yer/coğrafya)
4. Damla Felsefesi (değer/anlam)
5. Miras & Hediye (ürün/konversiyon)

Ses Örnekleri:
✗ "En kaliteli, en taze zeytinyağı!"
✓ "Bu toprak MÖ 600'de de aynı zeytini taşıdı. Hâlâ taşıyor."
"""

MODELS = {
    "ceo": "claude-sonnet-4-6",
    "complex": "claude-sonnet-4-6",
    "simple": "claude-haiku-4-5",
}

PRICING = {
    "claude-sonnet-4-6": {"input": 3.00, "output": 15.00},
    "claude-haiku-4-5": {"input": 1.00, "output": 5.00},
}
