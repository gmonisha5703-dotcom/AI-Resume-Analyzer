```python
from flask import Flask, render_template, request
import PyPDF2
import re
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

SKILLS = [
    "Python", "Java", "SQL", "HTML", "CSS",
    "JavaScript", "Machine Learning", "Data Analysis",
    "Flask", "Django", "Power BI", "Excel",
    "Pandas", "NumPy", "React", "Node.js"
]


def extract_text(pdf_path):
    text = ""

    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            text += page.extract_text() or ""

    return text


def analyze_resume(text):
    found_skills = []
    missing_skills = []

    for skill in SKILLS:
        if re.search(r"\b" + re.escape(skill) + r"\b", text, re.IGNORECASE):
            found_skills.append(skill)
        else:
            missing_skills.append(skill)

    score = round((len(found_skills) / len(SKILLS)) * 100)

    return found_skills, missing_skills, score


@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        resume = request.files.get("resume")

        if resume and resume.filename.lower().endswith(".pdf"):
            file_path = os.path.join(
                app.config["UPLOAD_FOLDER"],
                resume.filename
            )

            resume.save(file_path)

            text = extract_text(file_path)

            found, missing, score = analyze_resume(text)

            result = {
                "found": found,
                "missing": missing,
                "score": score
            }

            os.remove(file_path)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
```
