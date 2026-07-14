from logic.data import SKILL_PREREQUISITES, SKILL_DETAILS
import math

class CSPSolver:
    """
    Constraint Satisfaction Problem Solver for Career Roadmap Generation
    
    CSP COMPONENTS:
    - Variables: Quarter slots (Q1, Q2, Q3, ..., Qn)
    - Domains: Possible skill assignments for each quarter
    - Constraints: 
        1. Prerequisite constraint (skills must come after their prerequisites)
        2. Capacity constraint (max skills per quarter)
        3. Unique assignment (each skill assigned exactly once)
    - Search: Backtracking with forward checking and heuristics
    """
    
    def __init__(self):
        self.prereqs = SKILL_PREREQUISITES
    
    # ==================== CSP INFRASTRUCTURE ====================
    
    def _initialize_csp(self, skills, capacity, max_quarters):
        """
        Initialize CSP variables and domains.
        """
        variables = list(range(1, max_quarters + 1))
        
        # Initial domain: each skill can go in any quarter
        domains = {skill: variables.copy() for skill in skills}
        
        # Initial assignment: empty quarters
        assignment = {q: [] for q in variables}
        
        return variables, domains, assignment
    
    def _check_prerequisite_constraint(self, skill, quarter, assignment, scheduled_skills):
        """
        CONSTRAINT 1: Prerequisite Constraint
        Only enforces constraints for prerequisites that are currently being scheduled.
        """
        prereq_skills = self.prereqs.get(skill, [])
        
        for prereq in prereq_skills:
            # If the prerequisite is NOT in the scheduled_skills, it's assumed satisfied or irrelevant to the roadmap
            if prereq not in scheduled_skills:
                continue

            # Check if prerequisite is assigned in the current roadmap
            prereq_quarter = None
            for q, skills in assignment.items():
                if prereq in [s['name'] if isinstance(s, dict) else s for s in skills]:
                    prereq_quarter = q
                    break
            
            # Prerequisite must be in an earlier quarter
            if prereq_quarter is None or prereq_quarter >= quarter:
                return False
        
        return True
    
    def _check_capacity_constraint(self, quarter, assignment, capacity):
        """
        CONSTRAINT 2: Capacity Constraint
        """
        return len(assignment[quarter]) < capacity
    
    def _is_consistent(self, assignment, quarter, skill, capacity, scheduled_skills):
        """
        Check if assigning 'skill' to 'quarter' violates any constraints.
        """
        if not self._check_prerequisite_constraint(skill, quarter, assignment, scheduled_skills):
            return False
        if not self._check_capacity_constraint(quarter, assignment, capacity):
            return False
        return True
    
    def _forward_check(self, domains, skill, quarter, remaining_skills):
        """
        Forward Checking: Prune domains of unassigned variables.
        """
        new_domains = {s: d.copy() for s, d in domains.items()}
        for other_skill in remaining_skills:
            if skill in self.prereqs.get(other_skill, []):
                new_domains[other_skill] = [q for q in new_domains[other_skill] if q > quarter]
                if not new_domains[other_skill]:
                    return None
        return new_domains
    
    def _select_unassigned_variable(self, remaining_skills, domains):
        """
        Heuristic: 
        1. Dependency Degree: Choose skills whose prerequisites are already met (not in remaining).
        2. MRV: Minimum Remaining Values in domain.
        """
        def dependency_score(skill):
            # Count how many prereqs are still unassigned (i.e., in remaining_skills)
            prereqs = self.prereqs.get(skill, [])
            # Note: prereqs might contain strings not in remaining_skills (e.g. satisfied or irrelevant)
            # We only care about prereqs that are pending assignment
            pending_prereqs = [p for p in prereqs if p in remaining_skills]
            return len(pending_prereqs)

        return min(remaining_skills, key=lambda s: (dependency_score(s), len(domains[s])))
    
    def _order_domain_values(self, skill, quarter_variables, assignment, capacity):
        """
        LCV Heuristic: Order quarters by Least Constraining Value.
        """
        return [q for q in quarter_variables if len(assignment[q]) < capacity]
    
    def _backtrack(self, assignment, remaining_skills, domains, capacity, quarter_variables, scheduled_skills):
        """
        BACKTRACKING SEARCH ALGORITHM
        """
        if not remaining_skills:
            return assignment
        
        skill = self._select_unassigned_variable(remaining_skills, domains)
        
        for quarter in self._order_domain_values(skill, domains[skill], assignment, capacity):
            if self._is_consistent(assignment, quarter, skill, capacity, scheduled_skills):
                skill_obj = {"name": skill, **SKILL_DETAILS.get(skill, {})}
                assignment[quarter].append(skill_obj)
                new_remaining = [s for s in remaining_skills if s != skill]
                new_domains = self._forward_check(domains, skill, quarter, new_remaining)
                
                if new_domains is not None:
                    result = self._backtrack(assignment, new_remaining, new_domains, capacity, quarter_variables, scheduled_skills)
                    if result is not None:
                        return result
                
                assignment[quarter].remove(skill_obj)
        return None
    
    # ==================== PUBLIC API ====================
    
    def generate_roadmap(self, missing_skills, years_available, pace='Balanced', disruption_mode=None):
        """
        Generate a skill learning roadmap using CSP backtracking search.
        """
        if not missing_skills:
            return []
        
        if pace == 'Fast': capacity = 4
        elif pace == 'Deep': capacity = 1
        else: capacity = 2
        
        if disruption_mode == "Reduced_Capacity":
            capacity = max(1, capacity - 1)
        
        max_quarters = math.ceil(len(missing_skills) / capacity) + 4
        quarter_variables, domains, assignment = self._initialize_csp(missing_skills, capacity, max_quarters)
        
        solution = self._backtrack(assignment, missing_skills.copy(), domains, capacity, quarter_variables, missing_skills)
        
        roadmap = []
        current_quarter = 1
        
        if disruption_mode == "Stagnation":
            roadmap.append({
                "quarter": 1,
                "skills": [],
                "months": self.decompose_quarter([], 1, "Stagnation")
            })
            current_quarter = 2
        
        if solution:
            for quarter in sorted(solution.keys()):
                if solution[quarter]:
                    roadmap.append({
                        "quarter": current_quarter,
                        "skills": solution[quarter],
                        "months": self.decompose_quarter(solution[quarter], current_quarter)
                    })
                    current_quarter += 1
        
        return roadmap
    
    def decompose_quarter(self, skills, quarter_num, disruption=None):
        """
        Breaks down a Quarter (3 Months) into Month objects with Weekly focus.
        """
        months_data = []
        base_month_idx = (quarter_num - 1) * 3
        
        if disruption == "Stagnation":
            return [
                {"name": f"Month {base_month_idx + i + 1}", "focus": "Recovery & Maintenance", "weeks": ["Rest", "Review Basics", "Light Reading", "Planning"]}
                for i in range(3)
            ]

        count = len(skills)
        for i in range(3):
            if count == 0:
                focus = "Buffer / Review"
                weeks = ["Practice", " Networking", "Apply to jobs", "Mock Interviews"]
            elif count == 1:
                current_skill = skills[0]
                if i < 2:
                    focus = f"Deep Dive: {current_skill['name']}"
                    weeks = [f"{current_skill['name']} Basics", f"{current_skill['name']} Advanced Concepts", "Hands-on Exercises", "Mini-Project"]
                else:
                    focus = f"Capstone: {current_skill['name']}"
                    weeks = ["Project Planning", "Implementation", "Testing & Polish", "Documentation"]
            elif count == 2:
                if i == 0:
                    current_skill = skills[0]
                    focus = f"Focus: {current_skill['name']}"
                    weeks = [f"{current_skill['name']} Syntax", "Core Libraries", "Small Build", "Review"]
                elif i == 1:
                    current_skill = skills[1]
                    focus = f"Focus: {current_skill['name']}"
                    weeks = [f"{current_skill['name']} Basics", "Advanced Logic", "Practice", "Review"]
                else:
                    focus = "Integration & Projects"
                    weeks = [f"Combine {skills[0]['name']} & {skills[1]['name']}", "Build Integrated App", "Refactor Code", "Publish to Github"]
            else:
                idx = i % count
                current_skill = skills[idx]
                focus = f"Sprint: {current_skill['name']}"
                weeks = ["Core Concepts", "Fast-Paced Learning", "Quick Prototype", "Assessment"]
            
            months_data.append({
                "name": f"Month {base_month_idx + i + 1}",
                "focus": focus,
                "weeks": weeks
            })
            
        return months_data

# Create global instance
csp_solver = CSPSolver()