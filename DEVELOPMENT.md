# SIPEKAR - Development Guide

Panduan untuk developer yang ingin mengembangkan dan berkontribusi pada SIPEKAR.

## 🏗️ Architecture Overview

### System Flow

```
User Request
     ↓
Frontend (HTML/CSS/JS)
     ↓
Flask Route Handler
     ↓
Inference Engine (Forward Chaining)
     ↓
Knowledge Base (Rules + Questions)
     ↓
Database Operations
     ↓
Response (JSON)
     ↓
Frontend Rendering
```

### Key Components

#### 1. **Frontend** (`app/templates/`, `app/static/`)
- `index.html` - Landing page
- `consultation.html` - Consultation interface
- `admin/dashboard.html` - Admin panel
- `style.css` - Styling
- `main.js` - Shared utilities
- `consultation.js` - Consultation logic
- `index.js` - Homepage logic

#### 2. **Backend** (`app/routes.py`)
- Route handlers untuk user consultation
- Admin API endpoints
- Session management

#### 3. **Inference Engine** (`app/engine/__init__.py`)
- `InferenceEngine` class - Forward chaining implementation
- Rule matching logic
- Fact base management
- Explanation generation

#### 4. **Knowledge Base** (`app/knowledge/__init__.py`)
- `RULES` - Semua production rules
- `QUESTIONS` - Semua pertanyaan untuk user
- Helper functions untuk query

#### 5. **Database** (`app/models/__init__.py`)
- `Consultation` - Record konsultasi user
- `Rule` - Rules di database
- `Question` - Questions di database

## 🔄 Alur Konsultasi

### Step 1: User Starts Consultation
```
POST /consultation/start
  ├─ Generate session_id
  ├─ Create Consultation record
  └─ Return session_id
```

### Step 2: Load Question
```
GET /consultation/next-question
  ├─ Get current module & question index
  ├─ Find next unanswered question
  └─ Return question JSON
```

### Step 3: Submit Answer
```
POST /consultation/answer
  ├─ Store answer in session
  └─ Return confirmation
```

### Step 4: Process Module
```
POST /consultation/get-result
  ├─ Gather all answers from session
  ├─ Initialize InferenceEngine
  ├─ Add facts to engine
  ├─ Run inferensi (forward chaining)
  ├─ Get fired rules & conclusions
  └─ Return result JSON
```

### Step 5: Module 2 (if Fase 1)
```
User berjalan di Fase 2 dengan module_2 questions
  ├─ Repeat Step 2-4 untuk module_2
  └─ Return final diagnosis
```

## 💾 Database Schema

### Consultation Table
```sql
CREATE TABLE consultations (
    id INTEGER PRIMARY KEY,
    session_id VARCHAR(100) UNIQUE,
    user_name VARCHAR(255),
    user_email VARCHAR(255),
    phase_detected VARCHAR(50),
    diagnosis VARCHAR(255),
    answers TEXT,  -- JSON
    recommendation TEXT,
    created_at DATETIME,
    updated_at DATETIME
);
```

### Rules Table
```sql
CREATE TABLE rules (
    id INTEGER PRIMARY KEY,
    rule_id VARCHAR(50) UNIQUE,
    module VARCHAR(50),
    condition TEXT,
    conclusion VARCHAR(255),
    recommendation TEXT,
    is_active BOOLEAN,
    created_at DATETIME,
    updated_at DATETIME
);
```

### Questions Table
```sql
CREATE TABLE questions (
    id INTEGER PRIMARY KEY,
    question_id VARCHAR(50) UNIQUE,
    module VARCHAR(50),
    text TEXT,
    question_type VARCHAR(50),
    order INTEGER,
    is_active BOOLEAN
);
```

## 🎮 How to Extend

### Adding a New Rule

1. Edit `app/knowledge/__init__.py`
2. Add ke `RULES_MODULE_1` atau `RULES_MODULE_2`:

```python
{
    'id': 'R10',                    # Unique rule ID
    'module': 'module_1',           # module_1 or module_2
    'conditions': [                 # List of conditions (AND logic)
        {'fact': 'fact_name_1', 'value': 'YA'},
        {'fact': 'fact_name_2', 'value': 'TIDAK'},
    ],
    'conclusion': 'Fase 1',         # Output/conclusion
    'diagnosis': 'Diagnosis text',  # Diagnosis to show user
    'recommendation': 'Detailed recommendation...'  # Detailed action plan
}
```

3. Jika kondisi referensi fact baru, tambahkan question dulu

### Adding a New Question

1. Edit `app/knowledge/__init__.py`
2. Add ke `QUESTIONS_MODULE_1` atau `QUESTIONS_MODULE_2`:

```python
{
    'id': 'P5',                     # Unique question ID
    'module': 'module_1',           # module_1 or module_2
    'order': 5,                     # Display order (1-indexed)
    'text': 'Pertanyaan Anda?',     # Question text
    'help_text': 'Bantuan...',      # Optional help text
    'question_type': 'yes_no',      # Currently only 'yes_no'
    'fact': 'nama_fact'             # Fact name (used by rules)
}
```

### Modifying Inference Engine

`app/engine/__init__.py` - `InferenceEngine` class

