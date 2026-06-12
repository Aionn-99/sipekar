from app import db
from datetime import datetime

class Consultation(db.Model):
    """Model untuk menyimpan riwayat konsultasi"""
    __tablename__ = 'consultations'
    
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.String(100), unique=True, nullable=False)
    user_name = db.Column(db.String(255), nullable=True)
    user_email = db.Column(db.String(255), nullable=True)
    
    # Phase 1 Results
    phase_detected = db.Column(db.String(50), nullable=True)  # Fase 1, 2, atau 3
    
    # Phase 1 Diagnosis (for Fase 1 users)
    diagnosis = db.Column(db.String(255), nullable=True)  # Jenis masalah
    
    # Answers storage (JSON)
    answers = db.Column(db.Text, nullable=True)
    
    # Recommendation
    recommendation = db.Column(db.Text, nullable=True)
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Consultation {self.session_id}>'


class Rule(db.Model):
    """Model untuk menyimpan rule sistem pakar"""
    __tablename__ = 'rules'
    
    id = db.Column(db.Integer, primary_key=True)
    rule_id = db.Column(db.String(50), unique=True, nullable=False)  # R01, R02, etc
    module = db.Column(db.String(50), nullable=False)  # module_1 atau module_2
    condition = db.Column(db.Text, nullable=False)  # Kondisi IF
    conclusion = db.Column(db.String(255), nullable=False)  # Kesimpulan THEN
    recommendation = db.Column(db.Text, nullable=False)  # Rekomendasi
    is_active = db.Column(db.Boolean, default=True)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Rule {self.rule_id}>'


class Question(db.Model):
    """Model untuk menyimpan pertanyaan"""
    __tablename__ = 'questions'
    
    id = db.Column(db.Integer, primary_key=True)
    question_id = db.Column(db.String(50), unique=True, nullable=False)  # P1, P2, Q1, etc
    module = db.Column(db.String(50), nullable=False)  # module_1 atau module_2
    text = db.Column(db.Text, nullable=False)  # Teks pertanyaan
    question_type = db.Column(db.String(50), default='yes_no')  # yes_no, multiple_choice
    order = db.Column(db.Integer, nullable=False)  # Urutan pertanyaan
    is_active = db.Column(db.Boolean, default=True)
    
    def __repr__(self):
        return f'<Question {self.question_id}>'
