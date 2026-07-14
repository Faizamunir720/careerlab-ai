
import logging
from logic.data import CAREER_DATABASE

class PrologEngine:
    def __init__(self):
        self.careers = CAREER_DATABASE

    def normalize_skill(self, skill):
        return skill.lower().replace(" ", "_").replace("/", "_")

    def get_skill_gaps(self, career_name, user_skills):
        """
        Returns a list of dictionaries detailing the gap for each skill.
        Gap = Required Level - User Level.
        Excludes skills where user is already sufficient.
        """
        career_data = self.careers.get(career_name)
        if not career_data: return []
        
        target_skills = career_data.get("skills", {})
        gaps = []
        
        for skill, details in target_skills.items():
            req_level = details.get('required_level', 1)
            user_level = user_skills.get(skill, 0)
            
            if user_level < req_level:
                gaps.append({
                    "skill": skill,
                    "current": user_level,
                    "required": req_level,
                    "gap": req_level - user_level,
                    "importance": details.get('importance', 0.5),
                    "category": details.get('category', 'General')
                })
        
        # Sort by Importance Desc, then Gap Desc
        gaps.sort(key=lambda x: (x['importance'], x['gap']), reverse=True)
        return gaps

    def get_missing_skills(self, career_name, user_skills):
        # Compatibility wrapper for existing calls if any
        return [g['skill'] for g in self.get_skill_gaps(career_name, user_skills)]

    def analyze_feasibility(self, career_name, user_skills, time_years=2.0):
        """
        Computes Feasibility Score (0-100%).
        
        New Logic:
        1. Workload Estimation: How many months needed to close gaps?
        2. Time Pressure: Ratio of Needed / Available.
        3. Difficulty Penalty: Harder careers are riskier to attempt in fixed time.
        """
        career_data = self.careers.get(career_name)
        if not career_data: return 0, "Unknown Career"

        # 1. Calculate Missing Workload
        gaps = self.get_skill_gaps(career_name, user_skills)
        if not gaps:
            return 100, "Perfect Match"

        # Estimate months needed based on gap size
        # Heuristic Update: 0.6 months per gap level (approx 2.5 weeks per level)
        # This assumes parallel learning or faster progression for lower levels
        estimated_months_needed = sum([g['gap'] * 0.6 for g in gaps]) 
        
        available_months = time_years * 12
        if available_months <= 0: return 0, "No Time"

        # 2. Time Pressure Score
        ratio = estimated_months_needed / available_months
        
        # Base Score derivation
        if ratio <= 0.8:
            # Plenty of time
            base_score = 95
            time_status = "Comfortable"
        elif ratio <= 1.0:
            # Just enough time
            base_score = 85
            time_status = "Tight"
        elif ratio <= 1.2:
            # Slightly over
            base_score = 65
            time_status = "Aggressive"
        elif ratio <= 1.5:
            # Significant crunch
            base_score = 40
            time_status = "Very Aggressive"
        else:
            base_score = max(10, 100 - (ratio * 50))
            time_status = "Unrealistic"

        # 3. Difficulty/Risk Penalty
        # If the career is "Extreme" learning curve or high stress, lower confidence
        curve = career_data.get('learning_curve', 'Moderate')
        difficulty_penalty = 0
        if curve == 'Extreme': difficulty_penalty = 15
        elif curve == 'Hard': difficulty_penalty = 10
        
        final_score = int(base_score - difficulty_penalty)
        
        # 4. Starting Bonus
        # Small boost if you already know some things (validated commitment)
        # Prevents "0 skills" and "50% skills" having same score if time is ample
        total_req_weight = sum([d.get('required_level', 1) for d in career_data['skills'].values()])
        if total_req_weight > 0:
            total_current = sum([min(user_skills.get(s,0), details.get('required_level',1)) for s, details in career_data['skills'].items()])
            percent_complete = total_current / total_req_weight
            final_score += int(percent_complete * 10) # Max +10 bonus

        final_score = max(5, min(100, final_score)) # Clamp 5-100

        # Rationales
        if final_score >= 85: rationale = f"Excellent Fit ({time_status})"
        elif final_score >= 70: rationale = f"Good Plan ({time_status})"
        elif final_score >= 50: rationale = f"Challenging ({time_status})"
        else: rationale = f"High Risk ({time_status})"
            
        return final_score, rationale

    def recommend_careers(self, user_skills, constraints=None):
        scored_careers = []
        min_salary = 80000 if constraints and constraints.get('finance') == 'Medium' else 0
        if constraints and constraints.get('finance') == 'High': min_salary = 120000
        
        time_available = float(constraints.get('time', 2)) if constraints else 2
        
        for name, data in self.careers.items():
            if data.get('base_salary', 0) < min_salary: continue
            
            score, rationale = self.analyze_feasibility(name, user_skills, time_available)
            
            scored_careers.append({
                "name": name,
                "score": score,
                "category": data.get('category', 'General'),
                "rationale": rationale,
                "salary": data.get('base_salary', 0),
                "min_years": data.get('years_to_entry', 2)
            })
            
        scored_careers.sort(key=lambda x: x['score'], reverse=True)
        return scored_careers[:10]

    def reason_about_path(self, career_name, user_skills, constraints):
        gaps = self.get_skill_gaps(career_name, user_skills)
        time_years = float(constraints.get('time_years', 2))
        feasibility, rationale = self.analyze_feasibility(career_name, user_skills, time_years)
        
        explanation = []
        
        # Feasibility Breakdown
        explanation.append(f"<b>Feasibility {feasibility}% ({rationale}):</b>")
        
        if feasibility < 50:
             explanation.append("This plan is <b>High Risk</b> because")
             if len(gaps) > 5:
                 explanation.append(f"you have to close <b>{len(gaps)}</b> significant skill gaps")
             if time_years < 1.0:
                 explanation.append("and your <b>Time Budget</b> is extremely low.")
        else:
             explanation.append("You have a <b>realistic</b> shot at this role.")

        # Key Gaps
        if gaps:
            top_gaps = [g['skill'] for g in gaps if g['importance'] > 0.8][:3]
            if top_gaps:
                explanation.append(f"<br><b>Primary Hurdles:</b> Focus on <b>{', '.join(top_gaps)}</b>.")
        
        return " ".join(explanation)

