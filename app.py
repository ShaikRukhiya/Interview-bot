from flask import Flask, render_template, request
from questions import questions
from evaluator import evaluate_answer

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

    question = questions[topic][0]

    return render_template(
        "interview.html",
        question=question,
        topic=topic
    )


# Submit answer
@app.route("/submit", methods=["POST"])
def submit():
    answer = request.form.get("answer", "").strip()
    question = request.form.get("question", "").strip()

    try:
        result = evaluate_answer(answer, question)
        score = result.get("score", "N/A")
        feedback = result.get("feedback", "No feedback available.")
        improvement = result.get("improvement", "No improvement suggestions available.")
    except Exception as error:
        score = "N/A"
        feedback = "Unable to evaluate your answer right now."
        improvement = str(error)

    return render_template(
        "result.html",
        score=score,
        feedback=feedback,
        improvement=improvement
    )


# Run app
if __name__ == "__main__":
    app.run(debug=True)