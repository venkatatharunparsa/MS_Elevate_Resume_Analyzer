# 📄 Resume Analyzer

An AI-powered web application that analyzes resumes against job descriptions — providing match scores, skill gap analysis, and personalized feedback powered by Claude AI.

## ✨ Key Features

- **Match Score** — Overall percentage match calculated using weighted technical and soft skills.
- **Skill Gap Analysis** — Direct comparison of skills present in the resume vs. requirements in the job description.
- **Category Breakdown** — Detailed scores across Programming, ML/AI, Cloud, Databases, and more.
- **AI-Powered Feedback** — Detailed analysis of strengths, gaps, and "quick wins" for resume improvement using Claude AI.
- **Cover Letter Guidance** — AI-generated bullet points tailored to the job description to maximize impact.
- **Multi-format Support** — Supports PDF, DOCX, and TXT resume formats.

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/resume-analyzer.git
cd resume-analyzer

# Setup virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 2. Configuration

Create a `.env` file in the root directory based on `.env.example`:
```bash
ANTHROPIC_API_KEY=your_api_key_here
```

### 3. Usage

Run the Streamlit application:
```bash
streamlit run app.py
```

## 🧪 Testing

The project includes a suite of unit tests to ensure reliability. You can run them using `pytest`:

```bash
pytest
```

## 🛠 Tech Stack

| Component | Technology |
|---|---|
| **UI Framework** | Streamlit |
| **Logic** | Python |
| **AI/ML Engine** | Anthropic Claude API |
| **Parsing** | PyMuPDF (fitz), python-docx |
| **NLP** | spaCy |
| **Data Viz** | Plotly |

## 📊 Evaluation Logic

The analyzer uses a weighted scoring model:
- **Technical Skills**: 70% weight
- **Soft Skills**: 30% weight

## 📄 License

This project is licensed under the MIT License.

---
Built for **MS Elevate AICTE Internship 2026** | Powered by Claude AI
