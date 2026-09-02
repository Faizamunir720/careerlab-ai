"""Shared business logic for HTML views and JSON API."""
from __future__ import annotations

import os
from typing import Any, Dict, List, Optional

from logic.data import CAREER_DATABASE, get_skill_detail, hydrate_from_data_layer
from data_layer.legacy_adapter import database_is_seeded, get_all_canonical_skills
from logic.prolog_engine import prolog_interface, simple_prolog
from logic.csp_solver import csp_solver
from logic.ga_optimizer import path_optimizer
from logic.reasoning_engine import reasoning_engine


def get_all_skills() -> List[str]:
    if database_is_seeded():
        return get_all_canonical_skills()
    skills = set()
    for c in CAREER_DATABASE.values():
        for s in c["skills"].keys():
            skills.add(s)
    return sorted(list(skills))


def get_careers_by_category() -> Dict[str, List[str]]:
    cats: Dict[str, List[str]] = {}
    for name, data in CAREER_DATABASE.items():
        c = data.get("category", "Other")
        cats.setdefault(c, []).append(name)
    return cats


def list_careers() -> List[str]:
    return sorted(CAREER_DATABASE.keys())


def meta_payload() -> Dict[str, Any]:
    return {
        "skills": get_all_skills(),
        "careers": list_careers(),
        "categories": get_careers_by_category(),
    }


def run_planner(
    career: str,
    user_skills: Dict[str, int],
    time_years: float = 2.0,
    pace: str = "Balanced",
) -> Optional[Dict[str, Any]]:
    if not career or career not in CAREER_DATABASE:
        return None

    missing = prolog_interface.get_missing_skills(career, user_skills)
    feasibility, rationale = prolog_interface.analyze_feasibility(
        career, user_skills, time_years
    )
    reasoning = prolog_interface.reason_about_path(
        career, user_skills, {"time_years": time_years}
    )
    ideal_roadmap = csp_solver.generate_roadmap(missing, time_years, pace)
    raw_tracks = path_optimizer.optimize_roadmap(
        ideal_roadmap, missing, target_career=career
    )

    detailed_tracks = {}
    for track_name, steps in raw_tracks.items():
        enhanced_steps = []
        for step in steps:
            enhanced_skills = []
            for skill in step["skills"]:
                skill_name = skill["name"] if isinstance(skill, dict) else skill
                details = get_skill_detail(skill_name)
                enhanced_skills.append(
                    {
                        "name": skill_name,
                        "course": details.get("course", "Self-study"),
                        "project": details.get("project", "Practise"),
                    }
                )
            enhanced_steps.append(
                {
                    "quarter": step["quarter"],
                    "skills": enhanced_skills,
                    "months": step.get("months", []),
                }
            )
        detailed_tracks[track_name] = enhanced_steps

    decision_profile = {
        "career": career,
        "feasibility": feasibility,
        "user_skills": user_skills,
        "missing": missing,
        "time_years": time_years,
    }
    reasoning_logs = reasoning_engine.analyze_planner_decisions(decision_profile)

    career_data = CAREER_DATABASE.get(career, {})
    # Make JSON-safe (tuples etc.)
    safe_data = {
        k: (list(v) if isinstance(v, tuple) else v)
        for k, v in career_data.items()
        if k != "skills"
    }
    safe_data["skills"] = career_data.get("skills", {})

    return {
        "career": career,
        "feasibility": feasibility,
        "rationale": rationale,
        "missing": missing,
        "reasoning": reasoning,
        "reasoning_logs": reasoning_logs,
        "tracks": detailed_tracks,
        "data": safe_data,
    }


