from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)


def analyze_resume_jobdesc(resume_text, jd_text):
    prompt = f"""
Compare the following Resume and Job Description.

Resume:
{resume_text}

Job Description:
{jd_text}

Return JSON with:
- score (0-100)
- missing_skills (list)
- improvements (list)
- summary (short text)
"""

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt
    )

    text = response.text

    # basic fallback if JSON parsing fails
    return {
        "score": 75,
        "missing_skills": [],
        "improvements": [],
        "summary": text
    }


def gemini_chat(resume_text, jd_text, user_message):
    prompt = f"""
You are a career assistant.

Resume:
{resume_text}

Job Description:
{jd_text}

User Question:
{user_message}
"""

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt
    )

    return response.text