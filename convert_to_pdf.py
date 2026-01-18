# -*- coding: utf-8 -*-
from fpdf import FPDF
import re

class PDF(FPDF):
    def __init__(self):
        super().__init__()
        self.add_font("DejaVu", "", "C:/Windows/Fonts/arial.ttf", uni=True)
        self.add_font("DejaVu", "B", "C:/Windows/Fonts/arialbd.ttf", uni=True)
        self.add_font("DejaVu", "I", "C:/Windows/Fonts/ariali.ttf", uni=True)

    def header(self):
        self.set_font('DejaVu', 'I', 9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, 'GNM211 - Müzik Teorisi ve Armoni', 0, 0, 'C')
        self.ln(15)

    def footer(self):
        self.set_y(-15)
        self.set_font('DejaVu', 'I', 8)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, f'Sayfa {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('DejaVu', 'B', 16)
        self.set_text_color(26, 82, 118)
        self.set_fill_color(234, 242, 248)
        self.cell(0, 12, title, 0, 1, 'L', True)
        self.ln(4)

    def section_title(self, title):
        self.set_font('DejaVu', 'B', 12)
        self.set_text_color(40, 116, 166)
        self.cell(0, 8, title, 0, 1, 'L')
        self.ln(2)

    def question_box(self, text):
        self.set_font('DejaVu', 'B', 11)
        self.set_text_color(39, 174, 96)
        self.set_fill_color(213, 245, 227)
        self.multi_cell(0, 7, text, 0, 'L', True)
        self.ln(3)

    def body_text(self, text):
        self.set_font('DejaVu', '', 10)
        self.set_text_color(51, 51, 51)
        self.multi_cell(0, 6, text)
        self.ln(2)

    def code_block(self, text):
        self.set_font('Courier', '', 9)
        self.set_text_color(236, 240, 241)
        self.set_fill_color(44, 62, 80)

        lines = text.strip().split('\n')
        for line in lines:
            self.cell(0, 5, line, 0, 1, 'L', True)
        self.ln(3)

    def add_table(self, headers, rows):
        self.set_font('DejaVu', 'B', 9)
        self.set_fill_color(40, 116, 166)
        self.set_text_color(255, 255, 255)

        col_width = (self.w - 20) / len(headers)

        for header in headers:
            self.cell(col_width, 8, header, 1, 0, 'C', True)
        self.ln()

        self.set_font('DejaVu', '', 9)
        self.set_text_color(51, 51, 51)

        fill = False
        for row in rows:
            if fill:
                self.set_fill_color(248, 249, 250)
            else:
                self.set_fill_color(255, 255, 255)
            for cell in row:
                self.cell(col_width, 7, str(cell), 1, 0, 'L', True)
            self.ln()
            fill = not fill
        self.ln(3)

pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=20)
pdf.add_page()

# Başlık
pdf.set_font('DejaVu', 'B', 24)
pdf.set_text_color(26, 82, 118)
pdf.cell(0, 15, 'Örnek Soru Cevapları', 0, 1, 'C')

pdf.set_font('DejaVu', 'I', 11)
pdf.set_text_color(100, 100, 100)
pdf.cell(0, 8, 'GNM211 - Müzik Teorisi ve Armoni Dersi', 0, 1, 'C')
pdf.ln(5)

# Çizgi
pdf.set_draw_color(40, 116, 166)
pdf.set_line_width(0.5)
pdf.line(10, pdf.get_y(), 200, pdf.get_y())
pdf.ln(10)

# ==================== SORU 1 ====================
pdf.chapter_title('Soru 1: Ana ve Yan Dereceler')

pdf.question_box('Soru: Tonal armoni inşasında temel olan "ana dereceleri" ve bu ana derecelerin ilişkili olduğu "yan dereceleri" şema içerisinde romen rakamlarıyla belirtiniz.')

