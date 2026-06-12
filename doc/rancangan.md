# LAPORAN PERANCANGAN SISTEM PAKAR
## SIPEKAR — Sistem Pakar Perencanaan Karir Mahasiswa
### Berbasis Model Expert System Development Life Cycle (Durkin)

---

**Mata Kuliah:** Sistem Pakar  
**Institusi:** Sekolah Tinggi Teknologi Cipasung  
**Tugas:** Tugas 2  

| Nama | NIM |
|------|-----|
| [Nama Anggota 1] | [NIM] |
| [Nama Anggota 2] | [NIM] |
| [Nama Anggota 3] | [NIM] |
| [Nama Anggota 4] | [NIM] |
| [Nama Anggota 5] | [NIM] |

---

## SOAL

Buatlah rancangan sebuah sistem pakar menggunakan model Expert System Development Life Cycle milik Durkin. Rancangan sistem pakar harus mencakup 6 tahapan sebagai berikut: Penilaian, Akuisisi Pengetahuan, Desain, Pengujian, Dokumentasi, dan Pemeliharaan.

---

## TAHAP 1 — PENILAIAN (Assessment)

### 1.1 Masalah dan Justifikasi Masalah

#### Latar Belakang Masalah

Mahasiswa, khususnya yang berada di tahun pertama hingga akhir masa studi, kerap menghadapi kebingungan dalam merencanakan karir setelah lulus. Berdasarkan data BPS tahun 2023, tingkat pengangguran terbuka lulusan diploma dan sarjana masih berada di angka yang signifikan. Salah satu penyebab utamanya bukan sekadar kurangnya lapangan kerja, melainkan **ketidaksiapan individu dalam memahami fase perkembangan karir mereka sendiri** dan **kesalahan urutan dalam membangun kapabilitas**.

Permasalahan spesifik yang sering terjadi:

1. **Mahasiswa melewati urutan fase karir yang tidak tepat** — misalnya langsung berpikir tentang investasi dan passive income sebelum memiliki kapabilitas yang menghasilkan income aktif.
2. **Mahasiswa tidak bisa mendiagnosis sendiri penyebab mengapa mereka belum menghasilkan income** — apakah karena kurang kedalaman skill, tidak punya portofolio, tidak terlihat di jaringan, atau skill tidak relevan dengan pasar.
3. **Minimnya akses ke konselor karir yang kompeten** — tidak semua perguruan tinggi memiliki career center yang memadai, dan konsultasi dengan career coach profesional membutuhkan biaya yang tidak sedikit.

#### Justifikasi Penggunaan Sistem Pakar

Sistem pakar dipilih sebagai solusi karena:

- Pengetahuan dalam perencanaan karir bersifat **terstruktur dan dapat direpresentasikan dalam bentuk aturan (rule)** yang logis.
- Proses konsultasi karir mengikuti **pola IF-THEN** yang dapat diformalisasi: jika kondisi seseorang memenuhi kriteria tertentu, maka rekomendasi yang diberikan dapat ditentukan secara sistematis.
- Sistem pakar dapat **menggantikan peran konselor karir** untuk konsultasi tahap awal, kapanpun dan dimanapun, tanpa biaya tambahan.
- Domain masalah **cukup terbatas dan terdefinisi dengan baik** sehingga memenuhi syarat kelayakan pembangunan sistem pakar.

---

### 1.2 Tujuan Perancangan Sistem

1. Membangun sistem pakar yang mampu **mendiagnosis fase perkembangan karir** mahasiswa (Fase 1: Kapabilitas, Fase 2: Income Aktif, Fase 3: Aset & Passive Income).
2. Membangun sistem pakar yang mampu **mendiagnosis kesiapan mahasiswa dalam menghasilkan income pertama** berdasarkan empat indikator: Kedalaman, Bukti, Visibilitas, dan Relevansi.
3. Memberikan **rekomendasi aksi yang spesifik dan terukur** sesuai kondisi pengguna, bukan sekadar saran umum.
4. Menyediakan **alternatif konsultasi karir berbasis teknologi** yang dapat diakses oleh seluruh mahasiswa tanpa biaya.

