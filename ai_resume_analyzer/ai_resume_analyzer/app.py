"""
app.py
-------
Flask web application for the AI Resume Analyzer.

Lets a user upload a resume (PDF/DOCX/TXT) and optionally paste a job
description. Extracts resume text, detects skills, computes a
resume-to-job-description match score (TF-IDF + cosine similarity), and
shows improvement suggestions.

Run:
    python app.py

Then open http://127.0.0.1:5000
"""

import os
import uuid
from flask import Flask, render_template, request, redirect, url_for, flash

from utils.resume_parser import extract_text, extract_email, extract_phone
from utils.analyzer import analyze_resume

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}
MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB

app = Flask(__name__)
app.secret_key = "ai-resume-analyzer-secret-key"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    job_description = request.form.get("job_description", "").strip()
    resume_file = request.files.get("resume")

    if not resume_file or resume_file.filename == "":
        flash("Please upload a resume file (PDF, DOCX, or TXT).")
        return redirect(url_for("index"))

    if not allowed_file(resume_file.filename):
        flash("Unsupported file type. Please upload a PDF, DOCX, or TXT file.")
        return redirect(url_for("index"))

    ext = resume_file.filename.rsplit(".", 1)[1].lower()
    temp_filename = f"{uuid.uuid4().hex}.{ext}"
    temp_path = os.path.join(app.config["UPLOAD_FOLDER"], temp_filename)
    resume_file.save(temp_path)

    try:
        resume_text = extract_text(temp_path)
        if not resume_text.strip():
            flash("Could not extract any text from the uploaded file. "
                  "Try a different file (avoid scanned/image-only PDFs).")
            return redirect(url_for("index"))

        result = analyze_resume(resume_text, job_description)
        contact = {
            "email": extract_email(resume_text),
            "phone": extract_phone(resume_text),
        }

        return render_template(
            "result.html",
            filename=resume_file.filename,
            contact=contact,
            result=result,
            has_job_description=bool(job_description),
        )
    except Exception as exc:
        flash(f"Error while processing the resume: {exc}")
        return redirect(url_for("index"))
    finally:
        # Clean up the temporary uploaded file
        if os.path.exists(temp_path):
            os.remove(temp_path)


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
