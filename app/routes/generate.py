from fastapi import APIRouter

from app.schemas import GenerateRequest, GenerateResponse

router = APIRouter(prefix="/generate", tags=["generate"])


@router.post("", response_model=GenerateResponse)
def generate_materials(payload: GenerateRequest):
    job_text = payload.job_description.lower()
    resume_text = payload.master_resume.lower()

    keyword_hits = 0
    keywords = ["python", "sql", "data", "analysis", "react", "communication", "team"]
    for keyword in keywords:
        if keyword in job_text and keyword in resume_text:
            keyword_hits += 1

    match_score = min(40 + keyword_hits * 8, 95)

    tailored_resume = f"""
TAILORED RESUME FOR {payload.role} AT {payload.company}

Professional Summary:
Candidate with relevant experience aligned to the role requirements at {payload.company}. 
Background includes transferable skills pulled from the master resume and aligned to the job description.

Suggested Tailored Bullet Points:
- Highlight experience most relevant to this {payload.role} position.
- Emphasize measurable impact, ownership, and collaboration.
- Mirror important language from the job description where truthful.
- Prioritize technical and business skills that match this role.
""".strip()

    cover_letter = f"""
Dear Hiring Team at {payload.company},

I am excited to apply for the {payload.role} position. My background and experiences align well with the qualifications described in the job posting. I am especially interested in contributing to {payload.company} through strong problem-solving, adaptability, and relevant hands-on experience.

Through my past work, projects, and academic experience, I have developed skills that would allow me to contribute effectively in this role. I would welcome the opportunity to bring that energy and preparation to your team.

Thank you for your time and consideration.

Sincerely,
Candidate
""".strip()

    application_answers = """
1. Why are you interested in this role?
I am interested in this role because it aligns with my background, my skills, and the type of impact I want to make.

2. Why do you want to work here?
I am drawn to this company because of its mission, the opportunity to grow, and the chance to contribute meaningfully.

3. What makes you a good fit?
I bring relevant experience, strong learning ability, and a willingness to take initiative in fast-moving environments.
""".strip()

    return GenerateResponse(
        match_score=match_score,
        tailored_resume=tailored_resume,
        cover_letter=cover_letter,
        application_answers=application_answers,
    )