---

### 1.3 Resource yang Dibutuhkan

#### Hardware

| Komponen | Spesifikasi Minimum | Keterangan |
|----------|-------------------|------------|
| Komputer/Laptop | RAM 4 GB, Processor Intel Core i3 | Untuk pengembangan sistem |
| Server / Hosting | RAM 1 GB, Storage 10 GB | Untuk deployment aplikasi web |
| Smartphone | Android 8.0 / iOS 12 ke atas | Untuk pengujian antarmuka pengguna |
| Koneksi Internet | Minimum 10 Mbps | Untuk akses sistem berbasis web |

#### Software

| Software | Fungsi |
|----------|--------|
| Python 3.10+ | Bahasa pemrograman utama backend |
| Flask / Django | Framework web Python |
| HTML, CSS, JavaScript | Antarmuka pengguna (frontend) |
| MySQL / SQLite | Basis data penyimpanan knowledge base dan log konsultasi |
| Visual Studio Code | Code editor |
| draw.io / Lucidchart | Pembuatan diagram (Use Case, Flowchart) |
| Git & GitHub | Version control dan kolaborasi tim |

#### Brainware (Orang)

| Peran | Jumlah | Tanggung Jawab |
|-------|--------|----------------|
| System Analyst | 1 orang | Analisis kebutuhan, perancangan arsitektur |
| Knowledge Engineer | 1 orang | Akuisisi dan formalisasi pengetahuan dari pakar |
| Programmer | 1–2 orang | Implementasi sistem (frontend & backend) |
| Domain Expert (Pakar) | 1–2 orang | Konselor karir / psikolog industri sebagai sumber pengetahuan |
| Tester / QA | 1 orang | Pengujian sistem dan validasi hasil |

---

## TAHAP 2 — AKUISISI PENGETAHUAN (Knowledge Acquisition)

### 2.1 Kebutuhan Pengetahuan

Untuk membangun knowledge base SIPEKAR, dibutuhkan pengetahuan dalam area berikut:

1. **Pengetahuan tentang Fase Perkembangan Karir**
   - Kriteria seseorang berada di Fase 1 (Kapabilitas), Fase 2 (Income Aktif), atau Fase 3 (Aset)
   - Urutan fase yang benar dan konsekuensi jika urutan dilanggar

2. **Pengetahuan tentang Indikator Kesiapan Income Pertama**
   - Definisi operasional Kedalaman skill (bisa menghasilkan output nyata)
   - Definisi operasional Bukti (portofolio / track record)
   - Definisi operasional Visibilitas (diketahui oleh jaringan yang tepat)
   - Definisi operasional Relevansi (skill selaras dengan kebutuhan pasar)

3. **Pengetahuan tentang Jebakan Umum dalam Perencanaan Karir**
   - Pola belajar tanpa output (paralysis analysis)
   - Pola penyebaran ke terlalu banyak arah (overgeneralisasi)
   - Pola premis tersembunyi yang tidak diverifikasi

4. **Pengetahuan tentang Rekomendasi Aksi**
   - Aksi konkret yang sesuai untuk setiap kombinasi kondisi
   - Prioritas tindakan berdasarkan kondisi paling mendesak

---

### 2.2 Sumber Pengetahuan

| No | Sumber | Jenis | Keterangan |
|----|--------|-------|------------|
| 1 | Konselor Karir / Career Coach profesional | Pakar manusia | Wawancara mendalam tentang pola masalah karir mahasiswa |
| 2 | Psikolog Industri dan Organisasi | Pakar manusia | Pengetahuan tentang kesiapan kerja dan pengembangan diri |
| 3 | Dokumen "Mantiq untuk Clarity Pribadi" | Literatur tertulis | Kerangka berpikir tiga fase karir dan empat malzum kesiapan income |
| 4 | Buku "What Color Is Your Parachute?" (Richard Bolles) | Literatur | Panduan klasik identifikasi karir berbasis kapabilitas |
| 5 | Jurnal ilmiah career development & vocational psychology | Literatur akademik | Landasan teori pengembangan karir berbasis bukti |
| 6 | Data BPS tentang ketenagakerjaan lulusan perguruan tinggi | Data statistik | Konteks dan justifikasi masalah |
| 7 | Survei mahasiswa (pengguna potensial) | Data primer | Validasi bahwa masalah benar-benar ada dan relevan |

