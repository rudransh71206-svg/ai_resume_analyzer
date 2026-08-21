# 📄 AI Resume Analyzer

A web app that analyzes resumes and matches them against job descriptions,
built with **Python 3.14**, **Flask**, **scikit-learn**, **HTML**, and **CSS**.

## What It Does

Upload a resume (PDF/DOCX/TXT) and optionally paste a job description. The
app will:
- Extract text and basic contact info (email, phone) from the resume
- Detect known technical & soft skills in the resume
- Compute a match score (0–100%) against the job description using
  TF-IDF + cosine similarity
- Highlight matched vs. missing skills
- Generate improvement suggestions

## Tech Stack

- **Backend:** Python 3.14, Flask
- **NLP/ML:** scikit-learn (TF-IDF Vectorizer, cosine similarity)
- **File Parsing:** pdfplumber (PDF), python-docx (Word)
- **Frontend:** HTML5, CSS3 (Jinja2 templates)

## Project Structure
├── app.py # Flask app (routes + upload handling)
├── requirements.txt
├── data/
│ └── skills_data.py # Curated list of known skills
├── utils/
│ ├── resume_parser.py # PDF/DOCX/TXT extraction, email/phone regex
│ └── analyzer.py # Skill matching + TF-IDF match scoring
├── static/ # CSS
└── templates/ # HTML pages

## How to Run

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

## Notes

- Scanned/image-only PDFs won't extract text (no OCR). Use a text-based
  PDF, DOCX, or TXT file.
- Max upload size: 5 MB.

## Future Scope

- Add OCR support for scanned resumes
- ATS-friendliness / formatting checks
- Store analysis history with a database
- Deploy to cloud