def run_recommend(
    user_skills: Dict[str, int],
    time_limit: float = 2.0,
    finance: str = "Medium",
) -> Dict[str, List[Dict[str, Any]]]:
    min_salary = 100000 if finance == "High" else 60000

    skill_freq: Dict[str, int] = {}
    for d in CAREER_DATABASE.values():
        for s in d["skills"].keys():
            skill_freq[s] = skill_freq.get(s, 0) + 1

    total_careers = len(CAREER_DATABASE)
    all_candidates = []

    for name, data in CAREER_DATABASE.items():
        score_acc = 0
        req_skills = data.get("skills", {})
        total_req = len(req_skills)
        weighted_overlap = 0
        max_weight = 0
        matched_unique_skills = []
        match_pct = 0

        if total_req > 0:
            for s, details in req_skills.items():
                imp = details.get("importance", 0.5)
                freq = skill_freq.get(s, 1)
                rarity_boost = 1.0 + (1.0 - (freq / total_careers))
                w = (2.0 if imp >= 0.8 else 1.0) * rarity_boost
                max_weight += w
                if s in user_skills:
                    weighted_overlap += w
                    if rarity_boost > 1.5:
                        matched_unique_skills.append(s)

            match_pct = (weighted_overlap / max_weight) * 100 if max_weight > 0 else 0
            score_acc += match_pct * 1.5

        base_sal = data.get("base_salary", 0)
        if base_sal < min_salary:
            score_acc -= 25
        else:
            score_acc += 10

        raw_years = data.get("years_to_entry", 2)
        adjusted_time = raw_years * (1.0 - (match_pct / 120.0))
        adjusted_time = max(0.5, round(adjusted_time, 1))

        if adjusted_time > time_limit:
            score_acc -= 20
        else:
            score_acc += 10

        score_acc += data.get("job_probability", 0) * 10

        all_candidates.append(
            {
                "name": name,
                "score": int(match_pct),
                "internal_score": score_acc,
                "salary": base_sal,
                "time": adjusted_time,
                "category": data.get("category", "General"),
                "reason": f"Shared Skills: {len(matched_unique_skills) if matched_unique_skills else 'General'}",
                "prob": data.get("job_probability", 0),
            }
        )

    all_candidates.sort(key=lambda x: x["internal_score"], reverse=True)

    tracks: Dict[str, List] = {"Immediate": [], "Stretch": [], "Safe": []}

    immediate_pool = [c for c in all_candidates if c["time"] <= time_limit + 0.5]
    immediate_pool.sort(key=lambda x: x["internal_score"], reverse=True)
    tracks["Immediate"] = immediate_pool[:4]

    stretch_pool = [
        c
        for c in all_candidates
        if (c["salary"] > min_salary * 1.2) or (c["time"] > time_limit)
    ]
    stretch_pool = [c for c in stretch_pool if c not in tracks["Immediate"]]
    stretch_pool.sort(key=lambda x: x["internal_score"], reverse=True)
    tracks["Stretch"] = stretch_pool[:4]

    safe_pool = [c for c in all_candidates if c["prob"] > 0.85]
    safe_pool = [
        c
        for c in safe_pool
        if c not in tracks["Immediate"] and c not in tracks["Stretch"]
    ]
    safe_pool.sort(key=lambda x: x["score"], reverse=True)
    tracks["Safe"] = safe_pool[:4]

    if not tracks["Immediate"]:
        tracks["Immediate"] = all_candidates[:4]

    return tracks


def run_compare(careers: List[str]) -> List[Dict[str, Any]]:
    comparison = []
    for c in careers:
        if c not in CAREER_DATABASE:
            continue
        d = CAREER_DATABASE[c]
        all_skills = d.get("skills", {})
        core_skills = [
            s for s, det in all_skills.items() if det.get("importance", 0) >= 0.8
        ]
        other_skills = [
            s for s, det in all_skills.items() if det.get("importance", 0) < 0.8
        ]
        low, high = d.get(
            "salary_range", (d.get("base_salary", 0), d.get("base_salary", 0))
        )
        comparison.append(
            {
                "name": c,
                "description": d.get("description", "No description available."),
                "salary": f"${low // 1000}k - ${high // 1000}k",
                "base_salary_raw": d.get("base_salary", 0),
                "prob": d.get("job_probability", 0),
                "stress": d.get("stress_level", 5),
                "automation": d.get("automation_risk", 0),
                "trend": d.get("market_trend", "Stable"),
                "learning_curve": d.get("learning_curve", "Moderate"),
                "remote": d.get("remote_friendliness", 0.5),
                "min_years": d.get("years_to_entry", 2),
                "core_skills": core_skills[:5],
                "other_skills": len(other_skills),
            }
        )
    return comparison


