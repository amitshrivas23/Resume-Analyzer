from flask import Flask, render_template, request
import os
import pdfplumber

from skill_extractor import extract_skills
from scoring import calculate_score
from job_matcher import match_job
from suggestions import get_suggestions


app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files.get("resume")

    if file is None or file.filename == "":
        return "Please select a Resume PDF file."

    # Create uploads folder
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)

    # Save resume
    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(file_path)

    # Extract text from PDF
    text = ""

    try:
        with pdfplumber.open(file_path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

    except Exception as e:
        return f"Error reading PDF: {e}"

    # Extract skills
    skills = extract_skills(text)

    # Calculate resume score
    score, breakdown = calculate_score(
        text,
        skills
    )

    # Calculate percentages for progress bars
    skills_percent = (
        breakdown["Skills"] / 30
    ) * 100

    education_percent = (
        breakdown["Education"] / 20
    ) * 100

    projects_percent = (
        breakdown["Projects"] / 20
    ) * 100

    experience_percent = (
        breakdown["Experience"] / 15
    ) * 100

    certifications_percent = (
        breakdown["Certifications"] / 15
    ) * 100

    # Job description
    job_description = request.form.get(
        "job_description",
        ""
    )

    # Match resume with job description
    matched_skills, missing_skills, match_percentage = match_job(
        skills,
        job_description
    )

    # Suggestions
    suggestions = get_suggestions(
        text,
        skills,
        missing_skills
    )

    # Send everything to result.html
    return render_template(
        "result.html",

        text=text,

        skills=skills,

        score=score,

        breakdown=breakdown,

        matched_skills=matched_skills,

        missing_skills=missing_skills,

        match_percentage=match_percentage,

        suggestions=suggestions,

        skills_percent=skills_percent,

        education_percent=education_percent,

        projects_percent=projects_percent,

        experience_percent=experience_percent,

        certifications_percent=certifications_percent
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )