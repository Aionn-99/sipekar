"""
SIPEKAR - Sistem Pakar Perencanaan Karir Mahasiswa
Main Application Entry Point
"""

import os
from app import create_app, db
from app.models import Rule, Question
from app.knowledge import RULES, QUESTIONS

# Create Flask app
app = create_app(os.environ.get('FLASK_ENV', 'development'))

# Seed database with knowledge base
def seed_database():
    """Initialize database with rules and questions"""
    with app.app_context():
        # Check if already seeded
        if Rule.query.first() is None:
            print("Seeding database with rules and questions...")
            
            # Add rules
            for rule in RULES:
                db_rule = Rule(
                    rule_id=rule['id'],
                    module=rule['module'],
                    condition=str(rule.get('conditions', [])),
                    conclusion=rule['conclusion'],
                    recommendation=rule.get('recommendation', ''),
                    is_active=True
                )
                db.session.add(db_rule)
            
            # Add questions
            for question in QUESTIONS:
                db_question = Question(
                    question_id=question['id'],
                    module=question['module'],
                    text=question['text'],
                    question_type=question.get('question_type', 'yes_no'),
                    order=question['order'],
                    is_active=True
                )
                db.session.add(db_question)
            
            db.session.commit()
            print("Database seeded successfully!")

# Seed on startup
seed_database()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
