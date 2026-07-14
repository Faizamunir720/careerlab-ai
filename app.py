
from flask import Flask, render_template, request, redirect, url_for, jsonify
from logic.data import CAREER_DATABASE, get_skill_detail
from logic.prolog_engine import prolog_interface
from logic.csp_solver import csp_solver
from logic.ga_optimizer import path_optimizer
from logic.reasoning_engine import reasoning_engine
from side_hustle_engine import get_side_hustle_recommendations, analyze_specific_hustle
from side_hustle_data import get_all_skills as get_side_hustle_skills


app = Flask(__name__)

# Helpers
def get_all_skills():
    skills = set()
    for c in CAREER_DATABASE.values():
        for s in c['skills'].keys():
            skills.add(s)
    return sorted(list(skills))

def get_careers_by_category():
    cats = {}
    for name, data in CAREER_DATABASE.items():
        c = data.get('category', 'Other')
        if c not in cats: cats[c] = []
        cats[c].append(name)
    return cats

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/api/chat', methods=['POST'])
def api_chat():
    data = request.json
    message = data.get('message', '')
    context = data.get('context', {})
    
    response_text = reasoning_engine.handle_chat(message, context)
    return jsonify({"response": response_text})

@app.route('/planner', methods=['GET', 'POST'])
def planner():
    all_skills = get_all_skills()
    categories = get_careers_by_category()
    result = None
    user_skills_dict = {}
    selected_career = None

    if request.method == 'POST':
        selected_career = request.form.get('career')
        if not selected_career:
            return redirect(url_for('planner'))

        time = float(request.form.get('time', 2))
        pace = request.form.get('pace', 'Balanced')
        
        # Parse skills
        for key in request.form:
            if key.startswith('skill_'):
                skill_name = key.replace('skill_', '')
                val = request.form.get(key)
                if val and int(val) > 0:
                    user_skills_dict[skill_name] = int(val)

        # Logic
        missing = prolog_interface.get_missing_skills(selected_career, user_skills_dict)
        feasibility, rationale = prolog_interface.analyze_feasibility(selected_career, user_skills_dict)
        reasoning = prolog_interface.reason_about_path(selected_career, user_skills_dict, {'time_years': time})
        ideal_roadmap = csp_solver.generate_roadmap(missing, time, pace)
        
        # Get raw tracks
        raw_tracks = path_optimizer.optimize_roadmap(ideal_roadmap, missing, target_career=selected_career)
        
        # Enhance tracks
        detailed_tracks = {}
        for track_name, steps in raw_tracks.items():
            enhanced_steps = []
            for step in steps:
                enhanced_skills = []
                for skill in step['skills']:
                    # Handle skill object vs string
                    skill_name = skill['name'] if isinstance(skill, dict) else skill
                    details = get_skill_detail(skill_name)
                    
                    enhanced_skills.append({
                        "name": skill_name,
                        "course": details.get('course', 'Self-study'),
                        "project": details.get('project', 'Practise')
                    })
                
                enhanced_steps.append({
                    "quarter": step['quarter'],
                    "skills": enhanced_skills,
                    "months": step.get('months', [])
                })
            detailed_tracks[track_name] = enhanced_steps
            
        decision_profile = {
            "career": selected_career,
            "feasibility": feasibility,
            "user_skills": user_skills_dict,
            "missing": missing,
            "time_years": time
        }
        reasoning_logs = reasoning_engine.analyze_planner_decisions(decision_profile)

        result = {
            "career": selected_career,
            "feasibility": feasibility,
            "rationale": rationale,
            "missing": missing,
            "reasoning": reasoning,
            "reasoning_logs": reasoning_logs, 
            "tracks": detailed_tracks,
            "data": CAREER_DATABASE.get(selected_career)
        }

    return render_template('planner.html', 
                           categories=categories,
                           all_skills=all_skills,
                           user_skills=user_skills_dict,
                           result=result,
                           selected_career=selected_career)

