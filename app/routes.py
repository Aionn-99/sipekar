from flask import Blueprint, render_template, request, jsonify, session
from app import db
from app.models import Consultation, Rule, Question
from app.engine import InferenceEngine
from app.knowledge import get_rules_by_module, get_questions_by_module, get_rule_by_id
import uuid
import json
from datetime import datetime

# Create blueprints
main_bp = Blueprint('main', __name__)
consultation_bp = Blueprint('consultation', __name__, url_prefix='/consultation')
admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# ============================================================================
# MAIN ROUTES
# ============================================================================

@main_bp.route('/')
def index():
    """Homepage"""
    return render_template('index.html')

@main_bp.route('/about')
def about():
    """About page"""
    return render_template('about.html')

# ============================================================================
# CONSULTATION ROUTES
# ============================================================================

@consultation_bp.route('', methods=['GET'])
@consultation_bp.route('/', methods=['GET'])
def consultation_page():
    """Consultation page"""
    return render_template('consultation.html')

@consultation_bp.route('/start', methods=['POST'])
def start_consultation():
    """Start new consultation session"""
    session_id = str(uuid.uuid4())
    session['consultation_id'] = session_id
    session['current_module'] = 'module_1'
    session['current_question_idx'] = -1
    session['answers'] = {}
    
    # Create consultation record
    consultation = Consultation(
        session_id=session_id,
        user_name=request.json.get('user_name'),
        user_email=request.json.get('user_email')
    )
    db.session.add(consultation)
    db.session.commit()
    
    return jsonify({
        'status': 'success',
        'session_id': session_id,
        'message': 'Konsultasi dimulai'
    })

@consultation_bp.route('/next-question', methods=['GET', 'POST'])
def next_question():
    """Get next question"""
    if 'consultation_id' not in session:
        return jsonify({'status': 'error', 'message': 'Session not found'}), 400
    
    # Get module from request or session
    if request.method == 'POST':
        data = request.json or {}
        module = data.get('module')
    else:
        module = None
    
    if module:
        # If module changed, reset question index
        old_module = session.get('current_module')
        session['current_module'] = module
        if old_module != module:
            session['current_question_idx'] = -1
        session.modified = True
    
    current_module = session.get('current_module', 'module_1')
    current_idx = session.get('current_question_idx', -1)
    
    questions = get_questions_by_module(current_module)
    
    # Get next question
    next_idx = current_idx + 1
    if next_idx < len(questions):
        question = questions[next_idx]
        session['current_question_idx'] = next_idx
        session.modified = True
        
        return jsonify({
            'status': 'success',
            'question': {
                'id': question['id'],
                'text': question['text'],
                'help_text': question.get('help_text', ''),
                'type': question['question_type'],
                'order': question['order'],
                'total': len(questions)
            }
        })
    else:
        # All questions in module done
        return jsonify({
            'status': 'module_complete',
            'message': 'Semua pertanyaan di modul ini selesai'
        })

@consultation_bp.route('/answer', methods=['POST'])
def answer_question():
    """Submit answer to question"""
    if 'consultation_id' not in session:
        return jsonify({'status': 'error', 'message': 'Session not found'}), 400
    
    data = request.json
    question_id = data.get('question_id')
    answer = data.get('answer')  # 'YA', 'TIDAK', 'BELUM YAKIN'
    
    # Store answer in session
    if 'answers' not in session:
        session['answers'] = {}
    
    session['answers'][question_id] = answer
    session.modified = True
    
    return jsonify({
        'status': 'success',
        'message': 'Jawaban tersimpan'
    })