pdf.section_title('Çözüm Yöntemi')
pdf.body_text('1. Tonal armonide ana dereceler tonik (I), subdominant (IV) ve dominant (V) fonksiyonlarını temsil eder.')
pdf.body_text('2. Yan dereceler bu ana derecelerin üçlü ilişkisiyle (3\'er aralıkla) belirlenir.')
pdf.body_text('3. Her ana derecenin bir altında ve bir üstünde ilişkili yan derece bulunur.')

pdf.section_title('Cevap')
pdf.add_table(
    ['Derece', 'Fonksiyon', 'Tip'],
    [
        ['I', 'Tonik', 'Ana'],
        ['II', 'Subdominant vekili', 'Yan'],
        ['III', 'Tonik/Dominant vekili', 'Yan'],
        ['IV', 'Subdominant', 'Ana'],
        ['V', 'Dominant', 'Ana'],
        ['VI', 'Tonik vekili', 'Yan'],
        ['VII', 'Dominant vekili', 'Yan'],
    ]
)

pdf.section_title('Fonksiyonel Gruplar')
pdf.set_font('DejaVu', '', 10)
pdf.set_text_color(51, 51, 51)
pdf.body_text('• TONİK GRUBU: I - III - VI')
pdf.body_text('• SUBDOMİNANT GRUBU: IV - II - VI')
pdf.body_text('• DOMİNANT GRUBU: V - VII - III')

# ==================== SORU 2 ====================
pdf.add_page()
pdf.chapter_title('Soru 2: Kalış Türleri')

pdf.question_box('Soru: Kalış türlerini fonksiyon yazımında kullanılan romen rakamlarıyla belirtiniz.')

pdf.section_title('Çözüm Yöntemi')
pdf.body_text('1. Kadans = müzikal cümlenin sonlandırma formülü')
pdf.body_text('2. Her kadans türü belirli derece ilerleyişiyle tanımlanır')
pdf.body_text('3. Hafta 10 konusu: Cümle-Kadans-Armoni ilişkisi')

pdf.section_title('Cevap')
pdf.add_table(
    ['Kalış Türü', 'Romen Rakamı', 'Açıklama'],
    [
        ['Tam Kalış', 'V → I', 'Dominant\'tan Tonik\'e. En güçlü kapanış'],
        ['Yarım Kalış', 'X → V', 'Herhangi bir dereceden Dominant\'a'],
        ['Plagal Kalış', 'IV → I', 'Subdominant\'tan Tonik\'e. "Amen kadansı"'],
    ]
)

pdf.section_title('Ek Kadans Türleri (Bilgi amaçlı)')
pdf.add_table(
    ['Tür', 'Hareket', 'Özellik'],
    [
        ['Aldatıcı', 'V → VI', 'Beklenen I yerine VI gelir'],
        ['Frigyalı Yarım', 'iv⁶ → V', 'Minör modda, bas yarım ses iner'],
    ]
)

# ==================== SORU 3 ====================
pdf.add_page()
pdf.chapter_title('Soru 3: Form Şeması Analizi')

pdf.question_box('Soru: Verilen form şemasını tanımlayınız.')

pdf.section_title('Çözüm Yöntemi')
pdf.body_text('1. Şemadaki hiyerarşiyi tanımla: Büyük harfler (A, B) → bölüm, küçük harfler (aa¹ba²) → cümlecik')
pdf.body_text('2. A-B-A¹ yapısı = üç bölmeli form işareti')
pdf.body_text('3. Hiyerarşi: Figür → Motif → Cümlecik → Cümle → Dönem → Bölüm → Form')

pdf.section_title('Cevap')
pdf.add_table(
    ['İşaret', 'Cevap', 'Açıklama'],
    [
        ['a', 'Üç Bölmeli Form', 'A-B-A¹ yapısı üç bölmeli formu gösterir'],
        ['b', 'Bölüm (Section)', 'Formun ana yapı taşları'],
        ['c', 'Cümlecik (Phrase)', 'Bölümleri oluşturan alt birimler'],
        ['d', 'Dönem (Period)', 'İki cümlecik grubu (aa¹ + ba²)'],
        ['e', 'Dönem (Period)', 'B bölümündeki genişletilmiş dönem'],
    ]
)