@app.route('/recommend', methods=['GET', 'POST'])
def recommend():
    result = None
    all_skills = get_all_skills()
    
    if request.method == 'POST':
        user_skills_dict = {}
        for key in request.form:
            if key.startswith('skill_'):
                skill_name = key.replace('skill_', '')
                val = request.form.get(key)
                if val and int(val) > 0:
                    user_skills_dict[skill_name] = int(val)
        
        time_limit = float(request.form.get('time', 2))
        finance_str = request.form.get('finance', 'Medium')
        
        min_salary = 60000
        if finance_str == 'High': min_salary = 100000
        
        all_candidates = []
        
        # Global Frequency Map for IDF-like weighting
        skill_freq = {}
        for d in CAREER_DATABASE.values():
            for s in d['skills'].keys():
                skill_freq[s] = skill_freq.get(s, 0) + 1
        
        total_careers = len(CAREER_DATABASE)
        
        for name, data in CAREER_DATABASE.items():
            # Discriminative Scoring Logic
            score_acc = 0
            
            # 1. Skill Overlap with "Uniqueness" Boost
            req_skills = data.get('skills', {})
            total_req = len(req_skills)
            weighted_overlap = 0
            max_weight = 0
            matched_unique_skills = []
            
            if total_req > 0:
                for s, details in req_skills.items():
                    imp = details.get('importance', 0.5)
                    
                    # Inverse Document Frequency (IDF) - rarer skills are worth more
                    freq = skill_freq.get(s, 1)
                    rarity_boost = 1.0 + (1.0 - (freq / total_careers)) # 1.0 to 2.0
                    
                    # Core skills boosted
                    w = (2.0 if imp >= 0.8 else 1.0) * rarity_boost
                    max_weight += w
                    
                    if s in user_skills_dict:
                        weighted_overlap += w
                        if rarity_boost > 1.5: matched_unique_skills.append(s)
                
                # Normalize 0-100 for Skill Match
                match_pct = (weighted_overlap / max_weight) * 100 if max_weight > 0 else 0
                
                # EXPONENTIAL BOOST for high matches
                # If you have 80% match, we want that to dominate the salary penalty
                score_acc += match_pct * 1.5 
            
            # 2. Salary Score (Reduced Weight)
            base_sal = data.get('base_salary', 0)
            if base_sal < min_salary:
                score_acc -= 25 # Penalty, but can be overcome by high skill match
            else:
                score_acc += 10 # Small bonus
            
            # 3. Time Feasibility (0-20)
            raw_years = data.get('years_to_entry', 2)
            adjusted_time = raw_years * (1.0 - (match_pct / 120.0))
            adjusted_time = max(0.5, round(adjusted_time, 1))
            
            if adjusted_time > time_limit:
                 score_acc -= 20 # Penalty for being too slow
            else:
                 score_acc += 10
            
            # 4. Job Stats
            score_acc += (data.get('job_probability', 0) * 10)
            
            all_candidates.append({
                "name": name,
                "score": int(match_pct), # Display overlap
                "internal_score": score_acc,
                "salary": base_sal,
                "time": adjusted_time,
                "category": data.get('category', 'General'),
                "reason": f"Shared Skills: {len(matched_unique_skills) if matched_unique_skills else 'General'}",
                "prob": data.get('job_probability', 0)
            })
            
        # Bucketing Logic (Soft)
        all_candidates.sort(key=lambda x: x['internal_score'], reverse=True)
        
        tracks = {
            'Immediate': [],
            'Stretch': [],
            'Safe': []
        }
        
        # Populate buckets with best fit, allowing overlap or fallback
        # Immediate: Best overall score, Low Time
        immediate_pool = [c for c in all_candidates if c['time'] <= time_limit + 0.5]
        immediate_pool.sort(key=lambda x: x['internal_score'], reverse=True)
        tracks['Immediate'] = immediate_pool[:4]
        
        # Stretch: Good Score, High Salary OR High Time
        stretch_pool = [c for c in all_candidates if (c['salary'] > min_salary * 1.2) or (c['time'] > time_limit)]
        # Filter duplicates if needed, or allow them
        stretch_pool = [c for c in stretch_pool if c not in tracks['Immediate']]
        stretch_pool.sort(key=lambda x: x['internal_score'], reverse=True)
        tracks['Stretch'] = stretch_pool[:4]

        # Safe: High Probability OR Lower Barrier
        safe_pool = [c for c in all_candidates if c['prob'] > 0.85]
        safe_pool = [c for c in safe_pool if c not in tracks['Immediate'] and c not in tracks['Stretch']]
        safe_pool.sort(key=lambda x: x['score'], reverse=True) # Sort by ease (overlap)
        tracks['Safe'] = safe_pool[:4]
        
        # Fallback: If any empty, fill from top global candidates
        if not tracks['Immediate']:
            tracks['Immediate'] = all_candidates[:4]
            
        result = tracks

    return render_template('recommend.html', all_skills=all_skills, result=result)

