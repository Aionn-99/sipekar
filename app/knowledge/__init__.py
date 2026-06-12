"""
Knowledge Base untuk SIPEKAR
Berisi seluruh rule dan pertanyaan untuk sistem pakar
"""

# ============================================================================
# MODULE 1: PERTANYAAN DIAGNOSIS FASE KARIR
# ============================================================================

QUESTIONS_MODULE_1 = [
    {
        'id': 'P1',
        'module': 'module_1',
        'order': 1,
        'text': 'Apakah kamu memiliki penghasilan aktif yang konsisten dari menjual kemampuanmu?',
        'help_text': 'Misalnya: gaji, upah jasa, atau income dari proyek yang rutin',
        'question_type': 'yes_no',
        'fact': 'penghasilan_aktif_konsisten'
    },
    {
        'id': 'P2',
        'module': 'module_1',
        'order': 2,
        'text': 'Pernahkah ada orang lain yang membayarmu untuk suatu skill atau kemampuan?',
        'help_text': 'Apapun jumlahnya, sekecil apapun. Yang penting pernah ada nilai uang yang diterima.',
        'question_type': 'yes_no',
        'fact': 'skill_pernah_dibayar'
    },
    {
        'id': 'P3',
        'module': 'module_1',
        'order': 3,
        'text': 'Apakah penghasilan bulananmu sudah melebihi pengeluaran bulananmu?',
        'help_text': 'Ini akan menunjukkan apakah kamu mulai memiliki surplus untuk ditabung/diinvestasikan',
        'question_type': 'yes_no',
        'fact': 'penghasilan_melebihi_pengeluaran'
    },
    {
        'id': 'P4',
        'module': 'module_1',
        'order': 4,
        'text': 'Apakah kamu sudah mulai berinvestasi (reksadana, saham, crypto, atau bentuk investasi lainnya)?',
        'help_text': 'Investasi berarti sudah ada aset yang dibangun untuk passive income',
        'question_type': 'yes_no',
        'fact': 'sudah_investasi'
    },
]

# ============================================================================
# MODULE 2: PERTANYAAN DIAGNOSIS KESIAPAN INCOME (UNTUK FASE 1 SAJA)
# ============================================================================

QUESTIONS_MODULE_2 = [
    {
        'id': 'Q1',
        'module': 'module_2',
        'order': 1,
        'text': 'Darihal kapabilitas: Apakah kamu sudah bisa menghasilkan output nyata yang berkualitas di bidang expertise-mu?',
        'help_text': 'Output nyata = sesuatu yang konkret (bukan hanya teori) yang bisa ditunjukkan sebagai bukti kemampuan',
        'question_type': 'yes_no',
        'fact': 'bisa_hasilkan_output_nyata'
    },
    {
        'id': 'Q2',
        'module': 'module_2',
        'order': 2,
        'text': 'Darihal bukti: Apakah kamu punya portofolio atau track record yang bisa ditunjukkan?',
        'help_text': 'Portofolio = dokumentasi dari output yang sudah pernah kamu hasilkan',
        'question_type': 'yes_no',
        'fact': 'punya_portofolio'
    },
    {
        'id': 'Q3',
        'module': 'module_2',
        'order': 3,
        'text': 'Darihal visibilitas: Apakah jaringan sosialmu (teman, keluarga, kolega) tahu bahwa kamu punya skill/keahlian ini?',
        'help_text': 'Visibilitas = orang di sekitarmu aware tentang kemampuan spesifik yang kamu miliki',
        'question_type': 'yes_no',
        'fact': 'jaringan_tahu_skill'
    },
    {
        'id': 'Q4',
        'module': 'module_2',
        'order': 4,
        'text': 'Darihal relevansi: Apakah skill ini relevan dengan masalah atau kebutuhan yang orang lain mau bayar untuk diselesaikan?',
        'help_text': 'Relevansi = ada permintaan pasar, ada orang yang mencari expertise seperti ini',
        'question_type': 'yes_no',
        'fact': 'skill_relevan_pasar'
    },
]

# ============================================================================
# MODULE 1: RULES UNTUK DIAGNOSIS FASE KARIR
# ============================================================================