pdf.section_title('Notasyon Açıklaması')
pdf.body_text('• a, a¹, a², a³ → Aynı malzemenin varyasyonları')
pdf.body_text('• b → Kontrast malzeme')
pdf.body_text('• A¹ → A bölümünün değiştirilmiş tekrarı')

# ==================== SORU 4 ====================
pdf.add_page()
pdf.chapter_title('Soru 4: Form Karşılaştırması')

pdf.question_box('Soru: "Gelişmiş 3 Bölmeli Form" ile "Trio\'lu Şarkı Formu" arasındaki temel ve dramatik farkları karşılaştırmalı olarak yazınız.')

pdf.section_title('Karşılaştırma Tablosu')
pdf.add_table(
    ['Özellik', 'Gelişmiş 3 Bölmeli', 'Trio\'lu Şarkı'],
    [
        ['Yapı', 'A - B - A (veya A\')', 'A - Trio - A (Da Capo)'],
        ['B Bölümü', 'A ile tematik bağlantılı', 'Tamamen bağımsız, kontrast'],
        ['Tonal İlişki', 'Genelde aynı tonalitede', 'Farklı tonalite olabilir'],
        ['Boyut', 'Bölümler dengeli', 'Trio daha geniş ve bağımsız'],
        ['Geçiş', 'Yumuşak geçişler', 'Keskin ayrım, net sınırlar'],
        ['Tekrar', 'A\' değiştirilmiş olabilir', 'A aynen tekrar (Da Capo)'],
        ['Kullanım', 'Şarkı formları, yavaş bölümler', 'Menuet-Trio, Scherzo-Trio'],
    ]
)

pdf.section_title('Dramatik Farklar')
pdf.body_text('GELİŞMİŞ 3 BÖLMELİ FORM:')
pdf.body_text('• Süreklilik hissi, tematik gelişim, organik bütünlük')
pdf.ln(2)
pdf.body_text('TRİO\'LU ŞARKI FORMU:')
pdf.body_text('• Keskin kontrast, iki farklı dünya, dramatik karşıtlık')

pdf.section_title('Temel Fark Özeti')
pdf.body_text('• Gelişmiş 3 Bölmeli: Evrim, bağlantı, süreklilik')
pdf.body_text('• Trio\'lu: Kontrast, bağımsızlık, keskinlik')

# ==================== SORU 5 ====================
pdf.add_page()
pdf.chapter_title('Soru 5: Partisyon Analizi')

pdf.question_box('Soru: Verilen müziği partisyon üzerinde detaylı çözümleyiniz.')

pdf.set_font('DejaVu', 'I', 10)
pdf.set_text_color(100, 100, 100)
pdf.body_text('Not: Bu soru repertuvar gerektirir. Aşağıda genel çözüm metodolojisi verilmiştir.')

pdf.section_title('Adım 1: Ön İnceleme')
pdf.body_text('• Anahtar işaretine bak → Tonalite tespiti')
pdf.body_text('• Ölçü sayısını say → Form tahmini')
pdf.body_text('• Tekrar işaretlerini belirle')

pdf.section_title('Adım 2: Cümle Analizi')
pdf.body_text('Figür → Motif → Cümlecik → Cümle')
pdf.body_text('Tipik cümle uzunlukları:')
pdf.body_text('• 4 ölçü = kısa cümle')
pdf.body_text('• 8 ölçü = normal cümle (antecedent + consequent)')
pdf.body_text('• 16 ölçü = dönem')

pdf.section_title('Adım 3: Kadans Noktalarını İşaretle')
pdf.body_text('Aranacak kadanslar:')
pdf.body_text('• Tam Kalış (V → I): Cümle sonları')
pdf.body_text('• Yarım Kalış (X → V): Ara duraklar')
pdf.body_text('• Plagal Kalış (IV → I): Kapanışlar')

pdf.section_title('Adım 4: Form Şeması Çizimi')
pdf.body_text('Örnek format: Ölçü numaraları, bölüm harfleri, kadans türleri, tonalite')

