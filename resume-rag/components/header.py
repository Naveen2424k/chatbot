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

    header_html = f"""<div style="background:linear-gradient(135deg, rgba(30, 27, 75, 0.95) 0%, rgba(15, 23, 42, 0.98) 100%); border:1px solid rgba(99, 102, 241, 0.25); border-radius:18px; padding:1.5rem 2rem; margin-bottom:2rem; box-shadow:0 10px 30px -10px rgba(15, 23, 42, 0.5); display:flex; flex-wrap:wrap; gap:1.25rem; align-items:center; justify-content:space-between; width:100%; box-sizing:border-box;">
<div style="flex:1 1 450px; min-width:320px;">
<div style="color:#ffffff; font-size:2rem; font-weight:800; margin:0; white-space:normal; line-height:1.2; letter-spacing:-0.03em;">TalentSync AI • Recruiter Suite</div>
<div style="color:#94a3b8; font-size:0.95rem; margin-top:0.35rem; font-weight:400;">Next-generation RAG resume intelligence, hybrid semantic search, and ATS candidate ranking</div>
</div>
<div style="display:flex; flex-direction:column; align-items:flex-end; gap:0.5rem; flex-shrink:0;">
<div style="display:flex; gap:0.5rem; flex-wrap:wrap; justify-content:flex-end;">
{llm_badge}
{cands_badge}
{jd_badge}
</div>
<span style="font-size:0.75rem; color:#64748b; font-weight:500;">ChromaDB Vector Store + SQLite Relational</span>
</div>
</div>"""

    st.markdown(header_html, unsafe_allow_html=True)
