from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_capa(complaint, category, risk):

    prompt = f"""
You are a pharmaceutical Quality Management System (QMS) expert.

Complaint:
{complaint}

Category:
{category}

Risk:
{risk}

Suggest a CAPA (Corrective and Preventive Action).

Return ONLY one short paragraph.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()