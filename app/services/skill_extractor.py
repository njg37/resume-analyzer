import spacy

# Load English NLP model
nlp = spacy.load("en_core_web_sm")

# Basic skill list (we will improve later)
SKILLS = [
    "python", "java", "c++", "javascript", "react", "node.js",
    "mongodb", "sql", "machine learning", "deep learning",
    "fastapi", "django", "flask", "html", "css"
]

def extract_skills(text: str):
    doc = nlp(text.lower())
    
    found_skills = set()

    for token in doc:
        if token.text in SKILLS:
            found_skills.add(token.text)

    return list(found_skills)