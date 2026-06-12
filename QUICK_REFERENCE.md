# SIPEKAR - Quick Reference Guide

Panduan cepat untuk menggunakan dan mengembangkan SIPEKAR.

## 🎯 Quick Start

### Run Application (Linux/macOS)
```bash
cd sipekar
./setup.sh         # First time only
./run.sh          # Run application
```

### Run Application (Windows)
```bash
cd sipekar
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## 🌐 URL Reference

| URL | Purpose |
|-----|---------|
| `http://localhost:5000/` | Homepage |
| `http://localhost:5000/consultation` | Consultation interface |
| `http://localhost:5000/admin/dashboard` | Admin dashboard |
| `http://localhost:5000/about` | About page |

## 🔌 API Endpoints

### Consultation Endpoints

**Start Consultation**
```
POST /consultation/start
Body: {user_name: string, user_email: string}
Response: {status: "success", session_id: string}
```

**Get Next Question**
```
GET /consultation/next-question
Response: {status: "success", question: {...}}
```

**Submit Answer**
```
POST /consultation/answer
Body: {question_id: string, answer: "YA"|"TIDAK"|"BELUM YAKIN"}
Response: {status: "success"}
```

**Get Module Result**
```
POST /consultation/get-result
Body: {module: "module_1"|"module_2"}
Response: {status: "success", phase: string, diagnosis: string, recommendation: string, explanation: string}
```

**Restart Consultation**
```
POST /consultation/restart
Response: {status: "success"}
```

### Admin Endpoints

**Get All Consultations**
```
GET /admin/api/consultations?page=1
Response: {status: "success", data: [...], total: number, pages: number}
```

**Get All Rules**
```
GET /admin/api/rules
Response: {status: "success", data: [...]}
```

**Update Rule**
```
PUT /admin/api/rules/<id>
Body: {condition: string, conclusion: string, is_active: boolean}
Response: {status: "success"}
```

## 📂 File Structure

```
sipekar/
├── app.py                          Entry point
├── config.py                       Configuration
├── requirements.txt                Dependencies
├── .env                           Environment variables
├── setup.sh                       Setup script (Linux/macOS)
├── run.sh                         Run script (Linux/macOS)
├── README.md                      Project overview
├── INSTALLATION.md                Installation guide
├── DEVELOPMENT.md                 Development guide
├── QUICK_REFERENCE.md             This file
│
├── app/
│   ├── __init__.py               Flask factory
│   ├── routes.py                 API routes
│   ├── models/
│   │   └── __init__.py          Database models
│   ├── engine/
│   │   └── __init__.py          Inference engine
│   ├── knowledge/
│   │   └── __init__.py          Rules & questions
│   ├── templates/
│   │   ├── base.html            Base template
│   │   ├── index.html           Homepage
│   │   ├── consultation.html    Consultation interface
│   │   ├── about.html           About page
│   │   └── admin/
│   │       └── dashboard.html   Admin dashboard
│   └── static/
│       ├── css/
│       │   └── style.css        Styling
│       └── js/
│           ├── main.js          Shared utilities
│           ├── index.js         Homepage logic
│           └── consultation.js  Consultation logic
│
└── doc/
    ├── rancangan.md             Design document (ID)
    └── source.md                Philosophy document (ID)
```

## 🔑 Key Concepts

### Three Career Phases

| Phase | Focus | Status |
|-------|-------|--------|
| Fase 1 | Capability building | No active income yet |
| Fase 2 | Active income | Consistent earnings |
| Fase 3 | Assets & passive income | Income from investments |

### Four Malzum (Requirements)

| Malzum | Definition |
|--------|-----------|
| Kedalaman (Depth) | Can produce real, quality output |
| Bukti (Evidence) | Has portfolio/track record |
| Visibilitas (Visibility) | Network knows about the skill |
| Relevansi (Relevance) | Market demand exists |

## 💻 Common Commands

### Development
```bash
# Activate virtual environment
source venv/bin/activate          # Linux/macOS
venv\Scripts\activate             # Windows

# Run application
python app.py

# Install new package
pip install package_name

# View requirements
pip freeze

# Deactivate venv
deactivate
```

### Database
```bash
# Reset database
rm sipekar.db
python app.py

# Backup database
cp sipekar.db sipekar.db.backup
```

### Git
```bash
# Check status
git status

# Stage changes
git add .

# Commit
git commit -m "Your message"

# Push
git push origin main
```

## 🧪 Testing