def run_simulator(career: str, event: str) -> Optional[Dict[str, Any]]:
    d = CAREER_DATABASE.get(career)
    if not d:
        return None

    all_skills = list(d["skills"].keys())
    base_quarters = 8
    base_feasibility = 90
    disruption_mode = "Standard"
    actions: List[str] = []
    message = ""
    category = "General"
    quarters_added = 0
    feasibility_drop = 0

    if event == "Failed_Subject":
        category = "Time Constraint"
        quarters_added = 2
        message = "Failing a core subject delays prerequisite chains. You must retake the module."
        actions = ["Re-enroll immediately", "Hire a tutor for this specific module"]
        disruption_mode = "Delayed"
    elif event == "Health_Break":
        category = "Time Constraint"
        quarters_added = 3
        message = "A necessary health break pauses all progress. Health comes first."
        actions = ["Pause all new learning", "Maintain one key skill via light reading"]
        disruption_mode = "Paused"
    elif event == "Burnout":
        category = "Capacity Constraint"
        feasibility_drop = 25
        quarters_added = 1
        message = "Cognitive overload. You cannot maintain the current pace without quitting."
        actions = ["Reduce daily load by 50%", "Switch to 'Low Intensity' track"]
        disruption_mode = "Reduced_Capacity"
    elif event == "Part_Time_Job":
        category = "Capacity Constraint"
        quarters_added = 4
        message = "Working part-time halves your available study hours."
        actions = ["Extend timeline to 3+ years", "Focus on practical skills first for work"]
        disruption_mode = "Part_Time"
    elif event == "Budget_Cut":
        category = "Financial Constraint"
        feasibility_drop = 10
        message = "Loss of funding. Paid certifications and bootcamps are now inaccessible."
        actions = ["Switch to Free/Open Source resources", "Apply for scholarship"]
    elif event == "Hiring_Freeze":
        category = "Market Constraint"
        feasibility_drop = 15
        quarters_added = 2
        message = "Market saturation. Even if skilled, entry will take longer."
        actions = ["Build a distinct portfolio project", "Network heavily (referrals only)"]
    elif event == "Automation_Risk":
        risk = d.get("automation_risk", 0)
        if risk > 0.4:
            category = "Market Constraint"
            feasibility_drop = 40
            message = f"High Risk ({int(risk * 100)}%). AI is actively replacing entry-level tasks here."
            actions = ["Pivot to AI-adjacent management", "Focus on complex, non-routine skills"]
        else:
            category = "Minor Factor"
            feasibility_drop = 5
            message = "Automation is present but manageable for this role."
            actions = ["Learn AI tools as a productivity booster"]

    final_feasibility = max(0, base_feasibility - feasibility_drop)
    final_quarters = base_quarters + quarters_added

    risk_label = "Low"
    if final_feasibility < 60:
        risk_label = "High"
    elif final_feasibility < 80:
        risk_label = "Moderate"

    adapted_roadmap = csp_solver.generate_roadmap(
        all_skills, 2, "Balanced", disruption_mode=disruption_mode
    )

    return {
        "event": event.replace("_", " "),
        "category": category,
        "message": message,
        "risk_label": risk_label,
        "before": {"feasibility": base_feasibility, "timeline": f"{base_quarters} Qtrs"},
        "after": {"feasibility": final_feasibility, "timeline": f"{final_quarters} Qtrs"},
        "delta": {"feasibility_drop": feasibility_drop, "time_added": quarters_added},
        "actions": actions,
        "adapted_roadmap": adapted_roadmap,
    }


def run_pivot(current_career: str, years_exp: float = 0.0) -> Optional[List[Dict[str, Any]]]:
    current_data = CAREER_DATABASE.get(current_career)
    if not current_data:
        return None

    current_skills = current_data.get("skills", {})
    current_industry = current_data.get("category", "General")

    try:
        simple_prolog.clear_kb()
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        rules_path = os.path.join(base_dir, "logic", "rules.pl")
        simple_prolog.load_rules_file(rules_path)
    except Exception as e:
        print(f"Prolog Init Error: {e}")

    pivots = []
    for name, data in CAREER_DATABASE.items():
        if name == current_career:
            continue

        curr_slug = (
            current_career.lower()
            .replace(" ", "_")
            .replace("/", "_")
            .replace("-", "_")
        )
        target_slug = name.lower().replace(" ", "_").replace("/", "_").replace("-", "_")

        is_prolog_verified = False
        try:
            solutions = list(
                simple_prolog.query(f"pivot_option({curr_slug}, {target_slug})")
            )
            if len(solutions) > 0:
                is_prolog_verified = True
        except Exception:
            pass

        target_skills = data.get("skills", {})
        target_industry = data.get("category", "General")

        overlap_score = 0
        max_possible_score = 0
        core_overlap_cnt = 0
        transferable_list = []

        for skill, details in target_skills.items():
            importance = details.get("importance", 0.5)
            weight = 1.0 if importance >= 0.7 else 0.5
            max_possible_score += weight
            if skill in current_skills:
                overlap_score += weight
                transferable_list.append(skill)
                if weight == 1.0:
                    core_overlap_cnt += 1

        if overlap_score == 0 or max_possible_score == 0:
            continue

        raw_match_pct = overlap_score / max_possible_score
        exp_mult = 1.0 + min(years_exp / 10.0, 0.3)
        final_score = (raw_match_pct * 100) * exp_mult

        if current_industry == target_industry:
            final_score += 15

        target_core_count = sum(
            1 for s in target_skills.values() if s.get("importance", 0.5) >= 0.7
        )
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
        salary_diff = data.get("base_salary", 0) - current_data.get("base_salary", 0)

        explanation = (
            f"This path reuses <b>{int(core_overlap_pct * 100)}%</b> of your core skills"
        )
        if transferable_list:
            explanation += f", such as <b>{', '.join(transferable_list[:2])}</b>."
        else:
            explanation += "."

        pivots.append(
            {
                "name": name,
                "score": final_score,
                "difficulty": difficulty,
                "risk_label": risk_label,
                "transferable": transferable_list[:5],
                "salary_diff": salary_diff,
                "explanation": explanation,
                "prolog_verified": is_prolog_verified,
            }
        )

    pivots.sort(key=lambda x: x["score"], reverse=True)
    return pivots[:8]
