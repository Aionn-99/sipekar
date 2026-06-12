# SIPEKAR - Installation & Setup Guide

Panduan lengkap untuk menginstall dan menjalankan Sistem Pakar Perencanaan Karir (SIPEKAR).

## 📋 Prerequisites

- **Python 3.10 atau lebih tinggi**
- **pip** (Python package manager)
- **Git** (untuk clone repository, opsional)
- **Modern web browser** (Chrome, Firefox, Safari, Edge)
- **Minimal 100MB free disk space**

### Verifikasi Prerequisites

```bash
# Check Python version
python3 --version

# Check pip version
pip3 --version
```

Jika kedua perintah di atas berhasil, Anda siap untuk install SIPEKAR.

## 🚀 Quick Start (Recommended)

### 1. Download/Clone Repository

```bash
# Option 1: Clone dari Git (jika sudah ada di GitHub)
git clone https://github.com/yourusername/sipekar.git
cd sipekar

# Option 2: Extract dari ZIP
# Extract folder ke lokasi yang diinginkan
cd /path/to/sipekar
```

### 2. Run Setup Script

Untuk **Linux/macOS**:
```bash
chmod +x setup.sh
./setup.sh
```

Untuk **Windows** (gunakan Command Prompt atau PowerShell):
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### 3. Buka Browser

Navigasi ke `http://localhost:5000`

## 📦 Manual Installation

Jika setup script tidak berfungsi, ikuti langkah ini:

### 1. Create Virtual Environment

```bash
# Create venv
python3 -m venv venv

# Activate venv
# Linux/macOS:
source venv/bin/activate

# Windows:
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Output yang diharapkan:
```
Successfully installed Flask-2.3.3 Flask-SQLAlchemy-3.0.5 SQLAlchemy-2.0.21 ...
```

### 3. Initialize Database

```bash
python3
```

Kemudian di Python interpreter:
```python
from app import create_app, db

app = create_app()
with app.app_context():
    db.create_all()
    print("Database initialized successfully!")

exit()
```

### 4. Run Application

```bash
python3 app.py
```

Expected output:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

## 🔧 Troubleshooting

### Error: "python3: command not found"

**Solusi:**
- **macOS**: Install Python dari [python.org](https://www.python.org/downloads/)
- **Linux**: `sudo apt-get install python3 python3-pip`
- **Windows**: Download Python installer dari [python.org](https://www.python.org/downloads/) dan pastikan "Add Python to PATH" dicentang

### Error: "No module named 'flask'"

**Solusi:**
- Pastikan virtual environment sudah aktif
- Install requirements: `pip install -r requirements.txt`

### Error: "Address already in use"

**Solusi:**
- Port 5000 sudah digunakan aplikasi lain
- Modifikasi port di `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### Database File Tidak Terbuat

**Solusi:**
- Cek permissions folder
- Jalankan initialization manual:
```bash
python3 -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all(); print('OK')"
```

## 🧪 Verification

Setelah aplikasi berjalan, verifikasi dengan test berikut:

### 1. Test Homepage
```
GET http://localhost:5000/
Expected: Halaman beranda SIPEKAR muncul
```

### 2. Test Consultation Start
```
POST http://localhost:5000/consultation/start
Body: {"user_name": "Test User", "user_email": "test@example.com"}
Expected: {"status": "success", "session_id": "..."}
```

### 3. Test Get Question
```
GET http://localhost:5000/consultation/next-question
Expected: {"status": "success", "question": {...}}
```

## 📊 Testing Workflow

```bash
# 1. Open browser console
# Ctrl+Shift+I (Windows/Linux) atau Cmd+Option+I (macOS)

# 2. Test API calls
fetch('/consultation/start', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({user_name: 'Test', user_email: 'test@test.com'})
}).then(r => r.json()).then(d => console.log(d))

# 3. Continue consultation flow
```

## 🎯 Usage

### For End Users (Mahasiswa)

1. Akses homepage di `http://localhost:5000`
2. Klik "Mulai Konsultasi"
3. Isi nama dan email (opsional)
4. Jawab pertanyaan dengan jujur
5. Dapatkan hasil diagnosis dan rekomendasi
6. Unduh hasil jika diperlukan

### For Admin

1. Akses dashboard di `http://localhost:5000/admin/dashboard`
2. Lihat statistik konsultasi
3. Kelola knowledge base (rules)
4. Monitor user feedback

## 📁 Project Structure

```
sipekar/
├── app/
│   ├── __init__.py          # Flask factory
│   ├── models/              # Database models
│   ├── engine/              # Inference engine
│   ├── knowledge/           # Knowledge base
│   ├── routes.py            # API routes
│   ├── templates/           # HTML templates
│   └── static/              # CSS, JS
├── app.py                   # Entry point
├── config.py               # Configuration
├── requirements.txt        # Dependencies
├── .env                    # Environment variables
├── setup.sh               # Setup script
├── run.sh                 # Run script
└── doc/                   # Documentation
```

## 🔐 Security Notes

### Development

Sudah aman untuk development local:
- ✓ DEBUG mode (automatic reload)
- ✓ Secret key sudah di-set
- ✓ SQLite database (file-based)

### Production

Untuk deployment production:

1. **Turn off DEBUG mode**
```python
app.run(debug=False)
```

2. **Change SECRET_KEY**
```bash
# Generate new secret key
python3 -c "import secrets; print(secrets.token_hex(32))"
```

3. **Use proper database**
```
DATABASE_URL=mysql://user:password@host/dbname
```

4. **Setup HTTPS**
- Use Let's Encrypt atau layanan lainnya

5. **Setup proper logging**
- Implementasi error tracking
- Setup audit logs

## 📚 Additional Resources

- Flask Documentation: https://flask.palletsprojects.com/
- SQLAlchemy Documentation: https://docs.sqlalchemy.org/
- Bootstrap Documentation: https://getbootstrap.com/docs/

## ❓ FAQ

### Bagaimana cara menambah rule baru?
Lihat [DEVELOPMENT.md](DEVELOPMENT.md) atau edit `app/knowledge/__init__.py`

### Bisakah diakses dari device lain?
Ya, ubah di `app.py`:
```python
app.run(host='0.0.0.0')  # Accessible from network
```

### Bagaimana cara backup data?
```bash
# Copy database file
cp sipekar.db sipekar.db.backup
```

### Apakah ada API documentation?
Lihat `doc/API.md` (akan dibuat di fase selanjutnya)

## 📞 Support

Untuk issues atau pertanyaan:
- Check existing issues di GitHub
- Create new issue dengan detail lengkap
- Contact tim pengembang

---

**Version**: 1.0  
**Last Updated**: 2026-06-12  
**Maintained by**: SIPEKAR Development Team
