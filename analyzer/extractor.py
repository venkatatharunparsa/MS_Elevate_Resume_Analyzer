"""
extractor.py — Handles text extraction from PDF, DOCX, and plain text.
"""

import re


def extract_from_pdf(file_bytes: bytes) -> str:
    """Extract text from PDF bytes using PyMuPDF."""
    try:
        import fitz  # PyMuPDF
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return clean_text(text)
    except Exception as e:
        raise ValueError(f"Could not read PDF: {e}")


def extract_from_docx(file_bytes: bytes) -> str:
    """Extract text from DOCX bytes using python-docx."""
    try:
        import io
        from docx import Document
        doc = Document(io.BytesIO(file_bytes))
        text = "\n".join([para.text for para in doc.paragraphs])
        return clean_text(text)
    except Exception as e:
        raise ValueError(f"Could not read DOCX: {e}")


def extract_text(uploaded_file) -> str:
    """
    Main entry point. Accepts a Streamlit UploadedFile object.
    Detects file type and routes to the right extractor.
    """
    file_bytes = uploaded_file.read()
    name = uploaded_file.name.lower()

    if name.endswith(".pdf"):
        return extract_from_pdf(file_bytes)
    elif name.endswith(".docx"):
        return extract_from_docx(file_bytes)
    elif name.endswith(".txt"):
        return clean_text(file_bytes.decode("utf-8", errors="ignore"))
    else:
        raise ValueError("Unsupported file type. Please upload PDF, DOCX, or TXT.")


def clean_text(text: str) -> str:
    """Remove excessive whitespace and non-printable characters."""
    text = re.sub(r'[^\x09\x0A\x0D\x20-\x7E]', ' ', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'[ \t]{2,}', ' ', text)
    return text.strip()


def extract_sections(text: str) -> dict:
    """Split resume into sections like Experience, Education, Skills."""
    section_patterns = {
        "experience": r"(work experience|experience|employment|work history)",
        "education":  r"(education|academic|qualification|degree)",
        "skills":     r"(skills|technical skills|core competencies|technologies)",
        "projects":   r"(projects|personal projects|academic projects)",
        "summary":    r"(summary|objective|profile|about me)",
        "certifications": r"(certifications|certificates|licenses)",
    }

    lines = text.split('\n')
    sections = {}
    current_section = "general"
    sections[current_section] = []

    for line in lines:
        line_lower = line.strip().lower()
        matched = False
        for section, pattern in section_patterns.items():
            if re.search(pattern, line_lower) and len(line.strip()) < 60:
                current_section = section
                sections[current_section] = []
                matched = True
                break
        if not matched:
            sections[current_section].append(line)

    return {k: '\n'.join(v).strip() for k, v in sections.items() if v}