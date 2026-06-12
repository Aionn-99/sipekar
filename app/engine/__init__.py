import json
from typing import Dict, List, Tuple, Optional

class InferenceEngine:
    """
    Inference Engine untuk SIPEKAR menggunakan Forward Chaining.
    Memproses fakta dari pengguna dan mencocokkannya dengan rule.
    """
    
    def __init__(self, rules: List[Dict], questions: List[Dict]):
        """
        Initialize engine dengan rules dan questions
        
        Args:
            rules: List of rule dictionaries
            questions: List of question dictionaries
        """
        self.rules = rules
        self.questions = questions
        self.facts = {}  # Fact base
        self.fired_rules = []  # Track which rules have fired
        self.explanation_path = []  # Track reasoning path
    
    def add_fact(self, fact_name: str, value):
        """Tambah fakta ke fact base"""
        self.facts[fact_name] = value
        self.explanation_path.append(f"Fakta: {fact_name} = {value}")
    
    def reset(self):
        """Reset engine untuk konsultasi baru"""
        self.facts = {}
        self.fired_rules = []
        self.explanation_path = []
    
    def get_next_question(self, module: str, current_question_idx: int) -> Optional[Dict]:
        """
        Dapatkan pertanyaan berikutnya yang belum dijawab
        
        Args:
            module: 'module_1' atau 'module_2'
            current_question_idx: Indeks pertanyaan saat ini
            
        Returns:
            Dictionary pertanyaan atau None jika selesai
        """
        module_questions = [q for q in self.questions if q['module'] == module]
        module_questions.sort(key=lambda x: x['order'])
        
        for i in range(current_question_idx + 1, len(module_questions)):
            question = module_questions[i]
            # Check if this question should be asked (based on conditions)
            if self._should_ask_question(question):
                return question
        
        return None
    
    def _should_ask_question(self, question: Dict) -> bool:
        """Check if question should be asked based on current facts"""
        # For now, all questions in module are asked
        # This can be extended to support conditional questions
        return True
    
    def infer_module_1(self) -> Tuple[str, List[Dict]]:
        """
        Lakukan inferensi Module 1 (Diagnosis Fase Karir)
        
        Returns:
            Tuple of (phase: str, fired_rules: List[Dict])
        """
        self.explanation_path.append("\n=== MODUL 1: DIAGNOSIS FASE KARIR ===")
        
        phase = None
        module_1_rules = [r for r in self.rules if r.get('module') == 'module_1']
        
        # Forward chaining: terus lakukan iterasi sampai tidak ada rule yang bisa fire
        max_iterations = 10
        iteration = 0
        
        while iteration < max_iterations:
            iteration += 1
            any_fired = False
            
            for rule in module_1_rules:
                if rule['id'] not in self.fired_rules:
                    if self._check_conditions(rule['conditions']):
                        # Rule fires
                        self.fired_rules.append(rule['id'])
                        phase = rule['conclusion']
                        
                        self.explanation_path.append(
                            f"\n✓ Rule {rule['id']} FIRED:"
                        )
                        self.explanation_path.append(
                            f"  Kondisi: {self._format_conditions(rule['conditions'])}"
                        )
                        self.explanation_path.append(
                            f"  Kesimpulan: {rule['conclusion']}"
                        )
                        
                        any_fired = True
                        
                        # Add conclusion as new fact
                        self.facts[f"conclusion_{rule['id']}"] = rule['conclusion']
            
            if not any_fired:
                break
        
        return phase, self.fired_rules
    
    def infer_module_2(self) -> Tuple[Optional[str], List[Dict]]:
        """
        Lakukan inferensi Module 2 (Diagnosis Kesiapan Income - hanya untuk Fase 1)
        
        Returns:
            Tuple of (diagnosis: str or None, fired_rules: List[Dict])
        """
        # Module 2 only for Fase 1
        if self.facts.get('phase') != 'Fase 1':
            return None, []
        
        self.explanation_path.append("\n=== MODUL 2: DIAGNOSIS KESIAPAN INCOME ===")
        
        diagnosis = None
        module_2_rules = [r for r in self.rules if r.get('module') == 'module_2']
        
        # Forward chaining
        max_iterations = 10
        iteration = 0
        
        while iteration < max_iterations:
            iteration += 1
            any_fired = False
            
            for rule in module_2_rules:
                if rule['id'] not in self.fired_rules:
                    if self._check_conditions(rule['conditions']):
                        # Rule fires
                        self.fired_rules.append(rule['id'])
                        diagnosis = rule['conclusion']
                        
                        self.explanation_path.append(
                            f"\n✓ Rule {rule['id']} FIRED:"
                        )
                        self.explanation_path.append(
                            f"  Kondisi: {self._format_conditions(rule['conditions'])}"
                        )
                        self.explanation_path.append(
                            f"  Diagnosis: {rule['conclusion']}"
                        )
                        
                        any_fired = True
                        self.facts[f"conclusion_{rule['id']}"] = rule['conclusion']
            
            if not any_fired:
                break
        
        return diagnosis, self.fired_rules
    
    def _check_conditions(self, conditions: List[Dict]) -> bool:
        """
        Check if all conditions are satisfied
        
        Conditions format:
        [
            {'fact': 'penghasilan_aktif_konsisten', 'value': 'TIDAK'},
            {'fact': 'skill_pernah_dibayar', 'value': 'TIDAK'},
            ...
        ]
        """
        for condition in conditions:
            fact_name = condition.get('fact')
            expected_value = condition.get('value')
            
            actual_value = self.facts.get(fact_name)
            
            if actual_value is None or actual_value != expected_value:
                return False
        
        return True
    
    def _format_conditions(self, conditions: List[Dict]) -> str:
        """Format conditions untuk display"""
        parts = []
        for cond in conditions:
            fact = cond.get('fact', '').replace('_', ' ')
            value = cond.get('value', '')
            parts.append(f"{fact} = {value}")
        return " AND ".join(parts)
    
    def get_explanation(self) -> str:
        """Return full explanation path"""
        return "\n".join(self.explanation_path)
    
    def get_recommendation_by_rule(self, rule_id: str) -> Optional[str]:
        """Get recommendation text for a specific rule"""
        for rule in self.rules:
            if rule['id'] == rule_id:
                return rule.get('recommendation')
        return None
