import os
import json
import time
import random
from flask import Flask, render_template, request, jsonify, session
import anthropic
from cases import CASES

app = Flask(__name__)
app.secret_key = "casey-bcg-practice-2024"

def get_client():
    key = os.environ.get("ANTHROPIC_API_KEY", "")
    if not key:
        raise ValueError("ANTHROPIC_API_KEY environment variable not set.")
    return anthropic.Anthropic(api_key=key)


SHORT_ANSWER_RUBRIC_PROMPT = """You are a senior BCG consultant grading one short-answer response in a case interview.

Question: {question}

Candidate's answer: {answer}

Grading rubric (what a strong answer looks like):
{rubric}

Score this response on a 0–10 scale. Be honest and calibrated.
- 9–10: Exceptional. Hits all key points, quantifies where possible, clear and concise.
- 7–8: Strong. Covers the main points with minor gaps.
- 5–6: Adequate. Gets the general direction right but misses key specifics or depth.
- 3–4: Weak. Partial or vague. Missing the most important insight(s).
- 0–2: Poor. Off-target, incorrect, or too brief to evaluate.

Return ONLY valid JSON, no markdown:
{{"score": <0-10>, "feedback": "<2-3 specific sentences explaining the score, referencing what was said or missed>"}}"""


FINAL_GRADE_PROMPT = """You are a senior BCG consultant producing a final performance report for a case interview.

Case: {title}

Question-by-question results:
{question_results}

Overall statistics:
- MCQ score: {mcq_score}/{mcq_total} correct
- Short answer average: {sa_avg}/10
- Time elapsed: {elapsed}

Write a final performance summary. Return ONLY valid JSON:
{{
  "overall_score": <0-100 integer>,
  "overall_grade": "<Strong Pass / Pass / Borderline / No Pass>",
  "overall_verdict": "<2 sentences: honest overall assessment>",
  "top_strengths": ["<specific strength with example>", "<specific strength>"],
  "top_improvements": ["<specific improvement>", "<specific improvement>", "<specific improvement>"],
  "bcg_readiness": "<1 sentence on readiness for the actual BCG Casey>"
}}

Scoring thresholds:
- Strong Pass (80–100): Ready. All MCQs correct or near-correct; short answers sharp and quantified.
- Pass (65–79): Likely to advance. Solid fundamentals; some gaps in depth or quantification.
- Borderline (50–64): Needs practice. Framework ok but analysis or recommendation weak.
- No Pass (0–49): Significant gaps in structure, analysis, or judgment.

Be specific — reference what the candidate actually said."""


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/start", methods=["POST"])
def start_case():
    """Pick a random case and initialize session."""
    case = random.choice(CASES)
    session["case_id"] = case["id"]
    session["question_index"] = 0
    session["answers"] = []
    session["start_time"] = time.time()
    return jsonify({
        "case_id": case["id"],
        "title": case["title"],
        "client": case["client"],
        "situation": case["situation"],
        "total_questions": len(case["questions"]),
        "duration_minutes": case["duration_minutes"],
    })


@app.route("/api/question")
def get_question():
    """Return the current question (without answer/rubric)."""
    case_id = session.get("case_id")
    case = next((c for c in CASES if c["id"] == case_id), None)
    if not case:
        return jsonify({"error": "No active case"}), 400

    idx = session.get("question_index", 0)
    if idx >= len(case["questions"]):
        return jsonify({"done": True})

    q = case["questions"][idx]
    payload = {
        "number": q["number"],
        "total": len(case["questions"]),
        "type": q["type"],
        "prompt": q["prompt"],
        "exhibit": q.get("exhibit"),
        "done": False,
    }
    if q["type"] == "mcq":
        payload["options"] = q["options"]
    if q["type"] == "short":
        payload["char_limit"] = q.get("char_limit", 500)

    return jsonify(payload)


