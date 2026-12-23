# 1. Imports: Regex text cleaning aur pypdf PDF extraction
import re
from pypdf import PdfReader

# 2. Stopwords: Common English/JD filler words jo match score ko distort karte hain
STOPWORDS = {
    "and", "or", "the", "a", "an", "to", "for", "of", "in", "on", "with",
    "is", "are", "be", "as", "at", "by", "from", "that", "this", "it",
    "we", "you", "your", "our", "will", "can", "have", "has", "using",
    "but", "any", "all", "do", "up", "day", "daily", "city", "related"
}

# 3. PDF extractor: Har page se text nikal kar single string banata hai
def extract_pdf_text(file_stream) -> str:
    reader = PdfReader(file_stream)
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages)

# 4. Tokenizer: Punctuation/numbers clean karke meaningful tokens return karta hai
def tokenize(text: str) -> set[str]:
    raw_tokens = re.findall(r"[a-zA-Z0-9+#.]{2,}", text.lower())
    cleaned = set()

    for token in raw_tokens:
        # Trailing dots/commas hatao, lekin node.js ya c++ jaise tokens preserve rakho
        token = token.strip(".,;:()[]{}\"'")
        if len(token) < 2:
            continue
        # Sirf numbers/decimals (e.g. 000.00) skip karo
        if re.fullmatch(r"[\d.,]+", token):
            continue
        if token not in STOPWORDS:
            cleaned.add(token)

    return cleaned

# 5. Matcher: Resume aur Job Description compare karke score + top keywords deta hai
def analyze_resume(resume_text: str, job_description: str) -> dict:
    resume_words = tokenize(resume_text)
    jd_words = tokenize(job_description)

    if not jd_words:
        return {"score": 0, "matched": [], "missing": []}

    matched = sorted(resume_words & jd_words)
    missing = sorted(jd_words - resume_words)
    score = round((len(matched) / len(jd_words)) * 100)

    return {
        "score": score,
        "matched": matched[:25],
        "missing": missing[:25],
    } 