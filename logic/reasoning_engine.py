
from logic.data import CAREER_DATABASE, SKILL_DETAILS
import re
import random

class ReasoningEngine:
    """
    Advanced Reasoning Assistant for CAREERLAB-AI.
    Uses pattern matching and Knowledge Base lookups to simulate an intelligent career coach.
    """

    def __init__(self):
        self.greetings = ["Hello! I'm your Career Architect. How can I assist you today?", "Hi there! Ready to optimize your career path?", "Greetings. ask me about any career or skill."]
        self.fallback = [
            "I'm not sure specifically, but I can help you analyze career risks or find learning resources.",
            "Could you rephrase that? I'm best at explaining career logic, skills, and feasibility.",
            "I didn't quite catch that. Try asking 'Why is Data Scientist risky?' or 'How do I learn Python?'"
        ]

    def analyze_planner_decisions(self, profile):
        """
        Active analysis of the generated plan.
        Returns a list of specific reasoning logs.
        """
        logs = []
        career_name = profile.get('career')
        score = profile.get('feasibility', 0)
        user_skills = profile.get('user_skills', {})
        missing = profile.get('missing', [])
        
        career_data = CAREER_DATABASE.get(career_name, {})
        
        # 1. Math/Core checks
        math_skills = ['Linear Algebra', 'Calculus', 'Statistics']
        math_score = sum([user_skills.get(s, 0) for s in math_skills]) / 3
        
        if career_name and ("AI" in career_name or "Data" in career_name):
            if math_score < 5:
                logs.append(f"❌ **Research Scientist Track** logic: Average Math proficiency ({math_score:.1f}/10) is below threshold (7.0).")
                logs.append("⚠️ **Strategy Adjustment:** Ideal Path downgraded to 'Foundational Mode' to prioritize missing Math basics.")
            else:
                logs.append("✅ **Research Track** included due to strong Math foundation.")

        # 2. Risk Logic (Automation & Feasibility)
        risk = career_data.get('automation_risk', 0)
        if risk > 0.4:
            logs.append(f"⚠️ **Market Caution:** This role has a {int(risk*100)}% Automation Risk. The roadmap emphasizes high-value creative/strategic skills to future-proof you.")

        if score < 50:
            logs.append(f"⚠️ **Feasibility Warning:** A {score}% match indicates a 'High Assessment' gap. Compressing the timeline increases failure probability.")
        
        # 3. Backup Logic
        logs.append("ℹ️ **Backup Path** generated focusing on 'Python' and transferrable skills (Transfer Factor: 0.8).")

        # 4. Time
        user_years = profile.get('time_years', 2)
        required_years = career_data.get('years_to_entry', 2)
        if user_years < required_years:
             logs.append(f"⛔ **Timeline Warning:** {user_years} years is aggressive. Historic data suggests {required_years} years is standard for this role.")

        return logs

    def handle_chat(self, message, context={}):
        """
        Main Chatbot Entry Point.
        """
        msg = message.lower()

        # 1. Greetings
        if any(x in msg for x in ['hi', 'hello', 'hey', 'start', 'greetings']):
            return random.choice(self.greetings)

        # 2. Contextual "Why" (Planner Just Ran)
        if ("why" in msg or "explain" in msg or "reason" in msg) and context.get("last_career"):
            return self._explain_planner_context(msg, context)

        # 3. Specific Career Query (Fuzzy Match)
        for career_name in CAREER_DATABASE.keys():
            if career_name.lower() in msg:
                return self._explain_specific_career(career_name, msg)

        # 4. Specific Skill Query
        for skill_name in SKILL_DETAILS.keys():
            if skill_name.lower() in msg:
                return self._explain_specific_skill(skill_name)
        
        # 5. General Advice
        if any(x in msg for x in ["resume", "cv", "application"]):
            return "For tech roles, focus on 'Projects' over 'Summary'. Use the STAR method (Situation, Task, Action, Result)."
        if any(x in msg for x in ["negotiate", "salary", "comp", "pay"]):
            return "Always negotiate base salary. For entry-level, aim for the 50th percentile. Check levels.fyi only for big tech; use Glassdoor for others."
        if any(x in msg for x in ["burnout", "stress", "tired"]):
            return "Burnout is real. Our 'Feasible Track' limits cognitive load to 2 skills per quarter."
        if any(x in msg for x in ["interview", "hiring"]):
             return "Technical interviews normally cover Algorithms (LeetCode) and System Design. Our 'Project' phase helps build stories for behavioral rounds."

        # 6. Usage Help
        if "planner" in msg:
            return "To use the **Planner**, go to the 'Configuration' panel. Select a Target Role, set your Timeline, and rate your skills."
        if "compare" in msg:
            return "The **Compare** tool visualizes Salary, Job Probability, and Stress Levels side-by-side."
        if "pivot" in msg:
            return "The **Pivot** simulator helps you leverage your existing experience to find overlapping tech careers."
        if "how to" in msg or "help" in msg:
            return "I can help you navigate! Ask about **Planner**, **Compare**, **Pivot**, or specific careers like 'Data Scientist'."

        return random.choice(self.fallback)

    def _explain_planner_context(self, msg, context):
        career = context.get('last_career', 'your target role')
        score = context.get('last_score', 0)
        
        if "risk" in msg or "low" in msg or "fail" in msg:
            if score < 50:
                return f"I flagged **{career}** as High Risk because you are missing critical foundational skills. Trying to rush may lead to burnout."
            return f"**{career}** isn't too risky (Score: {score}%), but the 'Fast Track' option increases intensity."
        
        if "backup" in msg:
             return "The **Backup Path** strips away specialized domains and focuses on high-demand fundamentals like Python and SQL."

        return f"Regarding **{career}**: You are a **{score}% match**. I generated the path based on topological sorting of prerequisites."

    def _explain_specific_career(self, career_name, msg):
        data = CAREER_DATABASE[career_name]
        
        if any(x in msg for x in ["salary", "money", "pay", "income"]):
            low, high = data.get('salary_range', (0,0))
            return f"The base salary for **{career_name}** typically ranges from **${low:,}** to **${high:,}**. Senior roles exceed this."
        
        if any(x in msg for x in ["stress", "pressure", "balance"]):
            return f"**{career_name}** has a stress level of **{data['stress_level']}/10**. {self._stress_comment(data['stress_level'])}"
        
        if "automation" in msg or "ai" in msg:
            risk = data.get('automation_risk', 0)
            return f"**{career_name}** has a **{int(risk*100)}%** automation risk. {self._automation_comment(risk)}"
            
        skills_list = list(data['skills'].keys())[:4]
        return f"**{career_name}** is a {data.get('category','')} role. Key skills: {', '.join(skills_list)}. {data['description']}"

    def _explain_specific_skill(self, skill_name):
        detail = SKILL_DETAILS[skill_name]
        return f"To master **{skill_name}**: \n\n📚 **Course:** {detail.get('course', 'N/A')}\n🛠️ **Project:** {detail.get('project', 'N/A')}\n⏳ **Avg Time:** {detail.get('avg_learning_months', 2)} months."

    def _stress_comment(self, level):
        if level >= 8: return "It's a high-pressure environment ensuring critical systems/deadlines."
        if level >= 6: return "It requires focus but offers decent work-life balance."
        return "It is generally considered a lower-stress, creative field."

    def _automation_comment(self, risk):
        if risk > 0.6: return "Tasks in this field are highly repetitive and vulnerable to AI. Focus on strategy."
        if risk > 0.3: return "AI will augment this role. Learn to use AI tools to stay competitive."
        return "This role requires complex human reasoning and is relatively safe from full automation."

reasoning_engine = ReasoningEngine()