---

### 2.3 Cara Mendapatkan Pengetahuan

#### A. Wawancara (Interview)
Teknik utama untuk menggali pengetahuan dari pakar manusia.

**Prosedur:**
1. Menyiapkan daftar pertanyaan terstruktur sebelum wawancara
2. Melakukan wawancara dengan konselor karir (target: 2 sesi, masing-masing 60–90 menit)
3. Merekam dan mentranskrip hasil wawancara
4. Mengekstrak pola dan rule dari transkrip
5. Melakukan validasi ulang rule yang telah diekstrak kepada pakar

**Contoh pertanyaan wawancara:**
- "Apa tanda-tanda yang paling umum Anda lihat ketika mahasiswa salah mendiagnosis fase karir mereka?"
- "Faktor apa yang paling sering menjadi penyebab seseorang belum bisa menghasilkan income meskipun sudah belajar lama?"
- "Bagaimana Anda membedakan seseorang yang belum siap karena masalah skill vs masalah kepercayaan diri?"

#### B. Studi Literatur
Mengkaji buku, jurnal, dan dokumen referensi untuk mendapatkan kerangka teori dan melengkapi pengetahuan pakar.

#### C. Kuesioner / Survei Pengguna
Menyebarkan kuesioner kepada mahasiswa untuk memahami jenis pertanyaan karir yang paling sering muncul dan memvalidasi relevansi sistem.

#### D. Observasi
Mengamati proses konsultasi karir nyata (jika memungkinkan) untuk memahami alur pertanyaan yang diajukan konselor dan bagaimana kesimpulan dibentuk.

---

### 2.4 Representasi Pengetahuan

Pengetahuan direpresentasikan dalam bentuk **Production Rules (Aturan Produksi)**:

```
Format: IF [kondisi] THEN [kesimpulan / aksi]

Contoh Rule:
R01: IF penghasilan_aktif_konsisten = TIDAK
     AND skill_pernah_dibayar = TIDAK
     THEN fase = "Fase 1 — Kapabilitas"

R02: IF fase = "Fase 1"
     AND bisa_hasilkan_output_nyata = TIDAK
     THEN diagnosis = "Jebakan: Belajar tanpa Output"
          rekomendasi = "Buat 1 output nyata dari skill yang dipelajari minggu ini"

R03: IF fase = "Fase 1"
     AND bisa_hasilkan_output_nyata = YA
     AND punya_portofolio = TIDAK
     THEN diagnosis = "Masalah Bukti"
          rekomendasi = "Dokumentasikan output yang sudah ada sebagai portofolio"

R04: IF fase = "Fase 1"
     AND bisa_hasilkan_output_nyata = YA
     AND punya_portofolio = YA
     AND jaringan_tahu_skill = TIDAK
     THEN diagnosis = "Masalah Visibilitas"
          rekomendasi = "Tawarkan skill ke 3 orang di jaringan terdekat minggu ini"

R05: IF fase = "Fase 1"
     AND bisa_hasilkan_output_nyata = YA
     AND punya_portofolio = YA
     AND jaringan_tahu_skill = YA
     AND skill_relevan_pasar = TIDAK
     THEN diagnosis = "Masalah Relevansi"
          rekomendasi = "Audit ulang skill — pertimbangkan pivot ke area yang lebih marketable"

R06: IF fase = "Fase 1"
     AND bisa_hasilkan_output_nyata = YA
     AND punya_portofolio = YA
     AND jaringan_tahu_skill = YA
     AND skill_relevan_pasar = YA
     THEN diagnosis = "Semua Malzum Terpenuhi"
          rekomendasi = "Tidak ada alasan menunggu. Tawarkan jasamu hari ini."
```

