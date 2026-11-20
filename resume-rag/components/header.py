"""
Header component for TalentSync AI Suite.
"""
import streamlit as st

def render_app_header(candidate_count: int, api_connected: bool, has_jd: bool = False):
    """Renders the top enterprise branding and real-time status bar."""
    if api_connected:
        llm_badge = '<span class="ts-badge ts-badge-success"><span style="display:inline-block;width:6px;height:6px;border-radius:50%;background:#10b981;box-shadow:0 0 8px #10b981;"></span> Gemini 2.5 Flash Connected</span>'
    else:
        llm_badge = '<span class="ts-badge ts-badge-danger"><span style="display:inline-block;width:6px;height:6px;border-radius:50%;background:#f43f5e;"></span> API Key Required</span>'

    jd_badge = '<span class="ts-badge ts-badge-primary">📋 Active Job Description</span>' if has_jd else ""
    cands_badge = f'<span class="ts-badge ts-badge-primary">👥 {candidate_count} Candidates Indexed</span>'

    header_html = f"""<div class="ts-header">
<div class="ts-header-title-box">
<h1 class="ts-header-title">TalentSync AI • Recruiter Suite</h1>
<p class="ts-header-sub">Next-generation RAG resume intelligence, hybrid semantic search, and ATS candidate ranking</p>
</div>
<div class="ts-header-badges-box">
<div style="display:flex; gap:0.5rem; flex-wrap:wrap; justify-content:flex-end;">
{llm_badge}
{cands_badge}
{jd_badge}
</div>
<span style="font-size:0.75rem; color:#64748b; font-weight:500;">ChromaDB Vector Store + SQLite Relational</span>
</div>
</div>"""

    st.markdown(header_html, unsafe_allow_html=True)
