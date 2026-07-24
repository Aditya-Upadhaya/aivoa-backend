import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_complaint(complaint):

    prompt = f"""
You are an AI assistant for a pharmaceutical complaint management system.

Analyze the complaint.

Complaint:
{complaint}

Return ONLY in this format:

Category: <category>
Risk: <High/Medium/Low>
Summary: <one line summary>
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

    text = response.choices[0].message.content.strip()

    category = "General"
    risk = "Low"
    summary = text

    for line in text.split("\n"):
        if line.lower().startswith("category"):
            category = line.split(":",1)[1].strip()

        elif line.lower().startswith("risk"):
            risk = line.split(":",1)[1].strip()

        elif line.lower().startswith("summary"):
            summary = line.split(":",1)[1].strip()

    return {
        "category": category,
        "risk_level": risk,
        "summary": summary
    }