@app.route("/api/submit", methods=["POST"])
def submit_answer():
    """Accept the candidate's answer, evaluate it, advance to next question."""
    case_id = session.get("case_id")
    case = next((c for c in CASES if c["id"] == case_id), None)
    if not case:
        return jsonify({"error": "No active case"}), 400

    idx = session.get("question_index", 0)
    if idx >= len(case["questions"]):
        return jsonify({"error": "No more questions"}), 400

    q = case["questions"][idx]
    answer = request.json.get("answer")

    result = {"question_number": q["number"], "type": q["type"], "prompt": q["prompt"]}

    if q["type"] == "mcq":
        selected = int(answer) if answer is not None else -1
        correct = q["correct_index"]
        is_correct = selected == correct
        result.update({
            "selected_index": selected,
            "selected_text": q["options"][selected] if 0 <= selected < len(q["options"]) else "",
            "correct_index": correct,
            "correct_text": q["options"][correct],
            "is_correct": is_correct,
            "explanation": q["explanation"],
            "score": 1 if is_correct else 0,
            "max_score": 1,
        })
    else:
        # Short answer — grade with Claude
        try:
            client = get_client()
            prompt = SHORT_ANSWER_RUBRIC_PROMPT.format(
                question=q["prompt"],
                answer=answer or "(no answer provided)",
                rubric=q["rubric"],
            )
            resp = client.messages.create(
                model="claude-opus-4-8",
                max_tokens=400,
                messages=[{"role": "user", "content": prompt}],
            )
            raw = resp.content[0].text.strip()
            if raw.startswith("```"):
                raw = raw.split("```")[1]
                if raw.startswith("json"):
                    raw = raw[4:]
            grade = json.loads(raw.strip())
            result.update({
                "answer": answer,
                "score": grade["score"],
                "max_score": 10,
                "feedback": grade["feedback"],
                "rubric_summary": q["rubric"],
            })
        except Exception as e:
            result.update({"answer": answer, "score": 0, "max_score": 10,
                           "feedback": f"Grading error: {e}", "rubric_summary": q["rubric"]})

    answers = session.get("answers", [])
    answers.append(result)
    session["answers"] = answers
    session["question_index"] = idx + 1

    next_idx = idx + 1
    has_next = next_idx < len(case["questions"])
    result["has_next"] = has_next
    result["questions_remaining"] = len(case["questions"]) - next_idx

    return jsonify(result)


@app.route("/api/grade", methods=["POST"])
def grade():
    """Compile final grade from all answers."""
    case_id = session.get("case_id")
    case = next((c for c in CASES if c["id"] == case_id), None)
    answers = session.get("answers", [])

    if not case or not answers:
        return jsonify({"error": "No completed case to grade"}), 400

    elapsed = time.time() - session.get("start_time", time.time())
    elapsed_str = f"{int(elapsed//60)}m {int(elapsed%60)}s"

    mcq_answers = [a for a in answers if a["type"] == "mcq"]
    sa_answers = [a for a in answers if a["type"] == "short"]
    mcq_score = sum(a["score"] for a in mcq_answers)
    mcq_total = len(mcq_answers)
    sa_avg = (sum(a["score"] for a in sa_answers) / len(sa_answers)) if sa_answers else 0

    q_results_text = ""
    for a in answers:
        q_results_text += f"\nQ{a['question_number']} ({a['type'].upper()}): {a['prompt'][:80]}...\n"
        if a["type"] == "mcq":
            q_results_text += f"  Selected: {a.get('selected_text','')}\n"
            q_results_text += f"  Correct: {a['is_correct']} (right answer: {a.get('correct_text','')})\n"
        else:
            q_results_text += f"  Answer: {(a.get('answer') or '')[:200]}\n"
            q_results_text += f"  Score: {a['score']}/10 — {a.get('feedback','')}\n"

    try:
        client = get_client()
        prompt = FINAL_GRADE_PROMPT.format(
            title=case["title"],
            question_results=q_results_text,
            mcq_score=mcq_score,
            mcq_total=mcq_total,
            sa_avg=round(sa_avg, 1),
            elapsed=elapsed_str,
        )
        resp = client.messages.create(
            model="claude-opus-4-8",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}],
        )
        raw = resp.content[0].text.strip()
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        summary = json.loads(raw.strip())
    except Exception as e:
        summary = {
            "overall_score": 0,
            "overall_grade": "Error",
            "overall_verdict": f"Grading failed: {e}",
            "top_strengths": [],
            "top_improvements": [],
            "bcg_readiness": "",
        }

    return jsonify({
        **summary,
        "case_title": case["title"],
        "elapsed": elapsed_str,
        "mcq_score": mcq_score,
        "mcq_total": mcq_total,
        "sa_avg": round(sa_avg, 1),
        "answers": answers,
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
