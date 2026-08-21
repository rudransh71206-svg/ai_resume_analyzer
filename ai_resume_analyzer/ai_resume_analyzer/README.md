# 📄 AI Resume Analyzer

A web app that analyzes resumes and matches them against job descriptions,
built with **Python 3.14**, **Flask**, **scikit-learn**, **HTML**, and **CSS**.

## What It Does

Upload a resume (PDF/DOCX/TXT) and optionally paste a job description. The
app will:
- Extract text and basic contact info (email, phone) from the resume
- Detect known technical & soft skills present in the resume
- Compute a match score (0–100%) between resume and job description using
  TF-IDF + cosine similarity
- Highlight matched vs. missing skills
- Generate improvement suggestions

## Tech Stack

- **Backend:** Python 3.14, Flask
- **NLP/ML:** scikit-learn (TF-IDF Vectorizer, cosine similarity)
- **File Parsing:** pdfplumber (PDF), python-docx (Word)
- **Frontend:** HTML5, CSS3 (Jinja2 templates)

## Project Structure

```
├── app.py                     # Flask app (routes + upload handling)
├── requirements.txt
├── data/
│   └── skills_data.py         # Curated list of known skills
├── utils/
│   ├── resume_parser.py       # PDF/DOCX/TXT text extraction, email/phone regex
│   └── analyzer.py            # Skill matching + TF-IDF match scoring
├── uploads/                   # Temp storage for uploaded files (auto-cleared)
├── static/
│   └── style.css
└── templates/
    ├── base.html
    ├── index.html              # Upload form
    ├── result.html              # Analysis results
    └── about.html
```

## How to Run

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

## How It Works

1. User uploads a resume file and optionally pastes a job description.
2. `resume_parser.py` extracts raw text (pdfplumber for PDF, python-docx for
   Word) plus email/phone via regex.
3. `analyzer.py` scans the text against a curated skills list
   (`data/skills_data.py`) to detect skills present in the resume.
4. If a job description is provided, both texts are vectorized with
   `TfidfVectorizer` and compared using `cosine_similarity` to produce a
   match score.
5. Skills required by the job description but missing from the resume are
   flagged, and tailored suggestions are generated.
6. Uploaded files are deleted from the server immediately after analysis.

## Notes

- Scanned/image-only PDFs won't extract text (no OCR is used). Use a
  text-based PDF or a DOCX file for best results.
- Extend `data/skills_data.py` with more keywords relevant to your target
  job domain for better skill detection.
- Max upload size is set to 5 MB (`app.config["MAX_CONTENT_LENGTH"]`).

## Future Scope

- Add OCR support for scanned resumes (e.g. via `pytesseract`)
- Support multiple job description comparisons at once
- Add resume formatting/ATS-friendliness checks
- Store analysis history with a database + user accounts
- Deploy to a cloud platform (Render, Railway, Azure)
