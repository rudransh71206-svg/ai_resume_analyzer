"""
skills_data.py
---------------
A curated list of common technical and soft skills used by the analyzer
to detect which skills appear in a resume and/or job description.

Feel free to extend SKILLS_DATABASE with more keywords relevant to your
target job domain (e.g. add "figma", "tableau", "power bi", etc.).
"""

SKILLS_DATABASE = [
    # Programming languages
    "python", "java", "javascript", "typescript", "c++", "c#", "c",
    "go", "golang", "rust", "kotlin", "swift", "php", "ruby", "r",
    "matlab", "scala", "perl", "dart",

    # Web development
    "html", "css", "react", "reactjs", "angular", "vue", "vuejs",
    "node.js", "nodejs", "express", "django", "flask", "fastapi",
    "next.js", "nextjs", "bootstrap", "tailwind", "jquery", "rest api",
    "graphql", "webpack",

    # Data & ML
    "machine learning", "deep learning", "data science", "nlp",
    "natural language processing", "computer vision", "tensorflow",
    "pytorch", "keras", "scikit-learn", "sklearn", "pandas", "numpy",
    "matplotlib", "seaborn", "opencv", "data analysis", "data visualization",
    "statistics", "artificial intelligence", "ai", "neural networks",

    # Databases
    "sql", "mysql", "postgresql", "mongodb", "sqlite", "oracle",
    "redis", "firebase", "nosql", "database design",

    # Cloud & DevOps
    "aws", "azure", "gcp", "google cloud", "docker", "kubernetes",
    "jenkins", "ci/cd", "terraform", "linux", "git", "github", "gitlab",
    "devops", "microservices",

    # Tools & Platforms
    "excel", "power bi", "tableau", "jira", "confluence", "figma",
    "photoshop", "postman", "vs code",

    # Soft skills
    "communication", "leadership", "teamwork", "problem solving",
    "project management", "time management", "critical thinking",
    "adaptability", "collaboration", "creativity", "presentation",

    # Methodologies
    "agile", "scrum", "kanban", "waterfall", "test driven development",
    "tdd",

    # General CS
    "data structures", "algorithms", "object oriented programming",
    "oop", "system design", "api development", "unit testing",
    "debugging", "software development",
]