@app.route('/compare', methods=['GET', 'POST'])
def compare():
    comparison = None
    if request.method == 'POST':
        c1 = request.form.get('career1')
        c2 = request.form.get('career2')
        c3 = request.form.get('career3')
        
        careers_to_compare = [c for c in [c1, c2, c3] if c]
        
        if careers_to_compare:
            comparison = []
            for c in careers_to_compare:
                if c in CAREER_DATABASE:
                    d = CAREER_DATABASE[c]
                    all_skills = d.get('skills', {})
                    
                    core_skills = [s for s, det in all_skills.items() if det.get('importance', 0) >= 0.8]
                    other_skills = [s for s, det in all_skills.items() if det.get('importance', 0) < 0.8]
                    
                    low, high = d.get('salary_range', (d.get('base_salary',0), d.get('base_salary',0)))
                    
                    comparison.append({
                        "name": c,
                        "description": d.get('description', 'No description available.'),
                        "salary": f"${low//1000}k - ${high//1000}k",
                        "base_salary_raw": d.get('base_salary', 0),
                        "prob": d.get('job_probability', 0),
                        "stress": d.get('stress_level', 5),
                        "automation": d.get('automation_risk', 0),
                        "trend": d.get('market_trend', 'Stable'),
                        "learning_curve": d.get('learning_curve', 'Moderate'),
                        "remote": d.get('remote_friendliness', 0.5),
                        "min_years": d.get('years_to_entry', 2),
                        "core_skills": core_skills[:5],
                        "other_skills": len(other_skills)
                    })
    
    return render_template('compare.html', careers=sorted(CAREER_DATABASE.keys()), comparison=comparison)

@app.route('/simulator', methods=['GET', 'POST'])
def simulator():
    result = None
    selected_career = None
    if request.method == 'POST':
        event = request.form.get('event')
        career = request.form.get('career')
        selected_career = career
        
        d = CAREER_DATABASE.get(career)
        if not d:
             return redirect(url_for('simulator'))

        all_skills = list(d['skills'].keys())
        
        # --- BASELINE ---
        base_quarters = 8
        base_feasibility = 90
        
        disruption_mode = "Standard"
        actions = []
        message = ""
        category = "General"
        
        # Metrics
        quarters_added = 0
        feasibility_drop = 0
        
        # --- DISRUPTION LOGIC ---
        
        # 1. TIME DISRUPTIONS
        if event == "Failed_Subject":
            category = "Time Constraint"
            quarters_added = 2 # +6 months
            message = "Failing a core subject delays prerequisite chains. You must retake the module."
            actions = ["Re-enroll immediately", "Hire a tutor for this specific module"]
            disruption_mode = "Delayed"

        elif event == "Health_Break":
            category = "Time Constraint"
            quarters_added = 3 # +9 months average
            message = "A necessary health break pauses all progress. Health comes first."
            actions = ["Pause all new learning", "Maintain one key skill via light reading"]
            disruption_mode = "Paused"

        # 2. CAPACITY DISRUPTIONS
        elif event == "Burnout":
            category = "Capacity Constraint"
            feasibility_drop = 25 # High impact
            quarters_added = 1
            message = "Cognitive overload. You cannot maintain the current pace without quitting."
            actions = ["Reduce daily load by 50%", "Switch to 'Low Intensity' track"]
            disruption_mode = "Reduced_Capacity"

        elif event == "Part_Time_Job":
            category = "Capacity Constraint"
            quarters_added = 4 # +1 year basically
            message = "Working part-time halves your available study hours."
            actions = ["Extend timeline to 3+ years", "Focus on practical skills first for work"]
            disruption_mode = "Part_Time"

        # 3. FINANCIAL DISRUPTIONS
        elif event == "Budget_Cut":
            category = "Financial Constraint"
            feasibility_drop = 10 
            message = "Loss of funding. Paid certifications and bootcamps are now inaccessible."
            actions = ["Switch to Free/Open Source resources", "Apply for scholarship"]
            
        # 4. MARKET DISRUPTIONS
        elif event == "Hiring_Freeze":
            category = "Market Constraint"
            feasibility_drop = 15
            quarters_added = 2 # Takes longer to find a job
            message = "Market saturation. Even if skilled, entry will take longer."
            actions = ["Build a distinct portfolio project", "Network heavily (referrals only)"]
            
        elif event == "Automation_Risk":
            risk = d.get('automation_risk', 0)
            if risk > 0.4:
                category = "Market Constraint"
                feasibility_drop = 40
                message = f"High Risk ({int(risk*100)}%). AI is actively replacing entry-level tasks here."
                actions = ["Pivot to AI-adjacent management", "Focus on complex, non-routine skills"]
            else:
                category = "Minor Factor"
                feasibility_drop = 5
                message = "Automation is present but manageable for this role."
                actions = ["Learn AI tools as a productivity booster"]
                
        # --- CALCULATIONS ---
        final_feasibility = max(0, base_feasibility - feasibility_drop)
        final_quarters = base_quarters + quarters_added
        
        risk_label = "Low"
        if final_feasibility < 60: risk_label = "High"
        elif final_feasibility < 80: risk_label = "Moderate"
        
        adapted_roadmap = csp_solver.generate_roadmap(all_skills, 2, 'Balanced', disruption_mode=disruption_mode)
        
        result = {
            "event": event.replace('_', ' '),
            "category": category,
            "message": message,
            "risk_label": risk_label,
            "before": {
                "feasibility": base_feasibility,
                "timeline": f"{base_quarters} Qtrs"
            },
            "after": {
                "feasibility": final_feasibility,
                "timeline": f"{final_quarters} Qtrs"
            },
            "delta": {
                "feasibility_drop": feasibility_drop,
                "time_added": quarters_added
            },
            "actions": actions,
            "adapted_roadmap": adapted_roadmap
        }

    return render_template('simulator.html', careers=sorted(CAREER_DATABASE.keys()), result=result, selected_career=selected_career)