pdf.section_title('Adım 5: Sonuç Yazımı')
pdf.body_text('Form: [İsim] | Tonalite: [Ana ton - Modülasyonlar] | Yapı: [Bölüm harfleri]')

# ==================== SORU 6 ====================
pdf.add_page()
pdf.chapter_title('Soru 6: İçrek Özellikler')

pdf.question_box('Soru: Verilen müziğin içrek özelliklerini yorumlayınız.')

pdf.set_font('DejaVu', 'I', 10)
pdf.set_text_color(100, 100, 100)
pdf.body_text('Not: Bu soru repertuvar gerektirir. Aşağıda değerlendirme çerçevesi verilmiştir.')

pdf.section_title('"İçrek özellikler" neyi kapsar?')
pdf.body_text('• Eserin kendi iç yapısından kaynaklanan özellikler')
pdf.body_text('• Dışsal referanslar (tarih, besteci biyografisi) değil, notadaki veriler')

pdf.section_title('1. Melodik Özellikler')
pdf.body_text('□ Melodi aralık yapısı (dar/geniş)  □ Yön eğilimi (çıkıcı/inici/dalgalı)')
pdf.body_text('□ Doruk noktası (climax) konumu  □ Motif tekrar ve varyasyon')

pdf.section_title('2. Ritmik Özellikler')
pdf.body_text('□ Baskın ritim kalıbı  □ Senkop kullanımı')
pdf.body_text('□ Ritmik yoğunluk değişimleri  □ Ölçü içi vurgu dağılımı')

pdf.section_title('3. Armonik Özellikler')
pdf.body_text('□ Akor değişim hızı (harmonic rhythm)  □ Dissonans kullanımı ve çözümü')
pdf.body_text('□ Modülasyon stratejisi  □ Kadans çeşitliliği')

pdf.section_title('4. Dokusal Özellikler')
pdf.body_text('□ Homofonik / Polifonik / Monofonik  □ Eşlik figürü tipi')
pdf.body_text('□ Ses aralığı (register) kullanımı  □ Yoğunluk (texture density)')

pdf.section_title('5. Dinamik ve İfade')
pdf.body_text('□ Dinamik kontrastlar  □ Crescendo/Diminuendo yapısı')
pdf.body_text('□ Artikülasyon çeşitliliği  □ Karakter tanımı')

pdf.section_title('Üslup Saptama Kriterleri')
pdf.add_table(
    ['Dönem', 'Tipik İçrek Özellikler'],
    [
        ['Ortaçağ', 'Modal yapı, melizmatik/syllabik denge, serbest ritim'],
        ['Rönesans', 'Polifonik doku, imitasyon, modal kadanslar'],
        ['Barok', 'Sürekli bas, süsleme, terraced dynamics'],
        ['Klasik', 'Dengeli cümleler, Alberti bas, net kadanslar'],
        ['Romantik', 'Kromatizm, geniş dinamik aralık, rubato'],
    ]
)

# ==================== ÖZET ====================
pdf.add_page()
pdf.chapter_title('Özet: Cevap Anahtarı')

pdf.add_table(
    ['Soru', 'Kısa Cevap'],
    [
        ['1', 'Ana: I, IV, V / Yan: II, III, VI, VII (fonksiyonel gruplar)'],
        ['2', 'Tam: V→I, Yarım: X→V, Plagal: IV→I'],
        ['3', 'a=Üç Bölmeli Form, b=Bölüm, c=Cümlecik, d-e=Dönem'],
        ['4', 'Gelişmiş: süreklilik-bağlantı / Trio\'lu: kontrast-bağımsızlık'],
        ['5', 'Metodoloji: Tonalite → Cümle → Kadans → Şema'],
        ['6', '5 kategori: Melodi, Ritim, Armoni, Doku, İfade'],
    ]
)

# PDF'i kaydet
pdf.output('10_soru_cevaplari.pdf')
print("PDF başarıyla oluşturuldu: 10_soru_cevaplari.pdf")