---

## TAHAP 3 — DESAIN (Design)

### 3.1 Arsitektur Sistem

SIPEKAR menggunakan arsitektur sistem pakar berbasis web dengan komponen sebagai berikut:

```
┌─────────────────────────────────────────────────────┐
│                   USER INTERFACE                    │
│         (Browser Web — HTML/CSS/JavaScript)         │
└────────────────────┬────────────────────────────────┘
                     │ HTTP Request/Response
┌────────────────────▼────────────────────────────────┐
│                INFERENCE ENGINE                     │
│           (Python — Flask Backend)                  │
│  • Forward Chaining Rule Processor                  │
│  • Session Manager                                  │
│  • Explanation Generator                            │
└──────────┬──────────────────────┬───────────────────┘
           │                      │
┌──────────▼──────────┐  ┌────────▼───────────────────┐
│   KNOWLEDGE BASE    │  │       DATABASE             │
│  (Rule Storage)     │  │  (MySQL / SQLite)          │
│  • Rule IF-THEN     │  │  • Log Konsultasi          │
│  • Fakta Sistem     │  │  • Hasil Diagnosis         │
│  • Bobot Kondisi    │  │  • Data Pengguna           │
└─────────────────────┘  └────────────────────────────┘
```

**Komponen Utama:**

| Komponen | Fungsi |
|----------|--------|
| User Interface | Menampilkan pertanyaan, menerima jawaban, menampilkan hasil diagnosis dan rekomendasi |
| Inference Engine | Memproses fakta dari pengguna dan mencocokkannya dengan rule di knowledge base |
| Knowledge Base | Menyimpan seluruh rule IF-THEN hasil akuisisi pengetahuan |
| Database | Menyimpan log sesi konsultasi dan data historis |
| Explanation Facility | Menjelaskan kepada pengguna mengapa sistem memberikan kesimpulan tertentu |

---

### 3.2 Desain Antarmuka

#### Halaman 1 — Beranda (Landing Page)
- Judul sistem: SIPEKAR
- Deskripsi singkat fungsi sistem
- Tombol "Mulai Konsultasi"
- Informasi tentang cara kerja sistem (3 langkah sederhana)

#### Halaman 2 — Form Konsultasi (Modul 1: Diagnosis Fase)
- Judul: "Tentukan Fase Karirmu"
- Pertanyaan ditampilkan satu per satu (wizard-style)
- Pilihan jawaban: Ya / Tidak / Belum Yakin
- Progress bar menunjukkan posisi pertanyaan
- Tombol "Selanjutnya" dan "Kembali"

#### Halaman 3 — Form Konsultasi (Modul 2: Diagnosis Kesiapan Income)
- Muncul hanya jika pengguna terdeteksi di Fase 1
- Pertanyaan lanjutan tentang 4 Malzum (Kedalaman, Bukti, Visibilitas, Relevansi)
- Format serupa dengan Halaman 2

#### Halaman 4 — Hasil Diagnosis dan Rekomendasi
- Menampilkan: Fase karir pengguna
- Menampilkan: Diagnosis spesifik (jika Fase 1)
- Menampilkan: Rekomendasi aksi yang konkret
- Menampilkan: Penjelasan logika (Explanation Facility) — "Sistem menyimpulkan ini karena..."
- Tombol "Konsultasi Ulang" dan "Simpan Hasil"

---

### 3.3 Metode Inferensi yang Digunakan

SIPEKAR menggunakan metode **Forward Chaining (Penalaran Maju)**.

**Alasan pemilihan Forward Chaining:**
- Sistem dimulai dari **fakta/kondisi pengguna** (data tersedia) menuju **kesimpulan** (diagnosis & rekomendasi)
- Alur ini sesuai dengan proses konsultasi nyata: konselor bertanya kondisi klien, lalu menarik kesimpulan
- Lebih intuitif untuk diimplementasikan dalam bentuk wizard pertanyaan

