import unittest
import os
import sys

# Add the project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from analyzer.extractor import clean_text, extract_sections
from analyzer.skills import extract_skills, compute_match_score

class TestAnalyzer(unittest.TestCase):
    def test_clean_text(self):
        raw_text = "Hello    World\n\n\nNew Line"
        cleaned = clean_text(raw_text)
        self.assertEqual(cleaned, "Hello World\n\nNew Line")

    def test_extract_sections(self):
        resume_text = """
        SUMMARY
        I am a developer.
        EXPERIENCE
        Worked at TechCorp.
        SKILLS
        Python, SQL
        """
        sections = extract_sections(resume_text)
        self.assertIn("summary", sections)
        self.assertIn("experience", sections)
        self.assertIn("skills", sections)

    def test_skill_extraction(self):
        text = "Proficient in Python, AWS, and Communication."
        skills = extract_skills(text)
        # The database uses lowercase for matching
        self.assertIn("python", skills["technical"])
        self.assertIn("aws", skills["technical"])
        self.assertIn("communication", skills["soft"])

    def test_match_score_calculation(self):
        resume_skills = {"technical": ["python", "sql"], "soft": ["leadership"]}
        jd_skills = {"technical": ["python", "aws"], "soft": ["leadership"]}
        
        report = compute_match_score(resume_skills, jd_skills)
        
        self.assertGreater(report["overall_score"], 0)
        self.assertIn("python", report["matched_skills"])
        self.assertIn("aws", report["missing_skills"])


if __name__ == "__main__":
    unittest.main()
