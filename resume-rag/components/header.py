"""
Header component for TalentSync AI Suite.
"""
import streamlit as st


def render_app_header(candidate_count: int, api_connected: bool, has_jd: bool = False):
    """Renders the top enterprise branding and real-time status bar."""
    if api_connected:
        llm_badge = '<span class="ts-badge ts-badge-success"><span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:#10b981;box-shadow:0 0 8px #10b981;"></span> Gemini 2.5 Flash Online</span>'
    else:
        llm_badge = '<span class="ts-badge ts-badge-danger"><span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:#f43f5e;"></span> API Key Required</span>'

    jd_badge = '<span class="ts-badge ts-badge-warning">📋 Active JD</span>' if has_jd else ""
    cands_badge = f'<span class="ts-badge ts-badge-primary">👥 {candidate_count} Candidates Indexed</span>'

    header_html = f"""<div class="ts-header">
<div style="flex:1 1 420px; min-width:280px;">
<div style="display:flex; align-items:center; gap:0.65rem; margin-bottom:0.35rem;">
<span style="background:linear-gradient(135deg,#6366f1,#8b5cf6); color:#fff; font-size:0.7rem; font-weight:800; padding:0.2rem 0.55rem; border-radius:6px; letter-spacing:0.06em; text-transform:uppercase;">AI Platform</span>
<span style="color:#94a3b8; font-size:0.78rem; font-weight:500;">ChromaDB Vector + SQLite Hybrid</span>
</div>
<div style="color:#ffffff; font-size:2rem; font-weight:800; margin:0; white-space:normal; line-height:1.2; letter-spacing:-0.03em;">TalentSync AI • Recruiter Suite</div>
<div style="color:#cbd5e1; font-size:0.94rem; margin-top:0.35rem; font-weight:400;">Intelligent resume ingestion, semantic vector search, ATS scoring & conversational RAG</div>
</div>
<div style="display:flex; flex-direction:column; align-items:flex-end; gap:0.5rem; flex-shrink:0;">
<div style="display:flex; gap:0.5rem; flex-wrap:wrap; justify-content:flex-end;">
{llm_badge}
{cands_badge}
{jd_badge}
</div>
</div>
</div>"""

    st.markdown(header_html, unsafe_allow_html=True)