**Alur Forward Chaining SIPEKAR:**

```
[Fakta Awal: Jawaban Pengguna]
          ↓
[Inference Engine mencocokkan fakta dengan Rule Modul 1]
          ↓
[Kesimpulan Fase ditetapkan]
          ↓
   ┌──────┴──────┐
Fase 2/3      Fase 1
   ↓              ↓
[Rekomendasi  [Inference Engine mencocokkan
 langsung]     fakta dengan Rule Modul 2]
                  ↓
           [Diagnosis Malzum]
                  ↓
           [Rekomendasi Spesifik]
```

---

### 3.4 Teknologi dan Bahasa Pemrograman

| Layer | Teknologi | Alasan Pemilihan |
|-------|-----------|-----------------|
| Backend | Python 3.10 + Flask | Ringan, mudah dipelajari, banyak library AI/logika |
| Frontend | HTML5, CSS3, JavaScript | Universal, tidak memerlukan instalasi di sisi pengguna |
| Database | SQLite (development) / MySQL (production) | SQLite gratis dan tidak perlu konfigurasi server terpisah |
| Styling | Bootstrap 5 | Responsif, tampilan profesional dengan cepat |
| Version Control | Git + GitHub | Kolaborasi tim |
| Deployment | Heroku / Railway (free tier) | Mudah di-deploy untuk demo dan pengujian |

---

## TAHAP 4 — PENGUJIAN (Testing)

### 4.1 Tipe Pengujian

| Tipe Pengujian | Tujuan |
|----------------|--------|
| **Black Box Testing** | Menguji apakah output sistem sesuai dengan input yang diberikan, tanpa melihat kode internal |
| **White Box Testing** | Menguji alur logika rule di dalam inference engine |
| **Validasi Pakar (Expert Validation)** | Menguji apakah diagnosis dan rekomendasi sistem sesuai dengan penilaian konselor karir sungguhan |
| **User Acceptance Testing (UAT)** | Menguji apakah sistem mudah digunakan dan dipahami oleh pengguna target (mahasiswa) |

---

### 4.2 Rencana Skenario Pengujian

#### Skenario 1 — Pengguna Fase 1, Masalah Kedalaman

| Elemen | Detail |
|--------|--------|
| Input | Penghasilan konsisten: Tidak, Skill pernah dibayar: Tidak, Bisa hasilkan output: Tidak |
| Output yang Diharapkan | Fase: 1, Diagnosis: Jebakan Belajar tanpa Output, Rekomendasi: Buat 1 output nyata minggu ini |
| Status | [ ] Lulus / [ ] Gagal |

#### Skenario 2 — Pengguna Fase 1, Masalah Bukti

| Elemen | Detail |
|--------|--------|
| Input | Fase 1 terkonfirmasi, Bisa hasilkan output: Ya, Punya portofolio: Tidak |
| Output yang Diharapkan | Diagnosis: Masalah Bukti, Rekomendasi: Dokumentasikan output sebagai portofolio |
| Status | [ ] Lulus / [ ] Gagal |

#### Skenario 3 — Pengguna Fase 1, Masalah Visibilitas

| Elemen | Detail |
|--------|--------|
| Input | Fase 1, Output: Ya, Portofolio: Ya, Jaringan tahu skill: Tidak |
| Output yang Diharapkan | Diagnosis: Masalah Visibilitas, Rekomendasi: Tawarkan skill ke 3 orang minggu ini |
| Status | [ ] Lulus / [ ] Gagal |

#### Skenario 4 — Pengguna Fase 1, Masalah Relevansi

| Elemen | Detail |
|--------|--------|
| Input | Fase 1, Output: Ya, Portofolio: Ya, Jaringan: Ya, Relevan pasar: Tidak |
| Output yang Diharapkan | Diagnosis: Masalah Relevansi, Rekomendasi: Audit dan pertimbangkan pivot skill |
| Status | [ ] Lulus / [ ] Gagal |

#### Skenario 5 — Pengguna Fase 1, Semua Malzum Terpenuhi

