"""
ai_feedback.py — Uses Claude API to generate smart, personalized resume feedback.
"""

import os
import anthropic
from dotenv import load_dotenv

load_dotenv()


def get_api_key() -> str:
    """Get API key from environment or Streamlit secrets."""
    # Try .env first
    key = os.getenv("ANTHROPIC_API_KEY")
    if key and key != "your_api_key_here":
        return key
    # Try Streamlit secrets (for cloud deployment)
    try:
        import streamlit as st
        return st.secrets["ANTHROPIC_API_KEY"]
    except Exception:
        pass
    return None


def analyze_with_claude(
    resume_text: str,
    job_description: str,
    match_report: dict,
    job_title: str = ""
) -> dict:
    """
    Send resume + JD + match report to Claude for deep analysis.
    Returns structured feedback as a dict.
    """
    api_key = get_api_key()
    if not api_key:
        return {"error": "No API key found. Please add ANTHROPIC_API_KEY to your .env file."}

    client = anthropic.Anthropic(api_key=api_key)

    missing_skills = ", ".join(match_report.get("missing_technical", [])) or "none identified"
    matched_skills = ", ".join(match_report.get("matched_skills", [])) or "none identified"
    overall_score = match_report.get("overall_score", 0)

    prompt = f"""You are an expert resume coach and hiring manager. Analyze this resume against the job description and provide actionable, specific feedback.

## Job Title
{job_title or "Not specified"}

## Overall Match Score
{overall_score}/100

## Matched Skills
{matched_skills}

## Missing Skills (from Job Description)
{missing_skills}

## Resume Text
{resume_text[:3000]}

## Job Description
{job_description[:2000]}

Provide your analysis in the following exact JSON format (no markdown, just raw JSON):
{{
  "summary": "2-3 sentence overall assessment of how well this resume matches the role",
  "strengths": [
    "Specific strength 1 with evidence from the resume",
    "Specific strength 2 with evidence from the resume",
    "Specific strength 3 with evidence from the resume"
  ],
  "gaps": [
    "Specific gap 1 with actionable advice on how to address it",
    "Specific gap 2 with actionable advice",
    "Specific gap 3 with actionable advice"
  ],
  "quick_wins": [
    "Quick improvement 1 (something they can fix in the resume today)",
    "Quick improvement 2",
    "Quick improvement 3"
  ],
  "suggested_roles": [
    "Alternative role title 1 that fits this resume better",
    "Alternative role title 2",
    "Alternative role title 3"
  ],
  "overall_verdict": "One of: Strong Fit | Moderate Fit | Needs Work | Not a Fit"
}}"""

    try:
        message = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1500,
            messages=[{"role": "user", "content": prompt}]
        )

        raw = message.content[0].text.strip()

        # Clean up if Claude wrapped in markdown code blocks
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        raw = raw.strip()

        import json
        return json.loads(raw)

    except Exception as e:
        return {
            "error": f"Claude API error: {str(e)}",
            "summary": "Could not generate AI feedback at this time.",
            "strengths": [],
            "gaps": [],
            "quick_wins": [],
            "suggested_roles": [],
            "overall_verdict": "Unknown"
        }


def generate_cover_letter_tips(resume_text: str, job_description: str, job_title: str = "") -> str:
    """Generate bullet points for a cover letter tailored to the JD."""
    api_key = get_api_key()
    if not api_key:
        return "API key not configured."

    client = anthropic.Anthropic(api_key=api_key)

    prompt = f"""Based on this resume and job description, write 4-5 bullet points the candidate should include in their cover letter to maximize impact.

Job Title: {job_title or "Not specified"}

Resume (excerpt):
{resume_text[:2000]}

Job Description (excerpt):
{job_description[:1500]}

Write only the bullet points, each starting with a strong action verb. Be specific and use numbers/metrics where possible."""

    try:
        message = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=600,
            messages=[{"role": "user", "content": prompt}]
        )
        return message.content[0].text.strip()
    except Exception as e:
        return f"Could not generate tips: {e}"
