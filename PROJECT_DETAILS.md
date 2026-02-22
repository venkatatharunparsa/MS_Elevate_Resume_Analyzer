# 📄 Resume Analyzer: Technical Overview & Implementation

## 📌 Project Overview
The **Resume Analyzer** is a sophisticated, AI-driven tool designed to bridge the gap between job seekers and employers. By leveraging Natural Language Processing (NLP) and Generative AI, the application provides an objective, data-backed analysis of how well a resume aligns with a specific job description (JD). 

It doesn't just look for keywords; it understands skill categories, identifies missing competencies, and provides human-like feedback to help candidates improve their applications.

---

## 🛠 Tech Stack
The project is built with a modern Python-based stack prioritized for speed, accuracy, and rich data visualization.

| Component | Technology | Purpose |
| :--- | :--- | :--- |
| **Frontend** | [Streamlit](https://streamlit.io/) | Interactive web interface |
| **AI Backend** | [Anthropic Claude API](https://www.anthropic.com/api) | High-level resume analysis & feedback |
| **NLP Engine** | [spaCy](https://spacy.io/) | Text processing and entity handling |
| **PDF Parsing** | [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/) | High-fidelity text extraction from PDFs |
| **DOCX Parsing** | [python-docx](https://python-docx.readthedocs.io/) | Structure-aware extraction from Word files |
| **Visualizations** | [Plotly](https://plotly.com/) | Dynamic gauge and bar charts |
| **Unit Testing** | [unittest](https://docs.python.org/3/library/unittest.html) | Reliability and logic verification |

---

## 🏗 Project Architecture

The project follows a modular architecture to separate concerns between UI, data extraction, and logic.

```text
resume-analyzer/
├── app.py                  # Main Entry Point: Coordinates UI and Logic
├── analyzer/               # Core Logic Engine
│   ├── extractor.py        # Text extraction for PDF, DOCX, and TXT
│   ├── skills.py           # Matching logic and weighted scoring
│   └── ai_feedback.py      # LLM Integration (Claude API)
├── data/                   # Knowledge Base
│   └── skills_database.py  # Master list of 150+ skills and categories
├── tests/                  # Verification Suite
│   └── test_analyzer.py    # Industrial-standard unit tests
└── requirements.txt        # Dependency Management
```

---

## 🧠 Core Engineering Logic

### 1. Multi-Format Text Extraction
The system uses specialized drivers to ensure text is extracted cleanly across formats:
- **PDFs**: Uses `PyMuPDF` to traverse document pages and extract text while preserving as much structure as possible.
- **DOCX**: Uses `python-docx` to iterate through paragraphs, ensuring bullet points and headers are captured.
- **Cleaning**: A regex-based post-processing layer removes non-printable characters and normalizes whitespace.

### 2. The Skill Matching Engine
The engine uses a **Dictionary-Driven Keyword Analysis** approach:
1.  **Skill Discovery**: The application tokenizes both the resume and the job description.
2.  **Normalization**: All text is lowercased and matched against a master `skills_database.py`.
3.  **Cross-Referencing**: It identifies:
    - **Matched Skills**: Present in both.
    - **Missing Skills**: Present in JD but missing in Resume.
    - **Bonus Skills**: Present in Resume but not required by JD.

### 3. Weighted Scoring Formula
To provide a realistic assessment, the analyzer applies a weighted model:
- **Technical Score (70%)**: Focuses on core hard skills (e.g., Python, AWS, SQL).
- **Soft Skills Score (30%)**: Evaluates professional competencies (e.g., Leadership, Communication).

**Formula:**
`Overall = (Technical_Match * 0.70) + (Soft_Skill_Match * 0.30)`

### 4. Generative AI Feedback (LLM Layer)
Once the data is processed, the system sends a structured prompt to **Claude AI**. It provides:
- **Strengths**: Evidence-based praise of the candidate's experience.
- **Quick Wins**: Immediate changes to make the resume more "searchable" for ATS.
- **Role Suggestions**: Alternative job titles based on the candidate's actual skill profile.

---

## 📊 Feature Deep-Dive

### **Performance Visualization**
Using **Plotly**, the app renders:
- A **Match Gauge Chart** for immediate visual impact.
- A **Category Breakdown Bar Chart**, showing exactly where the candidate is strongest (e.g., strong in "Databases" but needs improvement in "Cloud/DevOps").

### **Skill Category Intelligence**
The database categorizes skills into logic blocks:
- **Programming Languages**
- **Web Frameworks**
- **Databases**
- **Cloud & DevOps**
- **ML & AI**
- **Tools & Other**

### **Professional Reliability**
The project includes a `tests/` directory with automated unit tests. These tests ensure that any changes to the extraction or scoring logic do not introduce regressions, making the codebase maintainable and production-ready.

---

## 🛡 Security & Privacy
- **Local Processing**: Resumes are processed in-memory and are not stored on any server.
- **Secret Management**: API keys are handled via specialized `.env` files or Streamlit secrets, ensuring credentials are never exposed in the source code.

---
Built by **Tharun Parsa** | **MS Elevate AICTE Internship 2026**
