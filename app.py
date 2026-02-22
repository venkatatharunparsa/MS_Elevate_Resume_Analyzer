"""
app.py — Resume Analyzer: Main Streamlit application
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

from analyzer.extractor import extract_text, extract_sections
from analyzer.skills import extract_skills, compute_match_score, score_label
from analyzer.ai_feedback import analyze_with_claude, generate_cover_letter_tips

# ── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .score-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 16px;
        text-align: center;
        margin-bottom: 1rem;
    }
    .score-number {
        font-size: 4rem;
        font-weight: 900;
        line-height: 1;
    }
    .score-label {
        font-size: 1.2rem;
        opacity: 0.9;
        margin-top: 0.5rem;
    }
    .skill-chip {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        margin: 3px;
        font-weight: 500;
    }
    .chip-green { background: #dcfce7; color: #166534; }
    .chip-red   { background: #fee2e2; color: #991b1b; }
    .chip-blue  { background: #dbeafe; color: #1e40af; }
    .section-header {
        font-size: 1.1rem;
        font-weight: 700;
        color: #374151;
        margin: 1rem 0 0.5rem 0;
        padding-bottom: 0.3rem;
        border-bottom: 2px solid #e5e7eb;
    }
    .verdict-badge {
        display: inline-block;
        padding: 6px 18px;
        border-radius: 30px;
        font-weight: 700;
        font-size: 1rem;
    }
    div[data-testid="stExpander"] { border-radius: 10px; }
</style>
""", unsafe_allow_html=True)


# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Settings")

    api_key_input = st.text_input(
        "Anthropic API Key",
        type="password",
        placeholder="sk-ant-...",
        help="Get your key at console.anthropic.com"
    )
    if api_key_input:
        import os
        os.environ["ANTHROPIC_API_KEY"] = api_key_input
        st.success("API key set!")

    st.markdown("---")
    st.markdown("### How it works")
    st.markdown("""
1. Upload your resume (PDF/DOCX/TXT)
2. Paste the job description
3. Click **Analyze**
4. Get your match score + AI feedback
""")
    st.markdown("---")
    st.markdown("### About")
    st.caption("Built for MS Elevate AICTE Internship 2026")


# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown('<p class="main-header">📄 Resume Analyzer</p>', unsafe_allow_html=True)
st.markdown("**AI-powered resume analysis** — know exactly how well your resume matches any job.")
st.markdown("---")


# ── Input Section ──────────────────────────────────────────────────────────────
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("### 📋 Your Resume")
    upload_tab, paste_tab = st.tabs(["📁 Upload File", "✏️ Paste Text"])

    resume_text = ""
    with upload_tab:
        uploaded_file = st.file_uploader(
            "Upload PDF, DOCX, or TXT",
            type=["pdf", "docx", "txt"],
            help="Your file is processed locally and never stored."
        )
        if uploaded_file:
            try:
                resume_text = extract_text(uploaded_file)
                st.success(f"Extracted {len(resume_text.split())} words from {uploaded_file.name}")
                with st.expander("Preview extracted text"):
                    st.text(resume_text[:1000] + "..." if len(resume_text) > 1000 else resume_text)
            except Exception as e:
                st.error(str(e))

    with paste_tab:
        pasted = st.text_area(
            "Paste your resume text here",
            height=250,
            placeholder="Paste your full resume content..."
        )
        if pasted:
            resume_text = pasted

with col2:
    st.markdown("### 💼 Job Description")
    job_title = st.text_input("Job Title (optional)", placeholder="e.g. Data Scientist, Backend Engineer")
    job_description = st.text_area(
        "Paste the full job description",
        height=280,
        placeholder="Paste the job description you're applying for..."
    )

st.markdown("---")


# ── Analyze Button ─────────────────────────────────────────────────────────────
analyze_col, _ = st.columns([1, 3])
with analyze_col:
    analyze_btn = st.button("🔍 Analyze Resume", type="primary", use_container_width=True)

