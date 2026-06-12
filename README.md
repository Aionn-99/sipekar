# SIPEKAR - Sistem Pakar Perencanaan Karir Mahasiswa

Sistem pakar untuk membantu mahasiswa memahami fase perkembangan karir mereka dan mendapatkan rekomendasi aksi konkret menuju financial freedom.

## 🎯 Fitur Utama

- **Diagnosis Fase Karir**: Identifikasi fase karir Anda (Kapabilitas, Income Aktif, atau Aset & Passive Income)
- **Diagnosis Kesiapan Income**: Analisis mendalam 4 aspek: Kedalaman, Bukti, Visibilitas, dan Relevansi
- **Rekomendasi Konkret**: Dapatkan action plan spesifik yang bisa dimulai hari ini
- **Explanation Facility**: Pahami alasan di balik setiap diagnosis
- **Admin Dashboard**: Kelola knowledge base dan analisis riwayat konsultasi

## 🏗️ Arsitektur Sistem

```
Frontend (HTML/CSS/JavaScript)
           ↓
Flask Backend (Python)
           ↓
Inference Engine (Forward Chaining)
           ↓
Knowledge Base (Rules & Questions)
           ↓
Database (SQLite/MySQL)
```

## 📋 Persyaratan

- Python 3.10+
- Flask 2.3+
- SQLAlchemy 2.0+
- Modern web browser

## 🚀 Cara Menjalankan

### 1. Setup Environment

```bash
# Navigate to project directory
cd /home/afriz/projects/sipekar

# Install dependencies
pip install -r requirements.txt

# Setup environment variables (sudah ada di .env)
```

### 2. Initialize Database

```bash
python
>>> from app import create_app
>>> app = create_app()
>>> with app.app_context():
>>>     from app import db
>>>     db.create_all()
>>> exit()
```

### 3. Run Application

```bash
python app.py
```

Aplikasi akan berjalan di `http://localhost:5000`

## 📁 Struktur Folder

```
sipekar/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── models/              # Database models
│   │   └── __init__.py
│   ├── engine/              # Inference engine
│   │   └── __init__.py
│   ├── knowledge/           # Knowledge base
│   │   └── __init__.py
│   ├── routes.py            # API routes
│   ├── templates/           # HTML templates
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── consultation.html
│   │   ├── about.html
│   │   └── admin/
│   │       └── dashboard.html
│   └── static/              # CSS, JS, assets
│       ├── css/
│       │   └── style.css
│       └── js/
│           ├── main.js
│           ├── index.js
│           └── consultation.js
├── app.py                   # Entry point
├── config.py               # Configuration
├── requirements.txt        # Dependencies
├── .env                    # Environment variables
├── LICENSE
├── README.md              # This file
└── doc/
    ├── rancangan.md       # Design document (Indonesian)
    └── source.md          # Philosophy document (Indonesian)
```

## 🎓 Cara Menggunakan Sistem

### Untuk Mahasiswa (End Users)

1. Kunjungi halaman beranda
2. Klik tombol "Mulai Konsultasi"
3. Isi informasi personal (opsional)
4. Jawab pertanyaan sistem dengan jujur
5. Dapatkan diagnosis fase karir Anda
6. Jika di Fase 1, lanjut ke analisis kesiapan income
7. Terima rekomendasi aksi konkret
8. Unduh atau simpan hasil konsultasi

### Untuk Admin

1. Akses `/admin/dashboard`
2. Lihat statistik konsultasi
3. Kelola rules di knowledge base
4. Monitor feedback pengguna

## 🧠 Model Sistem Pakar

### Metode Inferensi: Forward Chaining

Sistem menggunakan penalaran maju dari **fakta → rule → kesimpulan**

```
Fakta Awal (Jawaban Pengguna)
    ↓
Cocokkan dengan Rule
    ↓
Jika kondisi terpenuhi → Fire Rule
    ↓
Kesimpulan/Diagnosis
    ↓
Rekomendasi Aksi
```

### Knowledge Base Structure

**Modul 1: Diagnosis Fase Karir**
- Rule R01-R04
- Pertanyaan P1-P4
- Output: Fase 1, 2, atau 3

**Modul 2: Diagnosis Kesiapan Income (Fase 1 only)**
- Rule R05-R09
- Pertanyaan Q1-Q4
- Output: Diagnosis spesifik (Kedalaman, Bukti, Visibilitas, Relevansi)

## 📊 Tiga Fase Karir

### Fase 1: Kapabilitas
Fokus membangun satu area keahlian yang bernilai bagi orang lain.
- Belajar dengan konsisten
- Hasilkan output nyata
- Bangun portofolio

### Fase 2: Income Aktif
Menukar kemampuan dengan uang secara konsisten.
- Stabilkan income
- Scale earnings
- Bangun surplus untuk investasi

### Fase 3: Aset & Passive Income
Membangun sistem yang menghasilkan nilai tanpa keterlibatan waktu aktif.
- Investasi konsisten
- Diversifikasi aset
- Capai passive income ≥ living expenses

## 🔧 Development

### Menambah Rule Baru

Edit file `app/knowledge/__init__.py` dan tambahkan ke list `RULES_MODULE_1` atau `RULES_MODULE_2`:

```python
{
    'id': 'R10',
    'module': 'module_1',
    'conditions': [
        {'fact': 'kondisi_1', 'value': 'NILAI'},
        {'fact': 'kondisi_2', 'value': 'NILAI'},
    ],
    'conclusion': 'Kesimpulan',
    'recommendation': 'Rekomendasi detail...'
}
```

### Menambah Pertanyaan Baru

Edit file `app/knowledge/__init__.py` dan tambahkan ke list `QUESTIONS_MODULE_1` atau `QUESTIONS_MODULE_2`:

```python
{
    'id': 'P5',
    'module': 'module_1',
    'order': 5,
    'text': 'Teks pertanyaan?',
    'help_text': 'Teks bantuan (opsional)',
    'question_type': 'yes_no',
    'fact': 'nama_fact'
}
```

## 📚 Referensi

- Durkin, J. (1994). Expert Systems: Design and Development. Prentice Hall.
- Giarratano, J. C., & Riley, G. (2005). Expert Systems: Principles and Programming. Thomson Course Technology.
- Bolles, R. N. (2021). What Color Is Your Parachute? Ten Speed Press.
- Mantiq untuk Clarity Pribadi: Dari Nol Menuju Financial Freedom (Internal Document)

## 📝 Lisensi

Project ini dilisensikan di bawah LICENSE - lihat file LICENSE untuk detail.

## 👥 Kontribusi

Proyek ini dikembangkan oleh tim mahasiswa Sekolah Tinggi Teknologi Cipasung.

## 📧 Kontak

Untuk pertanyaan atau feedback, silakan hubungi tim pengembang melalui institusi.

---

**SIPEKAR © 2026**
Sistem Pakar Perencanaan Karir Mahasiswa
Berbasis Model Expert System Development Life Cycle (Durkin)