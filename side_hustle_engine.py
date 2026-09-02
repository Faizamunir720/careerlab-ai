"""
Side Hustle Engine - Hybrid Python-Prolog Implementation (v2)
Handles sophisticated semantic matching and rationale generation.
"""

from typing import List, Dict, Any, Set
import os
from side_hustle_data import SIDE_HUSTLES, get_hustle_by_id

# Import the custom Prolog Interpreter
from logic.prolog_engine import simple_prolog

class SideHustleEngine:
    def __init__(self):
        self._initialize_prolog()

    def _initialize_prolog(self):
        """Load the static logic rules into the interpreter."""
        try:
            simple_prolog.clear_kb()
            base_dir = os.path.dirname(os.path.abspath(__file__))
            rules_path = os.path.join(base_dir, 'side_hustle_rules.pl')
            simple_prolog.load_rules_file(rules_path)
            print(f"✓ Side Hustle Logic Loaded.")
        except Exception as e:
            print(f"✗ Error: {e}")

    def normalize_string(self, s: str) -> str:
        """Standardize for Prolog atom compatibility."""
        return s.lower().strip().replace(" ", "_").replace("-", "_").replace("/", "_")

    def get_related_skills(self, skills: List[str]) -> List[str]:
        """Find skills semantically related to the ones the user has."""
        related = set()
        for s in skills:
            s_atom = self.normalize_string(s)
            query = f"get_related({s_atom}, Related)"
            try:
                solutions = list(simple_prolog.query(query))
                for sol in solutions:
                    rel_skill = sol.get('Related')
                    if rel_skill:
                        related.add(rel_skill.replace("_", " ").title())
            except:
                continue
        # Don't suggest skills they already have
        current_titles = [s.title() for s in skills]
        return sorted([r for r in related if r not in current_titles])

    def check_skill_match(self, user_skill: str, req_skill: str) -> bool:
        """Query Prolog for semantic match (exact, direct, or transitive)."""
        u_atom = self.normalize_string(user_skill)
        r_atom = self.normalize_string(req_skill)
        if u_atom == r_atom: return True
        try:
            solutions = list(simple_prolog.query(f"match_skill({u_atom}, {r_atom})"))
            return len(solutions) > 0
        except:
            return False

    def analyze_hustle(
        self,
        hustle_id: str,
        user_skills: List[str],
        user_budget: str = "free",
        user_lifestyle: str = "one_hour_daily",
        user_goal: str = "quick_cash"
    ) -> Dict[str, Any]:
        """Detailed logic analysis for a single hustle."""
        hustle = get_hustle_by_id(hustle_id)
        if not hustle: return {"error": "Not found"}

        # 1. Skill Matching
        req_skills = hustle.get("required_skills", [])
        opt_skills = hustle.get("optional_skills", [])
        
        matched_req = []
        for req in req_skills:
            for u in user_skills:
                if self.check_skill_match(u, req):
                    matched_req.append(req)
                    break
        
        matched_opt = []
        for opt in opt_skills:
            for u in user_skills:
                if self.check_skill_match(u, opt):
                    matched_opt.append(opt)
                    break

        # 2. Logic Scoring
        total_req = len(req_skills)
        match_count = len(matched_req)
        skill_score = (match_count / total_req * 100) if total_req > 0 else 0
        
        # Attribute Matching (Non-binary, but influential)
        attr_score = 100
        reasons = []
        
        # Budget
        budget_map = {"free": 0, "low": 1, "mid": 2, "high": 3}
        h_budget = hustle.get("budget", "free")
        if budget_map[h_budget] > budget_map[user_budget]:
            attr_score -= 30
            reasons.append(f"Requires more budget ({h_budget.title()}) than selected.")
        else:
            reasons.append(f"Fits your {user_budget.title()} budget.")

        # Lifestyle
        if hustle.get("lifestyle") == user_lifestyle:
            attr_score += 10
            reasons.append(f"Perfectly matches a {user_lifestyle.replace('_', ' ').title()} lifestyle.")
        
        # Goal
        if hustle.get("goal") == user_goal:
            attr_score += 10
            reasons.append(f"Aligining with your goal of {user_goal.replace('_', ' ').title()}.")

        # 3. Final Feasibility & Rationale
        final_feasibility = (skill_score * 0.7) + (min(100, attr_score) * 0.3)
        # Bonus for optional skills
        final_feasibility = min(100, final_feasibility + (len(matched_opt) * 4))
        
        # Threshold: if 0 skills match, feasibility is 0 (unless no skills required)
        if total_req > 0 and match_count == 0:
            final_feasibility = 0

        # Construct Rationale
        if match_count > 0:
            rationale = f"Matches because you have {match_count} key skills"
            if len(matched_req) < total_req:
                rationale += f" but you're missing {total_req - match_count} requirements."
            else:
                rationale += " and covers all core requirements!"
        else:
            rationale = "No core skill overlap found yet."

        return {
            "hustle_id": hustle_id,
            "name": hustle["name"],
            "category": hustle["category"],
            "description": hustle["description"],
            "feasibility_score": round(final_feasibility, 1),
            "matched_skills": [s.replace("_", " ").title() for s in matched_req],
            "missing_skills": [s.replace("_", " ").title() for s in req_skills if s not in matched_req],
            "rationale": rationale,
            "logic_insights": reasons,
            "potential_income": hustle["potential_monthly_income"],
            "difficulty": hustle["difficulty"],
            "lifestyle": hustle["lifestyle"],
            "budget": hustle["budget"],
            "goal": hustle["goal"],
            "starter_steps": hustle["starter_steps"]
        }

    def get_recommendations(
        self,
        user_skills: List[str],
        budget: str = "free",
        lifestyle: str = "one_hour_daily",
        goal: str = "quick_cash"
    ) -> Dict[str, Any]:
        """Process results and return sorted list."""
        results = []
        for h in SIDE_HUSTLES:
            analysis = self.analyze_hustle(h["id"], user_skills, budget, lifestyle, goal)
            if analysis["feasibility_score"] > 0:
                results.append(analysis)
        
        results.sort(key=lambda x: x["feasibility_score"], reverse=True)
        
        # Get suggested skills for user to explore
        suggestions = self.get_related_skills(user_skills)
        
        return {
            "recommendations": results[:20],
            "suggestions": suggestions[:10],
            "metadata": {
                "total_count": len(results),
                "query_context": {"budget": budget, "lifestyle": lifestyle, "goal": goal}
            }
        }

# Singleton Instance
_engine = None
def get_engine():
    global _engine
    if _engine is None: _engine = SideHustleEngine()
    return _engine

def get_side_hustle_recommendations(user_skills, budget="free", lifestyle="one_hour_daily", goal="quick_cash"):
    return get_engine().get_recommendations(user_skills, budget, lifestyle, goal)

def analyze_specific_hustle(hustle_id, user_skills, available_hours=10, risk_tolerance="medium"):
    """Public API used by /api/side-hustle/analyze/<id>."""
    lifestyle = "one_hour_daily"
    if available_hours >= 20:
        lifestyle = "weekend_warrior"
    elif available_hours <= 3:
        lifestyle = "passive"

    result = get_engine().analyze_hustle(
        hustle_id=hustle_id,
        user_skills=user_skills or [],
        user_budget="free",
        user_lifestyle=lifestyle,
        user_goal="quick_cash",
    )
    if isinstance(result, dict):
        result["risk_tolerance"] = risk_tolerance
        result["available_hours"] = available_hours
    return result