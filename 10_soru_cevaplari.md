# Örnek Soru Cevapları

> Referanslar: 07_kavramlar.md, 03_haftalik_program.md, 06_kaynaklar.md

---

## Soru 1: Ana ve Yan Dereceler

**Soru:** Tonal armoni inşasında temel olan "ana dereceleri" ve bu ana derecelerin ilişkili olduğu "yan dereceleri" şema içerisinde romen rakamlarıyla belirtiniz.

### Çözüm Yöntemi

1. Tonal armonide **ana dereceler** tonik (I), subdominant (IV) ve dominant (V) fonksiyonlarını temsil eder
2. **Yan dereceler** bu ana derecelerin üçlü ilişkisiyle (3'er aralıkla) belirlenir
3. Her ana derecenin bir altında ve bir üstünde ilişkili yan derece bulunur

### Cevap

```
        YAN DERECELER              ANA DERECELER              YAN DERECELER
        (Alt ilişkili)                                        (Üst ilişkili)

             VI ←──────────────────── I (Tonik) ──────────────────→ III
                                      │
             II ←──────────────────── IV (Subdominant) ───────────→ VI
                                      │
            VII ←──────────────────── V (Dominant) ────────────────→ III
```

**Alternatif Şema (Fonksiyonel Gruplar):**

```
┌─────────────────────────────────────────────────────────┐
│                    TONİK GRUBU                          │
│                   I - III - VI                          │
├─────────────────────────────────────────────────────────┤
│                 SUBDOMİNANT GRUBU                       │
│                   IV - II - VI                          │
├─────────────────────────────────────────────────────────┤
│                  DOMİNANT GRUBU                         │
│                   V - VII - III                         │
└─────────────────────────────────────────────────────────┘
```

| Derece | Fonksiyon | Tip |
|:------:|-----------|:---:|
| I | Tonik | Ana |
| II | Subdominant vekili | Yan |
| III | Tonik/Dominant vekili | Yan |
| IV | Subdominant | Ana |
| V | Dominant | Ana |
| VI | Tonik vekili | Yan |
| VII | Dominant vekili | Yan |

**Kaynak:** Andrews & Sclater (1988), *Materials of Western Music* → Bkz. [06_kaynaklar.md](./06_kaynaklar.md)

---

## Soru 2: Kalış Türleri

**Soru:** Kalış türlerini fonksiyon yazımında kullanılan romen rakamlarıyla belirtiniz.

### Çözüm Yöntemi

1. **Kadans** = müzikal cümlenin sonlandırma formülü → Bkz. [07_kavramlar.md](./07_kavramlar.md)
2. Her kadans türü belirli derece ilerleyişiyle tanımlanır
3. Hafta 10 konusu: Cümle-Kadans-Armoni ilişkisi → Bkz. [03_haftalik_program.md](./03_haftalik_program.md)

### Cevap

| Kalış Türü | Romen Rakamı | Açıklama |
|------------|:------------:|----------|
| **a. Tam Kalış** | V → I | Dominant'tan Tonik'e. En güçlü ve kesin kapanış |
| **b. Yarım Kalış** | I → V (veya X → V) | Herhangi bir dereceden Dominant'a. Askıda bırakır |
| **c. Plagal Kalış** | IV → I | Subdominant'tan Tonik'e. "Amen kadansı" olarak bilinir |

**Detaylı Gösterim:**

```
a. Tam Kalış (Authentic/Perfect Cadence)
   ┌───┐    ┌───┐
   │ V │ →  │ I │     Örnek: G → C (Do majör)
   └───┘    └───┘

b. Yarım Kalış (Half Cadence)
   ┌───┐    ┌───┐
   │ X │ →  │ V │     Örnek: C → G (Do majör)
   └───┘    └───┘
   (X = herhangi bir derece, genellikle I, II veya IV)

c. Plagal Kalış (Plagal Cadence)
   ┌───┐    ┌───┐
   │IV │ →  │ I │     Örnek: F → C (Do majör)
   └───┘    └───┘
```

**Ek Kadans Türleri (Bilgi amaçlı):**

| Tür | Hareket | Özellik |
|-----|:-------:|---------|
| Aldatıcı (Deceptive) | V → VI | Beklenen I yerine VI gelir |
| Frigyalı Yarım | iv⁶ → V | Minör modda, bas yarım ses iner |

**Kaynak:** Cook (2009), *A Guide to Musical Analysis* → Bkz. [06_kaynaklar.md](./06_kaynaklar.md)

---

## Soru 3: Form Şeması Analizi

**Soru:** Verilen form şemasını tanımlayınız.

### Çözüm Yöntemi

1. Şemadaki hiyerarşiyi tanımla: Büyük harfler (A, B) → bölüm, küçük harfler (aa¹ba²) → cümlecik
2. A-B-A¹ yapısı = üç bölmeli form işareti
3. 07_kavramlar.md'deki hiyerarşi: Figür → Motif → Cümlecik → Cümle → Dönem → Bölüm → Form

### Cevap

```
a. ─────────────────────────────────────────────────
   ┌─────────────────────────────────────────────┐
   │                                             │
b. ──────►   ┌───┐         ┌───┐         ┌───┐  │
   │         │ A │         │ B │         │ A¹│  │
   │         └───┘         └───┘         └───┘  │
   │           │             │             │    │
c. ──────►   aa¹ba²      aa¹ba²a³       aa¹ba²  │
   │                                             │
   └─────────────────────────────────────────────┘
                 ╰──┬──╯     ╰──┬──╯
                   d.           e.
```

| İşaret | Cevap | Açıklama |
|:------:|-------|----------|
| **a** | **Üç Bölmeli Form (Ternary Form)** | A-B-A¹ yapısı üç bölmeli formu gösterir. A¹ değiştirilmiş tekrar |
| **b** | **Bölüm (Section/Part)** | Formun ana yapı taşları. Her biri bağımsız müzikal birim |
| **c** | **Cümlecik (Phrase)** | Bölümleri oluşturan alt birimler. Küçük harflerle gösterilir |
| **d** | **Dönem (Period)** | İki cümlecik grubu (aa¹ + ba²). Antecedent-Consequent ilişkisi |
| **e** | **Dönem (Period)** | B bölümündeki dönem. Genişletilmiş yapı (a³ eklentisi) |

**Hiyerarşi Açıklaması:**

```
FORM (Üç Bölmeli)
├── BÖLÜM A
│   ├── Dönem (d)
│   │   ├── Cümlecik: a
│   │   ├── Cümlecik: a¹
│   │   ├── Cümlecik: b
│   │   └── Cümlecik: a²
├── BÖLÜM B
│   ├── Dönem (e)
│   │   ├── Cümlecik: a
│   │   ├── Cümlecik: a¹
│   │   ├── Cümlecik: b
│   │   ├── Cümlecik: a²
│   │   └── Cümlecik: a³ (genişletme)
└── BÖLÜM A¹
    └── Dönem
        ├── Cümlecik: a
        ├── Cümlecik: a¹
        ├── Cümlecik: b
        └── Cümlecik: a²
```

**Notasyon Açıklaması:**
- `a, a¹, a², a³` → Aynı malzemenin varyasyonları
- `b` → Kontrast malzeme
- `A¹` → A bölümünün değiştirilmiş tekrarı (büyük harf = bölüm düzeyi)

**Kaynak:** Berry (1986), *Form in Music*; Usmanbaş (1974), *Müzikte Biçimler* → Bkz. [06_kaynaklar.md](./06_kaynaklar.md)

**İlgili Hafta:** H11 (Dönem), H12-13 (Binary/Ternary) → Bkz. [03_haftalik_program.md](./03_haftalik_program.md)

---

## Soru 4: Form Karşılaştırması

**Soru:** "Gelişmiş 3 Bölmeli Form" ile "Trio'lu Şarkı Formu" arasındaki temel ve dramatik farkları karşılaştırmalı olarak yazınız.

### Çözüm Yöntemi

1. Her iki form da A-B-A yapısında ama iç dinamikleri farklı
2. Karşılaştırma kriterleri: tematik ilişki, tonal yapı, boyut, karakter
3. Ders içeriği: "Üç, Bileşik Üç Bölmeli Biçim" → Bkz. [02_amac_ve_icerik.md](./02_amac_ve_icerik.md)

### Cevap

| Özellik | Gelişmiş 3 Bölmeli Form | Trio'lu Şarkı Formu |
|---------|------------------------|---------------------|
| **Yapı** | A - B - A (veya A') | A - Trio - A (Da Capo) |
| **B Bölümü Karakteri** | A ile tematik bağlantılı | Tamamen bağımsız, kontrast |
| **Tonal İlişki** | Genelde aynı tonalitede | Trio farklı tonalitede olabilir (paralel veya subdominant) |
| **Boyut** | Bölümler dengeli | Trio genellikle daha geniş ve bağımsız |
| **Geçiş** | Yumuşak geçişler | Keskin ayrım, net bölüm sınırları |
| **Tekrar** | A' (değiştirilmiş) olabilir | A aynen tekrar (Da Capo al Fine) |
| **Kullanım** | Şarkı formları, yavaş bölümler | Menuet-Trio, Scherzo-Trio |
| **Bağımsızlık** | Organik bütünlük | Her bölüm kendi içinde kapalı |

**Dramatik Farklar:**

```
GELİŞMİŞ 3 BÖLMELİ FORM
┌─────────────────────────────────────────┐
│  A ────────► B ────────► A'             │
│      (bağlantılı)  (dönüştürülmüş)      │
│                                         │
│  • Süreklilik hissi                     │
│  • Tematik gelişim                      │
│  • Organik bütünlük                     │
└─────────────────────────────────────────┘

TRİO'LU ŞARKI FORMU
┌─────────────────────────────────────────┐
│  A    ║    TRİO    ║    A               │
│       ║ (bağımsız) ║  (Da Capo)         │
│                                         │
│  • Keskin kontrast                      │
│  • İki farklı dünya                     │
│  • Dramatik karşıtlık                   │
└─────────────────────────────────────────┘
```

**Somut Örnek:**

| Form | Örnek Eser | Açıklama |
|------|------------|----------|
| Gelişmiş 3 Bölmeli | Chopin Nocturne Op. 9 No. 2 | B bölümü A'nın gelişimiyle bağlantılı |
| Trio'lu Şarkı | Mozart Serenade K. 525, Menuetto | Trio tamamen farklı karakter, sonra Menuetto Da Capo |

**Temel Fark Özeti:**
- **Gelişmiş 3 Bölmeli:** Evrim, bağlantı, süreklilik
- **Trio'lu:** Kontrast, bağımsızlık, keskinlik

**Kaynak:** Berry (1986), *Form in Music*, Chapter on Ternary Forms → Bkz. [06_kaynaklar.md](./06_kaynaklar.md)

---

## Soru 5: Partisyon Analizi

**Soru:** Verilen müziği partisyon üzerinde detaylı çözümleyiniz.

### Çözüm Yöntemi

> **Not:** Bu soru repertuvar gerektirir. Aşağıda genel çözüm metodolojisi verilmiştir.

**Adım 1: Ön İnceleme**
- Anahtar işaretine bak → Tonalite tespiti
- Ölçü sayısını say → Form tahmini
- Tekrar işaretlerini belirle

**Adım 2: Cümle Analizi**
```
Hafta 7, 9 bilgisi → Bkz. [03_haftalik_program.md]

Figür → Motif → Cümlecik → Cümle

Tipik cümle uzunlukları:
- 4 ölçü = kısa cümle
- 8 ölçü = normal cümle (antecedent + consequent)
- 16 ölçü = dönem
```

**Adım 3: Kadans Noktalarını İşaretle**
```
Hafta 10 bilgisi → Bkz. [03_haftalik_program.md]

Aranacak kadanslar:
- Tam Kalış (V → I): Cümle sonları
- Yarım Kalış (X → V): Ara duraklar
- Plagal Kalış (IV → I): Kapanışlar
```

**Adım 4: Form Şeması Çizimi**

```
Örnek Şema Formatı:

Ölçü:     1-4      5-8      9-12     13-16
          ┌───┐    ┌───┐    ┌───┐    ┌───┐
Bölüm:    │ a │    │ a'│    │ b │    │ a"│
          └───┘    └───┘    └───┘    └───┘
Kadans:     HC       PAC      HC       PAC
Tonalite:   I        I        V        I

HC = Half Cadence (Yarım Kalış)
PAC = Perfect Authentic Cadence (Tam Kalış)
```

**Adım 5: Sonuç Yazımı**

```
Form: [İsim]
Tonalite: [Ana ton] - [Modülasyonlar]
Yapı: [Bölüm harfleri]
Özel notlar: [Genişleme, elision, vs.]
```

### Örnek Çözüm (Hipotetik 16 ölçülük eser)

```
┌────────────────────────────────────────────────────────┐
│                    BİNARY FORM                          │
├──────────────────────┬─────────────────────────────────┤
│       A Bölümü       │           B Bölümü              │
│      (ö. 1-8)        │          (ö. 9-16)              │
├──────────────────────┼─────────────────────────────────┤
│   a (1-4) │ a'(5-8)  │   b (9-12) │ a" (13-16)        │
│     HC    │   PAC:V  │     HC     │    PAC:I          │
│     I     │    →V    │     V      │     →I            │
└──────────────────────┴─────────────────────────────────┘

Tonalite: Do Majör
Ana Kadanslar: ö.4 (HC), ö.8 (PAC-V), ö.12 (HC), ö.16 (PAC-I)
Form Tipi: Rounded Binary (A bölümü materyali sonda döner)
```

**Kaynak:** Cook (2009), *A Guide to Musical Analysis* → Bkz. [06_kaynaklar.md](./06_kaynaklar.md)

---

## Soru 6: İçrek Özellikler

**Soru:** Verilen müziğin içrek özelliklerini yorumlayınız.

### Çözüm Yöntemi

> **Not:** Bu soru repertuvar gerektirir. Aşağıda değerlendirme çerçevesi verilmiştir.

**"İçrek özellikler" neyi kapsar:**
- Eserin kendi iç yapısından kaynaklanan özellikler
- Dışsal referanslar (tarih, besteci biyografisi) değil, **notadaki veriler**

### Analiz Çerçevesi

**1. Melodik Özellikler**
```
□ Melodi aralık yapısı (dar/geniş)
□ Yön eğilimi (çıkıcı/inici/dalgalı)
□ Doruk noktası (climax) konumu
□ Motif tekrar ve varyasyon
```

**2. Ritmik Özellikler**
```
□ Baskın ritim kalıbı
□ Senkop kullanımı
□ Ritmik yoğunluk değişimleri
□ Ölçü içi vurgu dağılımı
```

**3. Armonik Özellikler**
```
□ Akor değişim hızı (harmonic rhythm)
□ Dissonans kullanımı ve çözümü
□ Modülasyon stratejisi
□ Kadans çeşitliliği
```

**4. Dokusal Özellikler**
```
□ Homofonik / Polifonik / Monofonik
□ Eşlik figürü tipi
□ Ses aralığı (register) kullanımı
□ Yoğunluk (texture density)
```

**5. Dinamik ve İfade**
```
□ Dinamik kontrastlar
□ Crescendo/Diminuendo yapısı
□ Artikülasyon çeşitliliği
□ Karakter tanımı
```

### Örnek Yorum Şablonu

```
[Eser Adı] içrek özellikleri:

MELODİK: Eser, dar aralıklı (büyük 2'li ve küçük 3'lü ağırlıklı)
bir melodik çizgiye sahiptir. Doruk noktası ö.12'de, B bölümünün
ortasında yer alır, bu da geciktirilmiş klimaks etkisi yaratır.

RİTMİK: 8'lik nota hareketi baskın olmakla birlikte, kadans
noktalarında ritmik genişleme (augmentation) gözlemlenir. Bu,
yapısal noktaları vurgular.

ARMONİK: Akor değişimi çoğunlukla ölçü başlarında gerçekleşir
(yavaş armonik ritim). V. derece dominant fonksiyonu güçlü
şekilde vurgulanmış, II-V-I ilerleyişi sıkça kullanılmıştır.

DOKU: Homofonik doku hakimdir. Sol el eşlik figürü Alberti bas
karakterindedir, bu da Klasik dönem üslubuna işaret eder.

GENEL KARAKTERİ: Lirik, şarkı benzeri (cantabile) bir ifade
hakimdir. Orta bölümdeki minör mod sapması kısa süreli bir
dramatik gerilim yaratır.
```

### Üslup Saptama Kriterleri

| Dönem | Tipik İçrek Özellikler |
|-------|------------------------|
| **Ortaçağ** | Modal yapı, melizmatik/syllabik denge, serbest ritim |
| **Rönesans** | Polifonik doku, imitasyon, modal kadanslar |
| **Barok** | Sürekli bas, süsleme, terraced dynamics |
| **Klasik** | Dengeli cümleler, Alberti bas, net kadanslar |
| **Romantik** | Kromatizm, geniş dinamik aralık, rubato |

**İlgili Öğrenme Çıktısı:** Ç9 - "Bir yapıtın sunduğu verilerden hareketle yapıtın üslup özellikleri hakkında saptamalar üretebilmek" → Bkz. [04_ogrenme_ciktilari.md](./04_ogrenme_ciktilari.md)

**Kaynak:** Cook (2009), *A Guide to Musical Analysis*; Derste seçilen repertuvar → Bkz. [06_kaynaklar.md](./06_kaynaklar.md)

---

## Özet: Cevap Anahtarı

| Soru | Kısa Cevap |
|:----:|------------|
| 1 | Ana: I, IV, V / Yan: II, III, VI, VII (fonksiyonel gruplar halinde) |
| 2 | Tam: V→I, Yarım: X→V, Plagal: IV→I |
| 3 | a=Üç Bölmeli Form, b=Bölüm, c=Cümlecik, d-e=Dönem |
| 4 | Gelişmiş: süreklilik-bağlantı / Trio'lu: kontrast-bağımsızlık |
| 5 | Metodoloji: Tonalite → Cümle → Kadans → Şema |
| 6 | 5 kategori: Melodi, Ritim, Armoni, Doku, İfade |
