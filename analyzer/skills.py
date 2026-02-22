"""
skills.py — Extracts skills from text and computes match score.
"""

import re
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data.skills_database import ALL_TECHNICAL_SKILLS, SOFT_SKILLS, TECHNICAL_SKILLS


def extract_skills(text: str) -> dict:
    """
    Extract technical and soft skills from a block of text.
    Returns dict with 'technical' and 'soft' skill lists.
    """
    text_lower = text.lower()
    found_technical = []
    found_soft = []

    # Technical skills — check each known skill
    for skill in ALL_TECHNICAL_SKILLS:
        # Use word boundary matching for short skills to avoid false positives
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_technical.append(skill)

    # Soft skills
    for skill in SOFT_SKILLS:
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_soft.append(skill)

    return {
        "technical": list(set(found_technical)),
        "soft": list(set(found_soft))
    }


def compute_match_score(resume_skills: dict, jd_skills: dict) -> dict:
    """
    Compare resume skills against job description skills.
    Returns a detailed scoring report.
    """
    resume_all = set(resume_skills["technical"] + resume_skills["soft"])
    jd_all = set(jd_skills["technical"] + jd_skills["soft"])

    resume_tech = set(resume_skills["technical"])
    jd_tech = set(jd_skills["technical"])
    resume_soft = set(resume_skills["soft"])
    jd_soft = set(jd_skills["soft"])

    if not jd_all:
        return {"error": "No recognizable skills found in job description."}

    # Matched and missing skills
    matched_tech = resume_tech & jd_tech
    missing_tech = jd_tech - resume_tech
    matched_soft = resume_soft & jd_soft
    missing_soft = jd_soft - resume_soft
    matched_all = resume_all & jd_all
    missing_all = jd_all - resume_all
    extra_skills = resume_all - jd_all  # Skills on resume not in JD

    # Score calculation (technical skills weighted higher)
    tech_weight = 0.70
    soft_weight = 0.30

    tech_score = (len(matched_tech) / len(jd_tech) * 100) if jd_tech else 100
    soft_score = (len(matched_soft) / len(jd_soft) * 100) if jd_soft else 100
    overall_score = (tech_score * tech_weight) + (soft_score * soft_weight)

    # Category-level breakdown
    category_scores = {}
    for category, skills in TECHNICAL_SKILLS.items():
        jd_cat = set(skills) & jd_tech
        resume_cat = set(skills) & resume_tech
        if jd_cat:
            score = len(resume_cat & jd_cat) / len(jd_cat) * 100
            category_scores[category] = {
                "score": round(score),
                "matched": list(resume_cat & jd_cat),
                "missing": list(jd_cat - resume_cat)
            }

    return {
        "overall_score": round(overall_score),
        "technical_score": round(tech_score),
        "soft_score": round(soft_score),
        "matched_skills": sorted(list(matched_all)),
        "missing_skills": sorted(list(missing_all)),
        "missing_technical": sorted(list(missing_tech)),
        "missing_soft": sorted(list(missing_soft)),
        "extra_skills": sorted(list(extra_skills)),
        "category_scores": category_scores,
        "total_jd_skills": len(jd_all),
        "total_resume_skills": len(resume_all),
        "total_matched": len(matched_all),
    }


def score_label(score: int) -> tuple:
    """Return a human-readable label and color for a score."""
    if score >= 80:
        return "Excellent Match", "#22c55e"
    elif score >= 60:
        return "Good Match", "#84cc16"
    elif score >= 40:
        return "Partial Match", "#f59e0b"
    else:
        return "Needs Improvement", "#ef4444"