RULES_MODULE_1 = [
    # FASE 1: Kapabilitas
    {
        'id': 'R01',
        'module': 'module_1',
        'conditions': [
            {'fact': 'penghasilan_aktif_konsisten', 'value': 'TIDAK'},
            {'fact': 'skill_pernah_dibayar', 'value': 'TIDAK'},
        ],
        'conclusion': 'Fase 1',
        'diagnosis': 'Fase Kapabilitas',
        'recommendation': '''Kamu berada di Fase 1 - Kapabilitas. Ini adalah fase paling fundamental di mana tugasmu adalah membangun satu area keahlian yang bernilai bagi orang lain.

Fokus utama:
1. Identifikasi skill apa yang ingin kamu kuasai
2. Pelajari dengan konsisten
3. Buat output nyata dari pembelajaran ini
4. Tawarkan kepada orang di jaringanmu

Jangan khawatir income belum ada - tahap ini adalah investasi untuk membangun fondasi yang akan menghasilkan income di fase selanjutnya.'''
    },
    
    # FASE 1: Kapabilitas (salah satu pernah dibayar tapi belum konsisten)
    {
        'id': 'R02',
        'module': 'module_1',
        'conditions': [
            {'fact': 'penghasilan_aktif_konsisten', 'value': 'TIDAK'},
            {'fact': 'skill_pernah_dibayar', 'value': 'YA'},
        ],
        'conclusion': 'Fase 1',
        'diagnosis': 'Fase Kapabilitas - Pernah Menghasilkan',
        'recommendation': '''Kamu pernah menghasilkan income dari skill, tapi belum konsisten. Ini menunjukkan bahwa kemampuanmu sudah diakui orang lain, tapi perlu di-scale.

Langkah berikutnya:
1. Analisis apa yang membuat orang pernah membayarmu
2. Ulangi proses itu secara konsisten
3. Bangun sistem untuk membuat income ini stabil dan terulang
4. Dokumentasikan hasil sebagai portofolio

Ini adalah transisi menuju Fase 2. Jangan berhenti di sini.'''
    },
    
    # FASE 2: Income Aktif
    {
        'id': 'R03',
        'module': 'module_1',
        'conditions': [
            {'fact': 'penghasilan_aktif_konsisten', 'value': 'YA'},
            {'fact': 'penghasilan_melebihi_pengeluaran', 'value': 'TIDAK'},
            {'fact': 'sudah_investasi', 'value': 'TIDAK'},
        ],
        'conclusion': 'Fase 2',
        'diagnosis': 'Fase Income Aktif',
        'recommendation': '''Kamu berada di Fase 2 - Income Aktif. Ini adalah fase di mana kamu sudah bisa menukar kemampuan dengan uang secara konsisten.

Fokus utama di fase ini:
1. Stabilkan dan tingkatkan income aktifmu (scaling)
2. Kurangi pengeluaran yang tidak perlu (efficiency)
3. Bangun surplus yang cukup untuk ditabung/diinvestasikan

Misi: Capai titik di mana income > expenses dengan margin yang signifikan.
Setelah itu, kamu siap memasuki Fase 3 untuk membangun aset dan passive income.'''
    },
    
    # FASE 3: Aset dan Passive Income
    {
        'id': 'R04',
        'module': 'module_1',
        'conditions': [
            {'fact': 'penghasilan_aktif_konsisten', 'value': 'YA'},
            {'fact': 'penghasilan_melebihi_pengeluaran', 'value': 'YA'},
            {'fact': 'sudah_investasi', 'value': 'YA'},
        ],
        'conclusion': 'Fase 3',
        'diagnosis': 'Fase Aset dan Passive Income',
        'recommendation': '''Kamu berada di Fase 3 - Aset dan Passive Income. Ini adalah fase di mana kamu sudah membangun sistem yang menghasilkan uang tanpa keterlibatan waktu aktif secara proporsional.

Fokus di fase ini:
1. Terus growth investasimu dengan disiplin
2. Diversifikasi aset (jangan hanya satu jenis investasi)
3. Monitor performa investasi dan rebalance bila perlu
4. Arahkan passive income untuk terus menambah investasi

Tujuan akhir: Passive income ≥ living expenses = Financial Freedom

Perjalananmu dari Fase 1 ke Fase 3 baru saja mencapai tahap yang paling bermakna.'''
    },
]

# ============================================================================
# MODULE 2: RULES UNTUK DIAGNOSIS KESIAPAN INCOME
# ============================================================================

