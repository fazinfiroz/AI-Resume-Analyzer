from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

REQUIRED_SKILLS = [
    "python",
    "react",
    "flask",
    "sql",
    "api",
    "javascript",
    "machine learning",
    "html",
    "css",
    "git",
    "github"
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_resume():

    data = request.get_json()
    resume = data.get("resume", "")
    resume_lower = resume.lower()

    found_skills = []
    missing_skills = []

    for skill in REQUIRED_SKILLS:
        if skill in resume_lower:
            found_skills.append(skill)
        else:
            missing_skills.append(skill)

    score = int((len(found_skills) / len(REQUIRED_SKILLS)) * 100)

    if score >= 80:
        rating = "Excellent Match"
    elif score >= 60:
        rating = "Strong Match"
    elif score >= 40:
        rating = "Average Match"
    else:
        rating = "Low Match"

    experience = "Not Found"

    if "intern" in resume_lower:
        experience = "Internship Experience"

    if "developer" in resume_lower:
        experience = "Development Experience"

    education = "Not Mentioned"

    if "b.sc" in resume_lower or "btech" in resume_lower:
        education = "Bachelor Degree"

    if "m.sc" in resume_lower or "master" in resume_lower:
        education = "Master Degree"

    strengths = []

    if score >= 70:
        strengths.append("Good technical skill coverage")

    if "project" in resume_lower:
        strengths.append("Project experience detected")

    if "api" in resume_lower:
        strengths.append("Backend/API development experience")

    if "react" in resume_lower:
        strengths.append("Frontend development experience")

    suggestions = []

    if "github" not in resume_lower:
        suggestions.append("Add GitHub profile")

    if "linkedin" not in resume_lower:
        suggestions.append("Add LinkedIn profile")

    if len(missing_skills) > 3:
        suggestions.append("Improve technical skill coverage")

    if "project" not in resume_lower:
        suggestions.append("Add more project descriptions")

    return jsonify({
        "score": score,
        "rating": rating,
        "found_skills": found_skills,
        "missing_skills": missing_skills,
        "experience": experience,
        "education": education,
        "strengths": strengths,
        "suggestions": suggestions
    })

if __name__ == '__main__':
    app.run(debug=True)