@consultation_bp.route('/get-result', methods=['POST'])
def get_result():
    """Get diagnosis result for current module"""
    try:
        if 'consultation_id' not in session:
            return jsonify({'status': 'error', 'message': 'Session not found'}), 400
        
        data = request.json
        module = data.get('module', 'module_1')
        
        # Get answers
        answers_data = session.get('answers', {})
        
        # Initialize inference engine
        rules = get_rules_by_module(module)
        questions = get_questions_by_module(module)
        
        engine = InferenceEngine(rules, questions)
        
        # Add facts to engine based on answers
        for question_id, answer in answers_data.items():
            question = next((q for q in questions if q['id'] == question_id), None)
            if question:
                fact_name = question['fact']
                engine.add_fact(fact_name, answer)
        
        # Special handling: for Module 1, also add fact about phase
        if module == 'module_1':
            # Run inference for module 1
            phase, fired_rules = engine.infer_module_1()
            
            # Store phase in session
            session['phase'] = phase
            session['fired_rules_m1'] = fired_rules
            session.modified = True
            
            # Get fired rule details
            result_rule = None
            diagnosis = ''
            recommendation = ''
            
            for rule_id in fired_rules:
                rule = get_rule_by_id(rule_id)
                if rule:
                    result_rule = rule
                    diagnosis = rule.get('diagnosis', '')
                    recommendation = rule.get('recommendation', '')
                    break
            
            # Return result even if no specific rule found
            return jsonify({
                'status': 'success',
                'module': 'module_1',
                'phase': phase,
                'diagnosis': diagnosis,
                'recommendation': recommendation,
                'explanation': engine.get_explanation(),
                'should_continue_to_module_2': phase == 'Fase 1'
            })
        
        elif module == 'module_2':
            phase = session.get('phase') or data.get('phase')
            if phase:
                session['phase'] = phase
                session.modified = True
                engine.add_fact('phase', phase)

            diagnosis, fired_rules = engine.infer_module_2()

            session['diagnosis'] = diagnosis
            session['fired_rules_m2'] = fired_rules
            session.modified = True

            recommendation = ''
            for rule_id in fired_rules:
                rule = get_rule_by_id(rule_id)
                if rule:
                    recommendation = rule.get('recommendation', '')
                    break

            return jsonify({
                'status': 'success',
                'module': 'module_2',
                'diagnosis': diagnosis,
                'recommendation': recommendation,
                'explanation': engine.get_explanation()
            })
        
        return jsonify({
            'status': 'error',
            'message': 'Tidak bisa mendapatkan hasil'
        })
    
    except Exception as e:
        import traceback
        print(f"Error in get_result: {str(e)}")
        print(traceback.format_exc())
        return jsonify({
            'status': 'error',
            'message': f'Server error: {str(e)}'
        }), 500

@consultation_bp.route('/save-result', methods=['POST'])
def save_result():
    """Save consultation result to database"""
    if 'consultation_id' not in session:
        return jsonify({'status': 'error', 'message': 'Session not found'}), 400
    
    session_id = session['consultation_id']
    
    # Update consultation record
    consultation = Consultation.query.filter_by(session_id=session_id).first()
    if consultation:
        consultation.phase_detected = session.get('phase')
        consultation.diagnosis = session.get('diagnosis')
        consultation.answers = json.dumps(session.get('answers', {}))
        consultation.recommendation = request.json.get('recommendation', '')
        consultation.updated_at = datetime.utcnow()
        
        db.session.commit()
        
        return jsonify({
            'status': 'success',
            'message': 'Hasil konsultasi tersimpan'
        })
    
    return jsonify({
        'status': 'error',
        'message': 'Konsultasi tidak ditemukan'
    })

@consultation_bp.route('/restart', methods=['POST'])
def restart():
    """Restart consultation"""
    # Clear session data
    session.pop('consultation_id', None)
    session.pop('current_module', None)
    session.pop('current_question_idx', None)
    session.pop('answers', None)
    session.pop('phase', None)
    session.pop('diagnosis', None)
    session.pop('fired_rules_m1', None)
    session.pop('fired_rules_m2', None)
    session.modified = True
    
    return jsonify({
        'status': 'success',
        'message': 'Konsultasi direset'
    })

# ============================================================================
# ADMIN ROUTES
# ============================================================================

@admin_bp.route('/dashboard')
def admin_dashboard():
    """Admin dashboard"""
    return render_template('admin/dashboard.html')

@admin_bp.route('/api/consultations', methods=['GET'])
def get_consultations():
    """Get all consultations"""
    page = request.args.get('page', 1, type=int)
    consultations = Consultation.query.paginate(page=page, per_page=20)
    
    return jsonify({
        'status': 'success',
        'data': [{
            'id': c.id,
            'session_id': c.session_id,
            'user_name': c.user_name,
            'phase': c.phase_detected,
            'diagnosis': c.diagnosis,
            'created_at': c.created_at.isoformat()
        } for c in consultations.items],
        'total': consultations.total,
        'pages': consultations.pages
    })

@admin_bp.route('/api/rules', methods=['GET'])
def get_rules_api():
    """Get all rules for management"""
    rules = Rule.query.all()
    
    return jsonify({
        'status': 'success',
        'data': [{
            'id': r.id,
            'rule_id': r.rule_id,
            'module': r.module,
            'condition': r.condition,
            'conclusion': r.conclusion,
            'is_active': r.is_active
        } for r in rules]
    })

@admin_bp.route('/api/rules/<int:rule_id>', methods=['PUT'])
def update_rule(rule_id):
    """Update a rule"""
    rule = Rule.query.get(rule_id)
    if not rule:
        return jsonify({'status': 'error', 'message': 'Rule not found'}), 404
    
    data = request.json
    rule.condition = data.get('condition', rule.condition)
    rule.conclusion = data.get('conclusion', rule.conclusion)
    rule.is_active = data.get('is_active', rule.is_active)
    
    db.session.commit()
    
    return jsonify({
        'status': 'success',
        'message': 'Rule updated'
    })
