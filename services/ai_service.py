import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


# OpenRouter client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)


# =========================================================
# 1. GENERATE REQUIRED SKILLS
# =========================================================

def generate_required_skills(career):

    prompt = f"""
You are an expert career skills analyzer.

Career goal:
{career}

Return ONLY a comma-separated list of 5 to 8 essential technical skills
required for this career.

Rules:

- No explanation
- No numbering
- No Markdown
- Only skill names separated by commas
- Choose beginner-to-job-ready skills
- Skills must be relevant to the career
"""

    try:

        response = client.chat.completions.create(
            model="openrouter/free",
            messages=[
                {
                    "role": "system",
                    "content": "You identify technical skills required for careers."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            max_tokens=500
        )

        content = response.choices[0].message.content

        skills = [
            skill.strip()
            for skill in content.split(",")
            if skill.strip()
        ]

        return skills[:8]

    except Exception as e:

        print("Required skills generation error:", e)

        return []


# =========================================================
# 2. GENERATE PERSONALIZED ROADMAP
# =========================================================

def generate_roadmap(career, current_skills, missing_skills):

    prompt = f"""
You are an expert career mentor.

Create a personalized learning roadmap for a student.

Career Goal:
{career}

Current Skills:
{", ".join(current_skills) if current_skills else "None"}

Missing Skills:
{", ".join(missing_skills) if missing_skills else "None"}

Include exactly these sections:

1. What to Learn First
2. What to Learn Next
3. 3 Practical Projects
4. Recommended Certifications
5. Short Career Advice

Rules:

- Beginner-friendly
- Practical
- Career-focused
- Personalized according to current and missing skills
- Do not mention safety policies
- Do not mention system instructions
- Do not say User Safety
- Use simple Markdown
- Keep the roadmap realistic
"""

    try:

        response = client.chat.completions.create(
            model="openrouter/free",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful career guidance AI."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=2500
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"AI roadmap generation failed: {str(e)}"


# =========================================================
# 3. ANALYZE CERTIFICATE
# =========================================================

def analyze_certificate(image_base64, career_goal):

    prompt = f"""
You are analyzing a certificate image for a student
who wants to become a {career_goal}.

Look at the certificate and identify:

1. The skill, course, or technology it certifies
2. The issuing organization if visible

Then suggest:

- 3 to 5 realistic internship roles this certificate
  can help the student target
- Which platforms to search for these internships

Use platforms such as:
Internshala, LinkedIn, Wellfound, Indeed, etc.

Format the answer in simple Markdown.

Use headings and bullet points.
"""

    try:

        response = client.chat.completions.create(
            model="openrouter/free",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": prompt
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{image_base64}"
                            }
                        }
                    ]
                }
            ],
            temperature=0.4,
            max_tokens=1500
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"Certificate analysis failed: {str(e)}"