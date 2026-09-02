from flask import Flask, render_template, request, redirect, url_for, jsonify
from logic.data import CAREER_DATABASE, hydrate_from_data_layer
from data_layer.ingestion.migrate_legacy import ensure_legacy_migrated
from logic.reasoning_engine import reasoning_engine
from logic.services import (
    get_all_skills,
    get_careers_by_category,
    list_careers,
    meta_payload,
    run_planner,
    run_recommend,
    run_compare,
    run_simulator,
    run_pivot,
)
from side_hustle_engine import get_side_hustle_recommendations, analyze_specific_hustle
from side_hustle_data import get_all_skills as get_side_hustle_skills

app = Flask(__name__)

# Seed canonical data layer (idempotent) and hydrate legacy engine structures.
ensure_legacy_migrated()
if hydrate_from_data_layer():
    from logic.prolog_engine import prolog_interface

    prolog_interface.careers = CAREER_DATABASE

ALLOWED_ORIGINS = {
    "http://localhost:3000",
    "http://127.0.0.1:3000",
}


@app.after_request
def add_cors_headers(response):
    origin = request.headers.get("Origin")
    if origin in ALLOWED_ORIGINS:
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


@app.route("/api/<path:_any>", methods=["OPTIONS"])
def api_options(_any):
    return ("", 204)


def _parse_form_skills(form) -> dict:
    user_skills = {}
    for key in form:
        if key.startswith("skill_"):
            skill_name = key.replace("skill_", "")
            val = form.get(key)
            if val and int(val) > 0:
                user_skills[skill_name] = int(val)
    return user_skills


def _parse_json_skills(data) -> dict:
    raw = data.get("user_skills") or data.get("skills") or {}
    if isinstance(raw, list):
        return {s: 5 for s in raw if s}
    if isinstance(raw, dict):
        out = {}
        for k, v in raw.items():
            try:
                iv = int(v)
            except (TypeError, ValueError):
                continue
            if iv > 0:
                out[k] = iv
        return out
    return {}


# ---------- HTML (legacy fallback) ----------

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")

    
@app.route("/planner", methods=["GET", "POST"])
def planner():
    all_skills = get_all_skills()
    categories = get_careers_by_category()
    result = None
    user_skills_dict = {}
    selected_career = None

    if request.method == "POST":
        selected_career = request.form.get("career")
        if not selected_career:
            return redirect(url_for("planner"))
        time = float(request.form.get("time", 2))
        pace = request.form.get("pace", "Balanced")
        user_skills_dict = _parse_form_skills(request.form)
        result = run_planner(selected_career, user_skills_dict, time, pace)

    return render_template(
        "planner.html",
                           categories=categories,
                           all_skills=all_skills,
                           user_skills=user_skills_dict,
                           result=result,
        selected_career=selected_career,
    )


@app.route("/recommend", methods=["GET", "POST"])
def recommend():
    result = None
    all_skills = get_all_skills()
    if request.method == "POST":
        user_skills_dict = _parse_form_skills(request.form)
        time_limit = float(request.form.get("time", 2))
        finance_str = request.form.get("finance", "Medium")
        result = run_recommend(user_skills_dict, time_limit, finance_str)
    return render_template("recommend.html", all_skills=all_skills, result=result)


@app.route("/compare", methods=["GET", "POST"])
def compare():
    comparison = None
    if request.method == "POST":
        careers_to_compare = [
            c
            for c in [
                request.form.get("career1"),
                request.form.get("career2"),
                request.form.get("career3"),
            ]
            if c
        ]
        if careers_to_compare:
            comparison = run_compare(careers_to_compare)
    return render_template(
        "compare.html", careers=list_careers(), comparison=comparison
    )


@app.route("/simulator", methods=["GET", "POST"])
def simulator():
    result = None
    selected_career = None
    if request.method == "POST":
        event = request.form.get("event")
        career = request.form.get("career")
        selected_career = career
        result = run_simulator(career, event)
        if result is None:
            return redirect(url_for("simulator"))
    return render_template(
        "simulator.html",
        careers=list_careers(),
        result=result,
        selected_career=selected_career,
    )


@app.route("/pivot", methods=["GET", "POST"])
def pivot():
    result = None
    current_career = None
    if request.method == "POST":
        current_career = request.form.get("current_career")
        try:
            years_exp = float(request.form.get("years", 0))
        except ValueError:
            years_exp = 0.0
        result = run_pivot(current_career, years_exp)
        if result is None:
            return redirect(url_for("pivot"))
    return render_template(
        "pivot.html",
        careers=list_careers(),
        result=result,
        current_career=current_career,
    )


