from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    # Programming Languages
    "python", "java", "c++", "c#", "javascript", "typescript", "ruby", "go",
    "rust", "kotlin", "swift", "php", "scala", "r", "matlab", "perl",
    # Web Development
    "html", "css", "react", "angular", "vue", "node", "express", "nextjs",
    "flask", "django", "fastapi", "spring", "bootstrap", "tailwind", "sass",
    # Data & AI/ML
    "machine learning", "deep learning", "data science", "artificial intelligence",
    "natural language processing", "nlp", "computer vision", "neural network",
    "tensorflow", "pytorch", "keras", "scikit-learn", "pandas", "numpy",
    "data analysis", "data visualization", "power bi", "tableau",
    "generative ai", "large language model", "llm", "chatgpt", "openai",
    # Databases
    "sql", "mysql", "postgresql", "mongodb", "redis", "elasticsearch",
    "oracle", "sqlite", "firebase", "dynamodb", "cassandra",
    # Cloud & DevOps
    "aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "terraform",
    "ci/cd", "linux", "git", "github", "gitlab", "ansible",
    # Other
    "agile", "scrum", "jira", "rest api", "graphql", "microservices",
    "communication", "leadership", "teamwork", "problem solving",
    "excel", "word", "powerpoint", "research", "statistics",
]

def extract_skills(text):
    found_skills = []
    text_lower = text.lower()
    for skill in SKILLS:
        if skill in text_lower:
            found_skills.append(skill)
    return set(found_skills)

def calculate_tfidf_score(resume_text, job_text):
    """Calculate cosine similarity between resume and job description using TF-IDF."""
    try:
        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform([resume_text, job_text])
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
        return round(similarity[0][0] * 100, 2)
    except Exception:
        return 0

def calculate_skill_score(resume_text, job_text):
    """Calculate match score based on overlapping skills."""
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    if len(job_skills) == 0:
        # If no specific skills found in job description, return based on resume skills presence
        return min(len(resume_skills) * 5, 50)  # Up to 50% based on resume richness

    matched = resume_skills.intersection(job_skills)
    return round((len(matched) / len(job_skills)) * 100, 2)

def calculate_match(resume_text, job_text):
    """Combined match score using TF-IDF similarity and skill matching."""
    tfidf_score = calculate_tfidf_score(resume_text, job_text)
    skill_score = calculate_skill_score(resume_text, job_text)

    # Weight: 60% TF-IDF content similarity, 40% skill match
    combined = round((0.6 * tfidf_score) + (0.4 * skill_score), 2)
    return min(combined, 100)  # Cap at 100