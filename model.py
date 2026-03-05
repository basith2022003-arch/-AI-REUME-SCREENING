
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from parser import extract_text_from_pdf, extract_text_from_docx
from utils import preprocess

def score_resume(resume_path, jd_text):
    if resume_path.endswith(".pdf"):
        resume_raw = extract_text_from_pdf(resume_path)
    elif resume_path.endswith(".docx"):
        resume_raw = extract_text_from_docx(resume_path)
    else:
        return "Unsupported file format."

    resume_clean = preprocess(resume_raw)
    jd_clean = preprocess(jd_text)

    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform([resume_clean, jd_clean])
    score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]

    return round(score * 100, 2)
