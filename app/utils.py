
import pdfplumber,docx,re

skills_db=["python","java","sql","html","css","flask","react","machine learning"]

def extract_text(fp):
    text=""
    if fp.endswith(".pdf"):
        with pdfplumber.open(fp) as pdf:
            for p in pdf.pages: text+=p.extract_text() or ""
    elif fp.endswith(".docx"):
        d=docx.Document(fp)
        text="\n".join([p.text for p in d.paragraphs])
    return text

def analyze_resume(text,jd=""):
    t=text.lower()
    jd=jd.lower()

    found=[s for s in skills_db if s in t]
    jd_skills=[s for s in skills_db if s in jd]
    match=len([s for s in jd_skills if s in t])
    jd_score=int((match/max(1,len(jd_skills)))*100)

    mistakes=[]
    suggestions=[]

    if not re.search(r'[\w\.-]+@[\w\.-]+',text):
        mistakes.append("Missing email")

    if not re.search(r'(\+?\d{1,3}[-\s]?)?\d{10}',text):
        mistakes.append("Missing phone")

    if "project" not in t:
        mistakes.append("No projects")

    if len(found)<3:
        mistakes.append("Low skills")

    # ChatGPT-like response text
    if not mistakes:
        response = "Your resume looks strong. You can improve by adding measurable achievements, certifications, and optimizing formatting."
    else:
        response = "Your resume has some issues: " + ", ".join(mistakes) + ". Improve these sections to increase job chances."

    return {
        "response":response,
        "jd_score":jd_score,
        "skills":found
    }
