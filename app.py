from flask import Flask, render_template, request
from dotenv import load_dotenv
import random
from questions import questions
from evaluator import evaluate_answer

load_dotenv()

# Create Flask app
app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html", topics=questions.keys())


# Start interview
@app.route("/interview", methods=["GET", "POST"])
def interview():
    if request.method == "POST":
        topic = request.form.get("topic", "python")
    else:
        topic = request.args.get("topic", "python")

    if topic not in questions:
        topic = "python"

    q_index = int(request.args.get("q_index", 0))
    question = questions[topic][q_index % len(questions[topic])]
    total_questions = 3
    current_question = (q_index % total_questions) + 1

    return render_template(
        "interview.html",
        question=question,
        topic=topic,
        q_index=q_index,
        current_question=current_question,
        total_questions=total_questions
    )


# Submit answer
@app.route("/submit", methods=["POST"])
def submit():
    answer = request.form.get("answer", "").strip()
    question = request.form.get("question", "").strip()
    topic = request.form.get("topic", "python")
    q_index = int(request.form.get("q_index", 0))
    total_questions = int(request.form.get("total_questions", 3))

    try:
        result = evaluate_answer(answer, question)
        score = result.get("score", "N/A")
        feedback = result.get("feedback", "No feedback available.")
        improvement = result.get("improvement", "No improvement suggestions available.")
    except Exception as error:
        score = "N/A"
        feedback = "Unable to evaluate right now."
        improvement = ""

    current_question = (q_index % total_questions) + 1

    return render_template(
        "result.html",
        score=score,
        feedback=feedback,
        improvement=improvement,
        topic=topic,
        q_index=q_index,
        current_question=current_question,
        total_questions=total_questions,
        is_last=(current_question == total_questions)
    )


# Run app
if __name__ == "__main__":
    app.run(debug=True)