Key methods:
- `add_fact(name, value)` - Add fact to knowledge base
- `infer_module_1()` - Run inference for module 1
- `infer_module_2()` - Run inference for module 2
- `_check_conditions(conditions)` - Check if rule conditions are met
- `get_explanation()` - Get reasoning explanation

To modify logic:
1. Edit condition checking di `_check_conditions()`
2. Edit fact matching di `_check_conditions()`
3. Add support untuk complex conditions (OR logic, etc)

### Adding Admin Features

`app/routes.py` - `admin_bp` blueprint

Current endpoints:
- `GET /admin/dashboard` - Admin dashboard
- `GET /admin/api/consultations` - Get all consultations
- `GET /admin/api/rules` - Get all rules
- `PUT /admin/api/rules/<id>` - Update rule

To add new features:
1. Create new route in `admin_bp`
2. Create corresponding template in `app/templates/admin/`
3. Add JavaScript in `app/static/js/` untuk UI logic

## 🧪 Testing

### Unit Test Example

Create `test_engine.py`:

```python
from app.engine import InferenceEngine
from app.knowledge import RULES_MODULE_1, QUESTIONS_MODULE_1

def test_phase_1_detection():
    engine = InferenceEngine(RULES_MODULE_1, QUESTIONS_MODULE_1)
    
    # Add facts
    engine.add_fact('penghasilan_aktif_konsisten', 'TIDAK')
    engine.add_fact('skill_pernah_dibayar', 'TIDAK')
    
    # Run inference
    phase, rules = engine.infer_module_1()
    
    # Assert
    assert phase == 'Fase 1'
    assert len(rules) > 0
```

Run tests:
```bash
python -m pytest test_engine.py -v
```

### Manual Testing

1. Start application
2. Open browser dev console (F12)
3. Test API calls:

```javascript
// Test start consultation
fetch('/consultation/start', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({user_name: 'Test', user_email: 'test@test.com'})
}).then(r => r.json()).then(d => console.log(d))

// Test get questions
fetch('/consultation/next-question').then(r => r.json()).then(d => console.log(d))

// Test submit answer
fetch('/consultation/answer', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({question_id: 'P1', answer: 'YA'})
}).then(r => r.json()).then(d => console.log(d))
```

## 📝 Code Style

### Python
- Follow PEP 8
- Use meaningful variable names
- Add docstrings untuk functions
- Comment complex logic

```python
def infer_module_1(self) -> Tuple[str, List[Dict]]:
    """
    Lakukan inferensi Module 1 (Diagnosis Fase Karir)
    
    Returns:
        Tuple of (phase: str, fired_rules: List[Dict])
    """
    # Implementation
```

### JavaScript
- Use const/let, avoid var
- Use meaningful names
- Add comments untuk complex logic
- Use async/await untuk fetch calls

```javascript
async function loadNextQuestion() {
    try {
        const response = await fetch('/consultation/next-question');
        const data = await response.json();
        // Process data
    } catch (error) {
        handleError(error, 'Failed to load question');
    }
}
```

### HTML/CSS
- Use semantic HTML tags
- Use Bootstrap classes untuk styling
- Keep custom CSS minimal
- Use data attributes untuk JS hooks

```html
<button id="nextBtn" class="btn btn-primary" data-action="next">
    Selanjutnya →
</button>
```

## 🚀 Building for Production

### 1. Disable Debug Mode
```python
# app.py
app.run(debug=False)
```

### 2. Use Production Database
```
# .env
DATABASE_URL=postgresql://user:pass@host/dbname
```

### 3. Collect Static Files
```bash
python manage.py collectstatic
```

### 4. Setup Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### 5. Setup Nginx (optional)
```nginx
server {
    listen 80;
    server_name sipekar.example.com;
    
    location / {
        proxy_pass http://localhost:8000;
    }
}
```

## 📚 Key Files Reference

| File | Purpose |
|------|---------|
| `app.py` | Entry point |
| `config.py` | Configuration |
| `app/__init__.py` | Flask factory |
| `app/models/__init__.py` | Database models |
| `app/engine/__init__.py` | Inference engine |
| `app/knowledge/__init__.py` | Rules & questions |
| `app/routes.py` | API routes |
| `app/templates/` | HTML templates |
| `app/static/` | CSS & JS |

## 🔍 Debugging Tips

### Enable SQL Echo
```python
# config.py
SQLALCHEMY_ECHO = True  # Print all SQL queries
```

### Check Session Data
```python
# In routes
from flask import session
print(session)  # Print all session data
```

### JavaScript Debugging
```javascript
// In consultation.js
const log = (msg, data) => console.log(`[DEBUG] ${msg}`, data);
log('Question loaded', question);
```

### Check Inference Steps
```python
# In inference engine
engine = InferenceEngine(rules, questions)
# After inference
print(engine.get_explanation())  # Print full reasoning path
```

## 🤝 Contributing

1. Fork repository
2. Create feature branch: `git checkout -b feature/my-feature`
3. Make changes
4. Test thoroughly
5. Commit with clear message: `git commit -m "Add feature: description"`
6. Push to branch: `git push origin feature/my-feature`
7. Create Pull Request

## 📞 Getting Help

- Check existing documentation in `doc/`
- Review code comments
- Check Flask/SQLAlchemy documentation
- Ask in team chat or issues

---

**Happy Coding! 🚀**