@app.route("/side_hustle", methods=["GET"])
def side_hustle():
    return render_template("side_hustle.html")


# ---------- JSON API (Next.js frontend) ----------

@app.route("/api/meta", methods=["GET"])
def api_meta():
    return jsonify(meta_payload())


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.json or {}
    message = data.get("message", "")
    context = data.get("context", {})
    response_text = reasoning_engine.handle_chat(message, context)
    return jsonify({"response": response_text})


@app.route("/api/planner", methods=["POST"])
def api_planner():
    data = request.json or {}
    career = data.get("career")
    if not career:
        return jsonify({"error": "career is required"}), 400
    user_skills = _parse_json_skills(data)
    time_years = float(data.get("time", data.get("time_years", 2)))
    pace = data.get("pace", "Balanced")
    result = run_planner(career, user_skills, time_years, pace)
    if result is None:
        return jsonify({"error": "Unknown career"}), 404
    return jsonify(result)


@app.route("/api/recommend", methods=["POST"])
def api_recommend():
    data = request.json or {}
    user_skills = _parse_json_skills(data)
    time_limit = float(data.get("time", 2))
    finance = data.get("finance", "Medium")
    result = run_recommend(user_skills, time_limit, finance)
    return jsonify({"tracks": result})


@app.route("/api/compare", methods=["POST"])
def api_compare():
    data = request.json or {}
    careers = data.get("careers") or []
    if not careers:
        careers = [
            c
            for c in [data.get("career1"), data.get("career2"), data.get("career3")]
            if c
        ]
    return jsonify({"comparison": run_compare(careers)})


@app.route("/api/simulator", methods=["POST"])
def api_simulator():
    data = request.json or {}
    career = data.get("career")
    event = data.get("event")
    if not career or not event:
        return jsonify({"error": "career and event are required"}), 400
    result = run_simulator(career, event)
    if result is None:
        return jsonify({"error": "Unknown career"}), 404
    return jsonify(result)


@app.route("/api/pivot", methods=["POST"])
def api_pivot():
    data = request.json or {}
    current_career = data.get("current_career") or data.get("career")
    if not current_career:
        return jsonify({"error": "current_career is required"}), 400
    try:
        years_exp = float(data.get("years", 0))
    except (TypeError, ValueError):
        years_exp = 0.0
    result = run_pivot(current_career, years_exp)
    if result is None:
        return jsonify({"error": "Unknown career"}), 404
    return jsonify({"pivots": result, "current_career": current_career})


@app.route("/api/side-hustle/recommendations", methods=["POST"])
def side_hustle_recommendations():
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        user_skills = data.get("user_skills", [])
        budget = data.get("budget", "free")
        lifestyle = data.get("lifestyle", "one_hour_daily")
        goal = data.get("goal", "quick_cash")

        if not user_skills or not isinstance(user_skills, list):
            return jsonify({"error": "user_skills must be a non-empty list"}), 400
        if budget not in ["free", "low", "mid", "high"]:
            return jsonify({"error": f"Invalid budget: {budget}"}), 400
        if lifestyle not in ["weekend_warrior", "one_hour_daily", "seasonal", "passive"]:
            return jsonify({"error": f"Invalid lifestyle: {lifestyle}"}), 400
        if goal not in ["quick_cash", "skill_building", "high_dividend", "portfolio_builder"]:
            return jsonify({"error": f"Invalid goal: {goal}"}), 400
        
        results = get_side_hustle_recommendations(
            user_skills=user_skills,
            budget=budget,
            lifestyle=lifestyle,
            goal=goal,
        )
        return jsonify(results), 200
    except Exception as e:
        return jsonify({"error": "Internal server error", "message": str(e)}), 500


@app.route("/api/side-hustle/analyze/<hustle_id>", methods=["POST"])
def side_hustle_analyze(hustle_id):
    try:
        data = request.json or {}
        user_skills = data.get("user_skills", [])
        available_hours = data.get("available_hours", 10)
        risk_tolerance = data.get("risk_tolerance", "medium")
        result = analyze_specific_hustle(
            hustle_id=hustle_id,
            user_skills=user_skills,
            available_hours=available_hours,
            risk_tolerance=risk_tolerance,
        )
        if "error" in result:
            return jsonify(result), 404
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": "Internal server error", "message": str(e)}), 500


@app.route("/api/side-hustle/skills", methods=["GET"])
def fetch_skills():
    skills = get_side_hustle_skills()
    return jsonify({"skills": skills})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