import re

class SimplePrologInterpreter:
    def __init__(self):
        self.facts = set()  # Sets of tuples: {('requires', 'data_scientist', 'python'), ...}
        self.rules = []     # List of dicts: [{'head': ('feasible', 'X'), 'body': [...]}]

    def clear_kb(self):
        self.facts = set()
        self.rules = []

    def load_rules_file(self, filepath):
        with open(filepath, 'r') as f:
            content = f.read()

        # Remove comments
        content = re.sub(r'%.*', '', content)
        
        # Split by periods (end of statements)
        statements = [s.strip() for s in content.split('.') if s.strip()]

        for stmt in statements:
            if ':-' in stmt:
                # It's a Rule
                head_str, body_str = stmt.split(':-', 1)
                head = self._parse_term(head_str.strip())
                
                # FIX: parsing body terms with commas inside parens
                body_terms = []
                current_term = ""
                depth = 0
                for char in body_str:
                    if char == ',' and depth == 0:
                        body_terms.append(self._parse_term(current_term.strip()))
                        current_term = ""
                    else:
                        if char == '(': depth += 1
                        elif char == ')': depth -= 1
                        current_term += char
                if current_term.strip():
                    body_terms.append(self._parse_term(current_term.strip()))
                    
                self.rules.append({'head': head, 'body': body_terms})
            else:
                # It's a Fact (or directive, but we ignore complex directives for now)
                term = self._parse_term(stmt)
                if term:
                    self.facts.add(term)

    def add_fact(self, predicate, *args):
        self.facts.add((predicate, *args))

    def query(self, goal_str):
        """
        Public API: Validates if a goal (string) is true.
        Returns [{'Variable': 'Value'}] for all matches, or empty list.
        """
        goal = self._parse_term(goal_str)
        return self._solve([goal], {})

    def _parse_term(self, term_str):
        # Basic parsing: 'requires(data_scientist, python)' -> ('requires', 'data_scientist', 'python')
        # 'skill(python)' -> ('skill', 'python')
        term_str = term_str.strip()
        
        # Handle Infix Inequality: A \= B
        if r'\=' in term_str:
            parts = term_str.split(r'\=')
            if len(parts) == 2:
                return (r'\=', parts[0].strip(), parts[1].strip())

        if '(' in term_str and term_str.endswith(')'):
            idx = term_str.find('(')
            pred = term_str[:idx]
            args_str = term_str[idx+1:-1]
            
            # Use same comma logic for arguments
            args = []
            current_arg = ""
            depth = 0
            for char in args_str:
                if char == ',' and depth == 0:
                    args.append(current_arg.strip())
                    current_arg = ""
                else:
                    if char == '(': depth += 1
                    elif char == ')': depth -= 1
                    current_arg += char
            if current_arg.strip():
                args.append(current_arg.strip())
                
            return (pred, *args)
        return (term_str,)

    def _solve(self, goals, bindings, depth=0):
        if not goals:
            yield bindings
            return

        goal = goals[0]
        remaining = goals[1:]

        # Substitute variable bindings in current goal
        term = self._substitute(goal, bindings)
        
        # Handle Built-in: Inequality (\=)
        if term[0] == r'\=':
            arg1 = term[1]
            arg2 = term[2]
            if arg1 != arg2:
                yield from self._solve(remaining, bindings, depth)
            return

        # 1. Try Facts
        for fact in self.facts:
            new_bindings = self._unify(term, fact, bindings)
            if new_bindings is not None:
                yield from self._solve(remaining, new_bindings, depth)

        # 2. Try Rules
        for rule in self.rules:
            # Rename variables in rule to avoid collisions (standardization)
            rule_head = self._rename_vars(rule['head'], depth)
            rule_body = [self._rename_vars(t, depth) for t in rule['body']]
            
            new_bindings = self._unify(term, rule_head, bindings)
            if new_bindings is not None:
                yield from self._solve(rule_body + remaining, new_bindings, depth + 1)

    def _rename_vars(self, term, depth):
        # Rename all variables in a term tuple by appending _depth
        new_term = []
        for item in term:
            if self._is_var(item):
                new_term.append(f"{item}_{depth}")
            else:
                new_term.append(item)
        return tuple(new_term)

    def _unify(self, term1, term2, bindings):
        # Simple Unification
        # term1 is from query/goal, term2 is from KB (fact/rule head)
        
        # If lengths differ, fail
        if len(term1) != len(term2): return None
        
        new_bindings = bindings.copy()
        
        if term1[0] != term2[0]: return None # Predicate mismatch

        for i in range(1, len(term1)):
            arg1 = term1[i]
            arg2 = term2[i]

            # Resolve current values
            val1 = self._resolve_binding(arg1, new_bindings)
            val2 = self._resolve_binding(arg2, new_bindings)

            if self._is_var(val1):
                if self._is_var(val2):
                    # bind var to var
                    new_bindings[val1] = val2
                else:
                    # bind var to atom
                    new_bindings[val1] = val2
            elif self._is_var(val2):
                # bind var to atom
                new_bindings[val2] = val1
            else:
                # atom == atom
                if val1 != val2: return None
        
        return new_bindings

    def _resolve_binding(self, arg, bindings):
        curr = arg
        while self._is_var(curr) and curr in bindings:
            curr = bindings[curr]
        return curr
    
    def _substitute(self, term, bindings):
        # Apply bindings to a term tuple
        new_args = []
        for i, arg in enumerate(term):
            if i == 0: 
                new_args.append(arg) # predicate
                continue
            new_args.append(self._resolve_binding(arg, bindings))
        return tuple(new_args)

    def _is_var(self, term):
        return isinstance(term, str) and (term[0].isupper() or term.startswith('_'))


prolog_interface = PrologEngine()
simple_prolog = SimplePrologInterpreter()

