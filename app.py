# 1. Imports: Flask web framework aur apne matcher.py ke helper functions
from flask import Flask, render_template, request
from matcher import extract_pdf_text, analyze_resume

# 2. App initialization: Flask ko batata hai ke static/ aur templates/ kahan hain
app = Flask(__name__)

# 3. Route definition: Home page (/) GET aur POST dono requests handle karega
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    # 4. Form submission handling: Jab user "Analyze" button dabayega
    if request.method == "POST":
        pdf_file = request.files.get("resume")
        jd = (request.form.get("jd") or "").strip()

        # 5. Basic validation: PDF file aur job description check karna
        if not pdf_file or not pdf_file.filename.lower().endswith(".pdf"):
            error = "Please upload a valid PDF resume."
        elif not jd:
            error = "Please paste a job description."
        else:
            # 6. Analysis pipeline: PDF se text nikalo -> JD se match karo
            resume_text = extract_pdf_text(pdf_file.stream)
            result = analyze_resume(resume_text, jd)

    # 7. Response: HTML template render karke result ya error bhejna
    return render_template("index.html", result=result, error=error)

# 8. Entry point: Direct python app.py chalane par local dev server start hoga
if __name__ == "__main__":
    app.run(debug=True)