if analyze_btn:
    # Validation
    if not resume_text.strip():
        st.error("Please upload or paste your resume first.")
        st.stop()
    if not job_description.strip():
        st.error("Please paste the job description.")
        st.stop()

    # ── Run Analysis ───────────────────────────────────────────────────────────
    with st.spinner("Analyzing your resume..."):
        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(job_description)
        match_report = compute_match_score(resume_skills, jd_skills)

    if "error" in match_report:
        st.error(match_report["error"])
        st.stop()

    # ── AI Feedback ────────────────────────────────────────────────────────────
    ai_result = {}
    api_key = __import__('os').getenv("ANTHROPIC_API_KEY", "")
    if api_key and api_key != "your_api_key_here":
        with st.spinner("Getting AI feedback from Claude..."):
            ai_result = analyze_with_claude(resume_text, job_description, match_report, job_title)
    else:
        st.info("💡 Add your Anthropic API key in the sidebar to get AI-powered feedback.")

    # ══════════════════════════════════════════════════════════════════════════
    # RESULTS
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("## 📊 Analysis Results")
    st.markdown("---")

    # ── Row 1: Score cards ────────────────────────────────────────────────────
    c1, c2, c3, c4 = st.columns(4)
    overall = match_report["overall_score"]
    label, color = score_label(overall)

    with c1:
        st.markdown(f"""
        <div class="score-card">
            <div class="score-number">{overall}%</div>
            <div class="score-label">{label}</div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.metric("Technical Score", f"{match_report['technical_score']}%")
        st.metric("Soft Skills Score", f"{match_report['soft_score']}%")
    with c3:
        st.metric("Skills Matched", f"{match_report['total_matched']} / {match_report['total_jd_skills']}")
        st.metric("Your Total Skills", match_report['total_resume_skills'])
    with c4:
        if ai_result and "overall_verdict" in ai_result:
            verdict = ai_result["overall_verdict"]
            v_color = {
                "Strong Fit": "#22c55e",
                "Moderate Fit": "#84cc16",
                "Needs Work": "#f59e0b",
                "Not a Fit": "#ef4444"
            }.get(verdict, "#6b7280")
            st.markdown(f"""
            <p class="section-header">AI Verdict</p>
            <span class="verdict-badge" style="background:{v_color}22; color:{v_color}; border: 2px solid {v_color}">
                {verdict}
            </span>
            """, unsafe_allow_html=True)

    st.markdown("---")

    # ── Row 2: Skills breakdown + Chart ──────────────────────────────────────
    left, right = st.columns([1.2, 0.8], gap="large")

    with left:
        st.markdown('<p class="section-header">✅ Matched Skills</p>', unsafe_allow_html=True)
        if match_report["matched_skills"]:
            chips = " ".join([
                f'<span class="skill-chip chip-green">{s}</span>'
                for s in match_report["matched_skills"]
            ])
            st.markdown(chips, unsafe_allow_html=True)
        else:
            st.caption("No matching skills found.")

        st.markdown('<p class="section-header">❌ Missing Skills (from JD)</p>', unsafe_allow_html=True)
        if match_report["missing_skills"]:
            chips = " ".join([
                f'<span class="skill-chip chip-red">{s}</span>'
                for s in match_report["missing_skills"]
            ])
            st.markdown(chips, unsafe_allow_html=True)
        else:
            st.success("You have all the skills mentioned in the JD!")

        st.markdown('<p class="section-header">💡 Bonus Skills (yours, not in JD)</p>', unsafe_allow_html=True)
        if match_report["extra_skills"]:
            chips = " ".join([
                f'<span class="skill-chip chip-blue">{s}</span>'
                for s in list(match_report["extra_skills"])[:15]
            ])
            st.markdown(chips, unsafe_allow_html=True)

    with right:
        # Gauge chart
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=overall,
            domain={"x": [0, 1], "y": [0, 1]},
            title={"text": "Match Score", "font": {"size": 18}},
            gauge={
                "axis": {"range": [0, 100], "tickwidth": 1},
                "bar": {"color": color},
                "bgcolor": "white",
                "steps": [
                    {"range": [0, 40], "color": "#fee2e2"},
                    {"range": [40, 60], "color": "#fef9c3"},
                    {"range": [60, 80], "color": "#dcfce7"},
                    {"range": [80, 100], "color": "#bbf7d0"},
                ],
                "threshold": {
                    "line": {"color": "black", "width": 3},
                    "thickness": 0.75,
                    "value": overall
                }
            }
        ))
        fig.update_layout(height=280, margin=dict(t=30, b=0, l=20, r=20))
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ── Category Breakdown Bar Chart ──────────────────────────────────────────
    if match_report["category_scores"]:
        st.markdown("### 📈 Score by Skill Category")
        cat_data = match_report["category_scores"]
        df = pd.DataFrame([
            {"Category": k.replace("_", " ").title(), "Score": v["score"]}
            for k, v in cat_data.items()
        ]).sort_values("Score", ascending=True)

        fig2 = px.bar(
            df, x="Score", y="Category", orientation="h",
            color="Score",
            color_continuous_scale=["#ef4444", "#f59e0b", "#22c55e"],
            range_color=[0, 100],
            text="Score"
        )
        fig2.update_traces(texttemplate="%{text}%", textposition="outside")
        fig2.update_layout(
            height=300,
            margin=dict(t=10, b=10, l=10, r=40),
            showlegend=False,
            coloraxis_showscale=False,
            xaxis=dict(range=[0, 115])
        )
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown("---")

    # ── AI Feedback Section ───────────────────────────────────────────────────
    if ai_result and "error" not in ai_result:
        st.markdown("### 🤖 AI Feedback (Powered by Claude)")

        if ai_result.get("summary"):
            st.info(ai_result["summary"])

        fb_col1, fb_col2 = st.columns(2)

        with fb_col1:
            if ai_result.get("strengths"):
                st.markdown("**💪 Your Strengths**")
                for s in ai_result["strengths"]:
                    st.markdown(f"- {s}")

            if ai_result.get("quick_wins"):
                st.markdown("**⚡ Quick Wins (fix today)**")
                for q in ai_result["quick_wins"]:
                    st.markdown(f"- {q}")

        with fb_col2:
            if ai_result.get("gaps"):
                st.markdown("**🎯 Key Gaps to Address**")
                for g in ai_result["gaps"]:
                    st.markdown(f"- {g}")

            if ai_result.get("suggested_roles"):
                st.markdown("**🔀 Better-Fit Roles for You**")
                for r in ai_result["suggested_roles"]:
                    st.markdown(f"- {r}")

        st.markdown("---")

        # Cover letter tips
        with st.expander("📝 Cover Letter Tips (AI-generated)"):
            with st.spinner("Generating cover letter tips..."):
                tips = generate_cover_letter_tips(resume_text, job_description, job_title)
            st.markdown(tips)

    elif "error" in ai_result:
        st.warning(f"AI Feedback unavailable: {ai_result['error']}")

    # ── Raw Extracted Skills ──────────────────────────────────────────────────
    with st.expander("🔬 View All Extracted Skills"):
        e1, e2 = st.columns(2)
        with e1:
            st.markdown("**From your resume:**")
            st.write("Technical:", resume_skills["technical"])
            st.write("Soft:", resume_skills["soft"])
        with e2:
            st.markdown("**From job description:**")
            st.write("Technical:", jd_skills["technical"])
            st.write("Soft:", jd_skills["soft"])

else:
    # ── Landing state ──────────────────────────────────────────────────────────
    st.markdown("""
    <div style="text-align:center; padding: 3rem; color: #9ca3af;">
        <div style="font-size: 4rem;">📄</div>
        <div style="font-size: 1.2rem; font-weight: 600; margin-top: 1rem;">
            Upload your resume and paste a job description to get started
        </div>
        <div style="font-size: 0.9rem; margin-top: 0.5rem;">
            Get your match score, skill gaps, and AI-powered improvement tips in seconds
        </div>
    </div>
    """, unsafe_allow_html=True)