RULES_MODULE_2 = [
    # Jebakan: Belajar tanpa Output
    {
        'id': 'R05',
        'module': 'module_2',
        'conditions': [
            {'fact': 'bisa_hasilkan_output_nyata', 'value': 'TIDAK'},
        ],
        'conclusion': 'Jebakan: Belajar Tanpa Output',
        'diagnosis': 'Masalah Kedalaman Skill',
        'recommendation': '''DIAGNOSIS: Jebakan Belajar Tanpa Output

Ini adalah jebakan paling umum di Fase 1. Kamu mungkin sudah belajar banyak tapi belum pernah mencoba menghasilkan output nyata yang bisa ditunjukkan kepada orang lain.

MASALAH:
- Pembelajaran tanpa output adalah Tashawwur tanpa Tashdiq
- Tidak ada verifikasi bahwa pembelajaran benar-benar menghasilkan sesuatu
- Rasa "belum siap" terus berkelanjutan tanpa henti

REKOMENDASI KONKRET:
1. Tentukan 1 skill yang paling penting untuk dikuasai
2. Set deadline realistis: minggu ini hasilkan 1 output nyata
3. Output bisa berupa:
   - Tutorial yang kamu buat
   - Project kecil yang selesai
   - Dokumentasi dari proses belajar
   - Portofolio sederhana
4. Tunjukkan output ini ke minimal 1 orang di jaringanmu untuk feedback

Target minggu ini: 1 output nyata. Mulai sekarang, jangan menunda.'''
    },
    
    # Masalah: Tidak Punya Bukti (Portofolio)
    {
        'id': 'R06',
        'module': 'module_2',
        'conditions': [
            {'fact': 'bisa_hasilkan_output_nyata', 'value': 'YA'},
            {'fact': 'punya_portofolio', 'value': 'TIDAK'},
        ],
        'conclusion': 'Masalah Bukti',
        'diagnosis': 'Masalah Portofolio/Track Record',
        'recommendation': '''DIAGNOSIS: Masalah Bukti (Tidak Punya Portofolio)

Situasi: Kamu sudah bisa membuat output berkualitas, tapi orang lain tidak tahu karena tidak ada bukti tertulis/terdokumentasi.

MASALAH:
- Orang tidak membayar untuk "potensi" - mereka membayar untuk bukti
- Tanpa portofolio, prospek client atau employer tidak yakin pada kemampuanmu
- Setiap kali ada kesempatan, kamu harus mulai dari nol membuktikan diri

REKOMENDASI KONKRET:
1. Audit output yang sudah pernah kamu hasilkan (mungkin untuk diri sendiri, untuk teman, dll)
2. Dokumentasikan semuanya dalam 1 tempat (bisa web personal, GitHub, Google Drive, dll)
3. Untuk setiap item di portofolio, tulis:
   - Apa masalah yang diselesaikan
   - Bagaimana cara kamu menyelesaikannya
   - Hasil/outcome yang dicapai
4. Buatnya terlihat profesional (clean, rapi, mudah dimengerti)

Target minggu ini: Portofolio pertama dengan minimal 3-5 item sudah terdokumentasi dengan baik.'''
    },
    
    # Masalah: Visibilitas
    {
        'id': 'R07',
        'module': 'module_2',
        'conditions': [
            {'fact': 'bisa_hasilkan_output_nyata', 'value': 'YA'},
            {'fact': 'punya_portofolio', 'value': 'YA'},
            {'fact': 'jaringan_tahu_skill', 'value': 'TIDAK'},
        ],
        'conclusion': 'Masalah Visibilitas',
        'diagnosis': 'Skill Tidak Terlihat di Jaringan',
        'recommendation': '''DIAGNOSIS: Masalah Visibilitas

Situasi: Kamu bisa output berkualitas, punya bukti, tapi orang di jaringanmu tidak tahu bahwa kamu punya skill ini.

MASALAH:
- Kapabilitas yang tidak diketahui tidak menghasilkan peluang
- Orang di jaringan tidak bisa merekomendasikan karena tidak tahu kemampuanmu
- Kesempatan lewat begitu saja karena orang yang tepat tidak aware

REKOMENDASI KONKRET:
1. Identifikasi 3-5 orang di jaringan yang potensial bisa manfaat dari skill kamu
2. Hubungi mereka (bukan hard sell, tapi sharing):
   - "Halo, aku sedang develop kemampuan di bidang X. Aku punya portofolio yang menunjukkan hasil kerja aku. Kalau kamu ada project yang butuh ini, happy untuk diskusi."
3. Share portofolio atau sample work kamu (bukan meminta uang, tapi menunjukkan kemampuan)
4. Minta feedback atau saran mereka

Ini bukan "jualan" - ini adalah "visibility building". Orang hanya bisa merekomendasikan atau hire kalau tahu kamu bisa.

Target minggu ini: 3 percakapan dengan orang yang tepat untuk showcase skill kamu.'''
    },
    
    # Masalah: Relevansi
    {
        'id': 'R08',
        'module': 'module_2',
        'conditions': [
            {'fact': 'bisa_hasilkan_output_nyata', 'value': 'YA'},
            {'fact': 'punya_portofolio', 'value': 'YA'},
            {'fact': 'jaringan_tahu_skill', 'value': 'YA'},
            {'fact': 'skill_relevan_pasar', 'value': 'TIDAK'},
        ],
        'conclusion': 'Masalah Relevansi',
        'diagnosis': 'Skill Tidak Sesuai Kebutuhan Pasar',
        'recommendation': '''DIAGNOSIS: Masalah Relevansi

Situasi: Kamu punya output berkualitas, ada bukti, orang tahu tentang skill kamu. Tapi tidak ada orang yang mau membayar karena skill ini tidak sesuai dengan masalah yang mereka mau bayar.

MASALAH:
- Skill yang dibangun tidak ada permintaan pasar
- Waktu dan energi diinvestasikan untuk hal yang tidak marketable
- Income tidak mengalir meski sudah berusaha keras

REKOMENDASI KONKRET - AUDIT RELEVANSI:
1. Analisis pasar: Siapa yang mau bayar untuk skill ini? Berapa budget mereka? Seberapa sering mereka butuh?
2. Tanyakan ke orang di jaringan: "Menurut kamu, skill ini ada pasar tidak?"
3. Cek job boards, freelance platform untuk melihat demand skill ini

Jika demand ternyata kecil, pertimbangkan:
- PIVOT: Ambil skill yang sudah ada + pivot ke area yang lebih marketable
  Contoh: Desainer yang kemudian fokus design untuk e-commerce (lebih banyak demand)
  
- EXPAND: Tambah skill komplementer yang membuat value proposition lebih attractive
  Contoh: Programmer + tambah skill komunikasi = bisa jadi tech lead (lebih valuable)

- REPOSITION: Temukan angle berbeda untuk positioning skill yang sama
  Contoh: Writer bukan hanya menulis artikel, tapi "jurnalis data untuk startup"

Target minggu ini: Audit selesai. Keputusan dibuat: lanjut skill ini / pivot / expand.'''
    },
    
    # Semua Malzum Terpenuhi - Siap Income
    {
        'id': 'R09',
        'module': 'module_2',
        'conditions': [
            {'fact': 'bisa_hasilkan_output_nyata', 'value': 'YA'},
            {'fact': 'punya_portofolio', 'value': 'YA'},
            {'fact': 'jaringan_tahu_skill', 'value': 'YA'},
            {'fact': 'skill_relevan_pasar', 'value': 'YA'},
        ],
        'conclusion': 'Siap Menghasilkan Income',
        'diagnosis': 'Semua Malzum Terpenuhi',
        'recommendation': '''DIAGNOSIS: Siap Menghasilkan Income (Semua Malzum Terpenuhi)

Situasi: Kamu memiliki:
✓ Kedalaman: Bisa output berkualitas
✓ Bukti: Portofolio yang solid
✓ Visibilitas: Orang di jaringan tahu skill kamu  
✓ Relevansi: Ada orang yang mau bayar

KESIMPULAN: Tidak ada alasan menunggu lagi. Langsung tawarkan jasamu.

REKOMENDASI KONKRET - ACTION PLAN:
1. Tentukan pricing/rate yang reasonable untuk skill level kamu
   - Research: Cek rate di freelance platform, tanya ke rekan di bidang yang sama
   - Jangan underpricing, tapi juga realistis dengan skill level

2. Siapkan penawaran yang menarik:
   - "Aku bisa [hasil spesifik] untuk [masalah klien] dalam [timeframe]"
   - Jangan: "Aku punya skill X dan terima project"
   - Buat: "Untuk klien e-commerce yang kesulitan conversion rate, aku bisa audit dan optimize UI berdasarkan A/B testing. Rata-rata hasilnya peningkatan 15-20%."

3. Target 3-5 orang minggu ini:
   - Hubungi dengan proposal yang personal
   - Bukan mass message - personal approach
   - Tunjukkan bahwa kamu mengerti masalah mereka

4. Negosiasi dan close deal

Target minggu ini: Minimal 1 project/deal sudah tercapai atau dalam proses negosiasi.

Ingat: Rp pertama sudah sangat dekat. Jangan tunda lagi. Mulai tawarkan HARI INI.'''
    },
]

# Combine all rules
RULES = RULES_MODULE_1 + RULES_MODULE_2

# Combine all questions
QUESTIONS = QUESTIONS_MODULE_1 + QUESTIONS_MODULE_2

# Helper functions
def get_rule_by_id(rule_id: str):
    """Get rule by ID"""
    for rule in RULES:
        if rule['id'] == rule_id:
            return rule
    return None

def get_question_by_id(question_id: str):
    """Get question by ID"""
    for question in QUESTIONS:
        if question['id'] == question_id:
            return question
    return None

def get_rules_by_module(module: str):
    """Get all rules for a module"""
    return [r for r in RULES if r['module'] == module]

def get_questions_by_module(module: str):
    """Get all questions for a module, sorted by order"""
    questions = [q for q in QUESTIONS if q['module'] == module]
    return sorted(questions, key=lambda x: x['order'])