| Elemen | Detail |
|--------|--------|
| Input | Fase 1, Output: Ya, Portofolio: Ya, Jaringan: Ya, Relevan: Ya |
| Output yang Diharapkan | Diagnosis: Siap, Rekomendasi: Tawarkan jasamu hari ini |
| Status | [ ] Lulus / [ ] Gagal |

#### Skenario 6 — Pengguna Fase 2

| Elemen | Detail |
|--------|--------|
| Input | Penghasilan konsisten: Ya, Melebihi pengeluaran: Belum, Investasi: Belum |
| Output yang Diharapkan | Fase: 2, Rekomendasi: Fokus scaling income aktif |
| Status | [ ] Lulus / [ ] Gagal |

#### Skenario 7 — Pengguna Fase 3

| Elemen | Detail |
|--------|--------|
| Input | Penghasilan konsisten: Ya, Melebihi pengeluaran: Ya, Mulai investasi: Ya |
| Output yang Diharapkan | Fase: 3, Rekomendasi: Strategi aset dan passive income |
| Status | [ ] Lulus / [ ] Gagal |

#### Skenario 8 — Input Tidak Konsisten (Edge Case)

| Elemen | Detail |
|--------|--------|
| Input | Jawaban ambigu atau kontradiktif |
| Output yang Diharapkan | Sistem meminta klarifikasi atau memberikan hasil dengan catatan ketidakpastian |
| Status | [ ] Lulus / [ ] Gagal |

---

## TAHAP 5 — DOKUMENTASI (Documentation)

### 5.1 Diagram Kegunaan Sistem (Use Case Diagram)

```
                        ┌─────────────────────────────────┐
                        │           SIPEKAR               │
                        │                                 │
          ┌─────┐       │  ┌─────────────────────────┐   │
          │     │       │  │  Memulai Konsultasi     │   │
          │Maha-│──────►│  └─────────────────────────┘   │
          │siswa│       │                                 │
          │     │       │  ┌─────────────────────────┐   │
          └──┬──┘       │  │  Menjawab Pertanyaan    │   │
             │          │  │  Sistem                 │   │
             │─────────►│  └─────────────────────────┘   │
             │          │                                 │
             │          │  ┌─────────────────────────┐   │
             │─────────►│  │  Melihat Hasil          │   │
             │          │  │  Diagnosis              │   │
             │          │  └─────────────────────────┘   │
             │          │                                 │
             │          │  ┌─────────────────────────┐   │
             │─────────►│  │  Melihat Rekomendasi    │   │
             │          │  └─────────────────────────┘   │
             │          │                                 │
             │          │  ┌─────────────────────────┐   │
             │─────────►│  │  Melihat Penjelasan     │   │
                        │  │  (Explanation Facility) │   │
          ┌─────┐       │  └─────────────────────────┘   │
          │Admin│       │                                 │
          └──┬──┘       │  ┌─────────────────────────┐   │
             │─────────►│  │  Mengelola Knowledge    │   │
             │          │  │  Base (Rule)            │   │
             │─────────►│  └─────────────────────────┘   │
                        │  ┌─────────────────────────┐   │
                        │  │  Melihat Log Konsultasi │   │
                        │  └─────────────────────────┘   │
                        └─────────────────────────────────┘
```

**Aktor:**
- **Mahasiswa** — pengguna utama yang melakukan konsultasi
- **Admin** — pengelola sistem yang memperbarui knowledge base

**Use Case Mahasiswa:**
1. Memulai Konsultasi
2. Menjawab Pertanyaan Sistem
3. Melihat Hasil Diagnosis
4. Melihat Rekomendasi Aksi
5. Melihat Penjelasan Logika (Explanation Facility)

**Use Case Admin:**
1. Mengelola Knowledge Base (tambah/ubah/hapus rule)
2. Melihat Log Konsultasi

---

### 5.2 Diagram Pengoperasian Sistem (Flowchart)

