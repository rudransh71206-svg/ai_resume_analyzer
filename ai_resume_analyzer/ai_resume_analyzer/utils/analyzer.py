"""
analyzer.py
------------
Core analysis logic for the AI Resume Analyzer.

- Extracts which known skills appear in a text (resume or job description)
- Computes a similarity/match score between resume and job description
  using TF-IDF vectorization + cosine similarity (scikit-learn)
- Generates simple improvement suggestions
"""

import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from data.skills_data import SKILLS_DATABASE


def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s.+#-]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_skills(text: str) -> list:
    """Return the list of known skills found in the given text."""
    cleaned = clean_text(text)
    found = []
    for skill in SKILLS_DATABASE:
        # word-boundary-safe match, handles multi-word skills too
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, cleaned):
            found.append(skill)
    return sorted(set(found))


def compute_match_score(resume_text: str, job_description: str) -> float:
    """
    Compute a 0-100 similarity score between the resume and job
    description using TF-IDF + cosine similarity.
    """
    documents = [clean_text(resume_text), clean_text(job_description)]
    vectorizer = TfidfVectorizer(stop_words="english")
    try:
        tfidf_matrix = vectorizer.fit_transform(documents)
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    except ValueError:
        # Happens if a document is empty after stopword removal
        similarity = 0.0
    return round(similarity * 100, 2)


def analyze_resume(resume_text: str, job_description: str = "") -> dict:
    resume_skills = extract_skills(resume_text)

    result = {
        "resume_skills": resume_skills,
        "resume_skill_count": len(resume_skills),
        "word_count": len(re.findall(r"\b\w+\b", resume_text)),
    }

    if job_description.strip():
        jd_skills = extract_skills(job_description)
        matched_skills = sorted(set(resume_skills) & set(jd_skills))
        missing_skills = sorted(set(jd_skills) - set(resume_skills))
        match_score = compute_match_score(resume_text, job_description)

        result.update({
            "jd_skills": jd_skills,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "match_score": match_score,
        })
    else:
        result.update({
            "jd_skills": [],
            "matched_skills": [],
            "missing_skills": [],
            "match_score": None,
        })

    result["suggestions"] = generate_suggestions(result)
    return result


def generate_suggestions(result: dict) -> list:
    suggestions = []

    if result["word_count"] < 150:
        suggestions.append(
            "Your resume looks quite short. Consider adding more detail about "
            "your projects, experience, and achievements."
        )
    elif result["word_count"] > 1200:
        suggestions.append(
            "Your resume is quite long. Consider trimming it to 1-2 pages "
            "focused on the most relevant experience."
        )

    if result["resume_skill_count"] < 5:
        suggestions.append(
            "Few recognizable skills were detected. Make sure your key "
            "technical and soft skills are clearly listed."
        )

    if result["match_score"] is not None:
        if result["match_score"] < 40:
            suggestions.append(
                "Your resume has a low match with this job description. "
                "Try tailoring your skills and experience section to better "
                "reflect the role's requirements."
            )
        elif result["match_score"] < 70:
            suggestions.append(
                "Decent match, but there's room to align your resume more "
                "closely with the job description."
            )
        else:
            suggestions.append(
                "Strong match with the job description. Your resume aligns "
                "well with this role."
            )

    if result["missing_skills"]:
        top_missing = ", ".join(result["missing_skills"][:8])
        suggestions.append(
            f"Consider adding these relevant skills if you have them: {top_missing}."
        )

    if not suggestions:
        suggestions.append("Your resume looks well-structured overall.")

    return suggestions
