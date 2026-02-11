from flask import Flask, render_template, request, send_file, jsonify
from logic import generate_plan_structured, generate_plan_text
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.platypus import Table
from reportlab.lib.pagesizes import A4
import io

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        goal = request.form.get("goal")
        level = request.form.get("level")
        days = int(request.form.get("days"))
        effort = request.form.get("effort")

        plan = generate_plan_structured(goal, level, days, effort)
        text = generate_plan_text(goal, level, days, effort)

        return render_template("result.html",
                               plan=plan,
                               plan_text=text,
                               goal=goal,
                               level=level,
                               days=days,
                               effort=effort)

    return render_template("index.html")


@app.route("/export/json", methods=["POST"])
def export_json():
    data = request.json
    return jsonify(data)


@app.route("/download/pdf", methods=["POST"])
def download_pdf():
    text = request.form.get("plan_text")

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()

    elements = []
    for line in text.split("\n"):
        elements.append(Paragraph(line, styles["Normal"]))
        elements.append(Spacer(1, 5))

    doc.build(elements)
    buffer.seek(0)

    return send_file(buffer,
                     as_attachment=True,
                     download_name="workout_plan.pdf",
                     mimetype="application/pdf")


if __name__ == "__main__":
    app.run(debug=True)