```
         [MULAI]
            │
            ▼
    [Pengguna membuka SIPEKAR]
            │
            ▼
    [Tampilkan Halaman Beranda]
            │
            ▼
    [Pengguna klik "Mulai Konsultasi"]
            │
            ▼
    ┌───────────────────────────────┐
    │     MODUL 1: DIAGNOSIS FASE  │
    │                               │
    │ P1: Punya penghasilan aktif   │
    │     yang konsisten?           │
    │ P2: Skill pernah dibayar      │
    │     orang lain?               │
    │ P3: Punya portofolio/bukti?   │
    │ P4: Penghasilan > pengeluaran?│
    │ P5: Sudah mulai investasi?    │
    └──────────────┬────────────────┘
                   │
                   ▼
         [Inference Engine — Modul 1]
                   │
       ┌───────────┼───────────┐
       ▼           ▼           ▼
    [Fase 1]    [Fase 2]    [Fase 3]
       │           │           │
       ▼           ▼           ▼
  [Lanjut ke   [Tampilkan  [Tampilkan
   Modul 2]    Rekomendasi  Rekomendasi
               Fase 2]      Fase 3]
       │
       ▼
  ┌───────────────────────────────┐
  │  MODUL 2: DIAGNOSIS KESIAPAN │
  │           INCOME             │
  │                               │
  │ Q1: Bisa hasilkan output?    │
  │ Q2: Punya portofolio?        │
  │ Q3: Jaringan tahu skill?     │
  │ Q4: Skill relevan pasar?     │
  └──────────────┬────────────────┘
                 │
                 ▼
       [Inference Engine — Modul 2]
                 │
    ┌────────────┼────────────────────────┐
    ▼            ▼            ▼           ▼
[Masalah    [Masalah    [Masalah    [Semua Malzum
Kedalaman]  Bukti]      Visibilitas/ Terpenuhi]
                        Relevansi]
    │            │            │           │
    └────────────┴────────────┴───────────┘
                             │
                             ▼
              [Tampilkan Hasil Diagnosis]
                             │
                             ▼
               [Tampilkan Rekomendasi Aksi]
                             │
                             ▼
            [Tampilkan Penjelasan Logika]
                             │
                             ▼
         [Pengguna memilih: Konsultasi Ulang?]
                             │
               ┌─────────────┴──────────┐
              [Ya]                    [Tidak]
               │                        │
               ▼                        ▼
         [Kembali ke                 [SELESAI]
          Halaman Awal]
```

---

### 5.3 SOP (Standard Operating Procedure)

#### SOP Penggunaan SIPEKAR oleh Mahasiswa

1. Buka aplikasi SIPEKAR melalui browser web.
2. Baca deskripsi singkat sistem di halaman beranda.
3. Klik tombol **"Mulai Konsultasi"**.
4. Jawab setiap pertanyaan yang muncul dengan jujur sesuai kondisi aktual — bukan kondisi yang diharapkan.
5. Klik **"Selanjutnya"** untuk melanjutkan ke pertanyaan berikutnya.
6. Baca hasil diagnosis yang ditampilkan sistem.
7. Baca rekomendasi aksi yang diberikan dan catat langkah konkret yang perlu dilakukan.
8. Klik **"Lihat Penjelasan"** jika ingin memahami alasan di balik diagnosis.
9. Jika ingin mengulang konsultasi, klik **"Konsultasi Ulang"**.

#### SOP Pembaruan Knowledge Base oleh Admin

1. Login ke panel admin SIPEKAR.
2. Pilih menu **"Kelola Knowledge Base"**.
3. Untuk menambah rule baru: klik **"Tambah Rule"**, isi kondisi IF dan kesimpulan THEN, simpan.
4. Untuk mengubah rule: pilih rule yang ingin diubah, klik **"Edit"**, lakukan perubahan, simpan.
5. Untuk menghapus rule: pilih rule, klik **"Hapus"**, konfirmasi penghapusan.
6. Setelah pembaruan, lakukan pengujian minimal dengan skenario yang terdampak sebelum dipublikasikan.

---