@app.route('/pivot', methods=['GET', 'POST'])
def pivot():
    result = None
    current_career = None
    if request.method == 'POST':
        current_career = request.form.get('current_career')
        try:
            years_exp = float(request.form.get('years', 0))
        except ValueError:
            years_exp = 0.0
        
        current_data = CAREER_DATABASE.get(current_career)
        if not current_data:
            return redirect(url_for('pivot'))

        current_skills = current_data.get('skills', {})
        current_industry = current_data.get('category', 'General')
        
        # --- PROLOG INTEGRATION ---
        from logic.prolog_engine import simple_prolog
        import os

        # Initialize Prolog (Perform once broadly, but here for safety in this scope)
        try:
            simple_prolog.clear_kb() # Reset to avoid duplicates on reload
            base_dir = os.path.dirname(os.path.abspath(__file__))
            rules_path = os.path.join(base_dir, 'logic', 'rules.pl')
            simple_prolog.load_rules_file(rules_path)
            
            # FACTS ARE NOW LOADED STATICALLY FROM rules.pl
            # This demonstrates strict reliance on the Prolog Knowledge Base file.
            # Dynamic loading is disabled to verify the rules.pl integrity.
            """
            for c_name, c_data in CAREER_DATABASE.items():
                c_slug = c_name.lower().replace(' ', '_').replace('/', '_').replace('-', '_') # quick slugify
                for s_name in c_data.get('skills', {}):
                    s_slug = s_name.lower().replace(' ', '_').replace('/', '_')
                    simple_prolog.add_fact('requires', c_slug, s_slug)
            """
        except Exception as e:
            print(f"Prolog Init Error: {e}")

        pivots = []
        for name, data in CAREER_DATABASE.items():
            if name == current_career: continue
            
            # Slugify names for Prolog Query
            curr_slug = current_career.lower().replace(' ', '_').replace('/', '_').replace('-', '_')
            target_slug = name.lower().replace(' ', '_').replace('/', '_').replace('-', '_')

            # PROLOG VALIDATION
            # Check if pivot_option(current, target) is true according to rules.pl
            # Rule: pivot_option(C1, C2) :- requires(C1, S), requires(C2, S), C1 \= C2.
            is_prolog_verified = False
            try:
                solutions = list(simple_prolog.query(f"pivot_option({curr_slug}, {target_slug})"))
                if len(solutions) > 0:
                    is_prolog_verified = True
            except Exception as e:
                # Fallback if query fails
                pass
            
            target_skills = data.get('skills', {})
            target_industry = data.get('category', 'General')
            
            overlap_score = 0
            max_possible_score = 0
            
            shared_cnt = 0
            core_overlap_cnt = 0
            transferable_list = []
            
            for skill, details in target_skills.items():
                importance = details.get('importance', 0.5)
                weight = 1.0 if importance >= 0.7 else 0.5
                max_possible_score += weight
                
                if skill in current_skills:
                    overlap_score += weight
                    shared_cnt += 1
                    transferable_list.append(skill)
                    if weight == 1.0:
                        core_overlap_cnt += 1
            
            if overlap_score == 0: continue
            if max_possible_score == 0: continue
            
            raw_match_pct = (overlap_score / max_possible_score)
            exp_mult = 1.0 + min(years_exp / 10.0, 0.3)
            final_score = (raw_match_pct * 100) * exp_mult
            
            if current_industry == target_industry:
                final_score += 15
                
            target_core_count = sum(1 for s in target_skills.values() if s.get('importance', 0.5) >= 0.7)
            core_overlap_pct = 0
            
            if target_core_count > 0:
                core_overlap_pct = core_overlap_cnt / target_core_count
            else:
                core_overlap_pct = raw_match_pct
            
            difficulty = "Moderate Pivot"
            risk_label = "Low"
            
            if core_overlap_pct < 0.3:
                difficulty = "High Risk"
                risk_label = "High"
                final_score -= 20
            elif core_overlap_pct > 0.7:
                difficulty = "Easy Transition"
            
            final_score = min(100, max(0, int(final_score)))
            salary_diff = data.get('base_salary', 0) - current_data.get('base_salary', 0)
            
            explanation = f"This path reuses <b>{int(core_overlap_pct*100)}%</b> of your core skills"
            if len(transferable_list) > 0:
                    explanation += f", such as <b>{', '.join(transferable_list[:2])}</b>."
            else:
                explanation += "."

            pivots.append({
                "name": name,
                "score": final_score,
                "difficulty": difficulty,
                "risk_label": risk_label,
                "transferable": transferable_list[:5],
                "salary_diff": salary_diff,
                "explanation": explanation,
                "prolog_verified": is_prolog_verified
            })
        
        pivots.sort(key=lambda x: x['score'], reverse=True)
        result = pivots[:8] 

    return render_template('pivot.html', careers=sorted(CAREER_DATABASE.keys()), result=result, current_career=current_career)