### Test API via JavaScript Console
```javascript
// In browser console (F12)

// Start consultation
fetch('/consultation/start', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({user_name: 'Test', user_email: 'test@test.com'})
}).then(r => r.json()).then(d => console.log(d))

// Get question
fetch('/consultation/next-question')
  .then(r => r.json())
  .then(d => console.log(d))

// Submit answer
fetch('/consultation/answer', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({question_id: 'P1', answer: 'YA'})
}).then(r => r.json()).then(d => console.log(d))
```

### Test via cURL
```bash
# Start consultation
curl -X POST http://localhost:5000/consultation/start \
  -H "Content-Type: application/json" \
  -d '{"user_name":"Test","user_email":"test@test.com"}'

# Get question
curl http://localhost:5000/consultation/next-question

# Submit answer
curl -X POST http://localhost:5000/consultation/answer \
  -H "Content-Type: application/json" \
  -d '{"question_id":"P1","answer":"YA"}'
```

## 📊 Rules Structure

### Module 1 Rules (Fase Diagnosis)

- **R01**: Fase 1 - No active income + no paid experience
- **R02**: Fase 1 - No active income + some paid experience  
- **R03**: Fase 2 - Active income + not exceeding expenses
- **R04**: Fase 3 - Active income + exceeding expenses + investing

### Module 2 Rules (Income Readiness - Fase 1 only)

- **R05**: Problem Kedalaman - Can't produce output yet
- **R06**: Problem Bukti - No portfolio/track record
- **R07**: Problem Visibilitas - Network doesn't know skill
- **R08**: Problem Relevansi - Skill not market-relevant
- **R09**: Ready - All malzum fulfilled

## 🛠️ Customization

### Change Port
Edit `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, port=8080)  # Change port
```

### Change Database
Edit `.env`:
```
# SQLite (default)
DATABASE_URL=sqlite:///sipekar.db

# PostgreSQL
DATABASE_URL=postgresql://user:password@localhost/sipekar

# MySQL
DATABASE_URL=mysql+pymysql://user:password@localhost/sipekar
```

### Add New Rule
Edit `app/knowledge/__init__.py`:
```python
{
    'id': 'R10',
    'module': 'module_1',
    'conditions': [
        {'fact': 'some_fact', 'value': 'YA'}
    ],
    'conclusion': 'Some Conclusion',
    'recommendation': 'Action to take...'
}
```

## 🐛 Debugging

### Check Logs
```bash
# View app logs
python app.py > app.log 2>&1

# View specific log
tail -f app.log
```

### Enable SQL Logging
Edit `config.py`:
```python
SQLALCHEMY_ECHO = True
```

### Browser DevTools
```
F12 or Cmd+Option+I
→ Console: View errors and logs
→ Network: Check API calls
→ Application: Check localStorage/sessions
```

## 📝 Important Files to Know

| File | What to edit for... |
|------|-------------------|
| `app/knowledge/__init__.py` | Adding/modifying rules & questions |
| `app/templates/consultation.html` | Changing UI layout |
| `app/static/css/style.css` | Changing styling |
| `app/routes.py` | Adding new endpoints |
| `config.py` | Changing configuration |
| `.env` | Setting environment variables |

## 🚀 Deployment Checklist

- [ ] Test locally thoroughly
- [ ] Disable DEBUG mode
- [ ] Change SECRET_KEY
- [ ] Setup production database
- [ ] Setup logging
- [ ] Setup error monitoring
- [ ] Configure HTTPS
- [ ] Setup backup system
- [ ] Document admin credentials
- [ ] Create deployment runbook

## 📞 Support Resources

- **Framework Docs**: https://flask.palletsprojects.com/
- **Database ORM**: https://docs.sqlalchemy.org/
- **Frontend Framework**: https://getbootstrap.com/docs/
- **Python Docs**: https://docs.python.org/3/
- **Git Docs**: https://git-scm.com/doc

## 🎓 Learning Path

### For Users
1. Read README.md
2. Use the consultation interface
3. Understand the three phases
4. Apply recommendations

### For Developers
1. Read README.md
2. Follow INSTALLATION.md
3. Study DEVELOPMENT.md
4. Review code in `app/` folder
5. Modify a rule to practice
6. Contribute improvements

### For Admin
1. Read README.md
2. Access `/admin/dashboard`
3. Monitor consultation statistics
4. Review and update rules
5. Analyze user feedback

---

**For more details, see:**
- 📖 [README.md](README.md) - Project overview
- 🚀 [INSTALLATION.md](INSTALLATION.md) - Setup guide
- 👨‍💻 [DEVELOPMENT.md](DEVELOPMENT.md) - Development guide
- 📋 [doc/rancangan.md](doc/rancangan.md) - Design document (Indonesian)
- 📋 [doc/source.md](doc/source.md) - Philosophy document (Indonesian)

**Last Updated**: 2026-06-12  
**Version**: 1.0