## TAHAP 6 — PEMELIHARAAN (Maintenance)

### 6.1 Strategi Pemeliharaan

#### A. Pemeliharaan Korektif
Menangani error atau bug yang ditemukan setelah sistem berjalan.

- Menyediakan sistem pelaporan bug bagi pengguna (tombol "Laporkan Masalah")
- Menetapkan waktu respons maksimal 3×24 jam untuk bug kritis
- Melakukan review log sistem secara berkala (mingguan) untuk mendeteksi anomali

#### B. Pemeliharaan Adaptif
Menyesuaikan sistem dengan perubahan konteks dan lingkungan.

- Meninjau relevansi rule secara berkala (setiap 6 bulan) seiring perubahan kondisi pasar kerja
- Menyesuaikan antarmuka jika terdapat pembaruan browser atau perangkat yang digunakan pengguna
- Memperbarui teknologi/library yang digunakan jika sudah tidak didukung

#### C. Pemeliharaan Perfektif
Meningkatkan performa dan kapabilitas sistem berdasarkan umpan balik.

- Menganalisis log konsultasi untuk menemukan pola pertanyaan yang sering membingungkan pengguna
- Memperbaiki wording pertanyaan agar lebih mudah dipahami
- Menambahkan fitur baru berdasarkan kebutuhan pengguna (misalnya: rekomendasi sumber belajar spesifik per skill)

---

### 6.2 Strategi Pembaruan Knowledge Base

#### Pembaruan Periodik (Setiap 6 Bulan)
- Melakukan sesi wawancara ulang dengan pakar domain
- Meninjau literatur dan penelitian terbaru tentang pengembangan karir
- Mengevaluasi apakah rule yang ada masih menghasilkan rekomendasi yang valid

#### Pembaruan Berbasis Umpan Balik Pengguna
- Menyediakan fitur rating hasil konsultasi ("Apakah diagnosis ini akurat?")
- Jika akurasi di bawah 80% untuk skenario tertentu, lakukan review rule yang terkait
- Mengumpulkan komentar pengguna sebagai bahan evaluasi kualitatif

#### Pembaruan Berbasis Validasi Pakar
- Setiap rule baru harus divalidasi oleh minimal 1 pakar domain sebelum dipublikasikan
- Menyimpan versioning knowledge base agar bisa rollback jika pembaruan menurunkan akurasi

#### Roadmap Pengembangan Jangka Panjang

| Fase | Waktu | Pengembangan |
|------|-------|-------------|
| v1.0 | Bulan 1–3 | Sistem dasar: Modul 1 + Modul 2, Forward Chaining |
| v1.5 | Bulan 4–6 | Tambah Explanation Facility yang lebih detail |
| v2.0 | Bulan 7–12 | Tambah rekomendasi sumber belajar spesifik per area skill |
| v3.0 | Tahun 2 | Integrasi dengan data pasar kerja eksternal (job board) |

---

## DAFTAR PUSTAKA

1. Durkin, J. (1994). *Expert Systems: Design and Development*. Prentice Hall.
2. Giarratano, J. C., & Riley, G. (2005). *Expert Systems: Principles and Programming* (4th ed.). Thomson Course Technology.
3. Bolles, R. N. (2021). *What Color Is Your Parachute?* Ten Speed Press.
4. [Nama Penulis Dokumen Mantiq]. (2024). *Mantiq untuk Clarity Pribadi: Dari Nol Menuju Financial Freedom*. [Dokumen Internal].
5. Badan Pusat Statistik. (2023). *Tingkat Pengangguran Terbuka Menurut Pendidikan Tertinggi yang Ditamatkan*. BPS Indonesia.
6. Lent, R. W., Brown, S. D., & Hackett, G. (2002). Social cognitive career theory. In D. Brown (Ed.), *Career Choice and Development* (4th ed., pp. 255–311). Jossey-Bass.

---

*Laporan ini disusun sebagai bagian dari Tugas 2 Mata Kuliah Sistem Pakar.*  
*Sekolah Tinggi Teknologi Cipasung — 2026*