@app.route('/side_hustle', methods=['GET'])
def side_hustle():
    """Side Hustle Assistant - Main page"""
    return render_template('side_hustle.html')


@app.route('/api/side-hustle/recommendations', methods=['POST'])
def side_hustle_recommendations():
    """API endpoint for getting personalized side hustle recommendations"""
    try:
        data = request.json
        
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        user_skills = data.get('user_skills', [])
        budget = data.get('budget', 'free')
        lifestyle = data.get('lifestyle', 'one_hour_daily')
        goal = data.get('goal', 'quick_cash')
        
        # Validate inputs
        if not user_skills or not isinstance(user_skills, list):
            return jsonify({"error": "user_skills must be a non-empty list"}), 400
        
        if budget not in ['free', 'low', 'mid', 'high']:
            return jsonify({"error": f"Invalid budget: {budget}"}), 400
            
        if lifestyle not in ['weekend_warrior', 'one_hour_daily', 'seasonal', 'passive']:
            return jsonify({"error": f"Invalid lifestyle: {lifestyle}"}), 400
            
        if goal not in ['quick_cash', 'skill_building', 'high_dividend', 'portfolio_builder']:
            return jsonify({"error": f"Invalid goal: {goal}"}), 400
        
        # Get recommendations from engine
        results = get_side_hustle_recommendations(
            user_skills=user_skills,
            budget=budget,
            lifestyle=lifestyle,
            goal=goal
        )
        
        return jsonify(results), 200
        
    except Exception as e:
        return jsonify({
            "error": "Internal server error",
            "message": str(e)
        }), 500


@app.route('/api/side-hustle/analyze/<hustle_id>', methods=['POST'])
def side_hustle_analyze(hustle_id):
    """API endpoint for analyzing a specific side hustle"""
    try:
        data = request.json
        
        user_skills = data.get('user_skills', [])
        available_hours = data.get('available_hours', 10)
        risk_tolerance = data.get('risk_tolerance', 'medium')
        
        result = analyze_specific_hustle(
            hustle_id=hustle_id,
            user_skills=user_skills,
            available_hours=available_hours,
            risk_tolerance=risk_tolerance
        )
        
        if "error" in result:
            return jsonify(result), 404
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({
            "error": "Internal server error",
            "message": str(e)
        }), 500

@app.route('/api/side-hustle/skills', methods=['GET'])
def fetch_skills():
    """Return all unique skills for dropdown"""
    skills = get_side_hustle_skills()
    return jsonify({"skills": skills})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
