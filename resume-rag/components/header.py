"""
Top Navigation Bar and Hero Banner components for TalentSync AI Suite.
"""
import streamlit as st

_PAGE_DISPLAY_TITLES = {
    "Dashboard": "Executive Dashboard",
    "Upload Resumes": "Resume Processing",
    "Resume Library": "Resume Library",
    "AI Resume Chatbot": "AI Resume Chatbot",
    "Candidate Search": "Candidate Search",
    "ATS Resume Ranking": "ATS Resume Ranking",
    "Job Description Matching": "Job Description Matching",
    "Candidate Comparison": "Candidate Comparison",
    "Analytics": "Pipeline Analytics",
    "Settings": "System Settings",
}

_HERO_SVG = """<svg width="165" height="122" viewBox="0 0 180 135" fill="none" xmlns="http://www.w3.org/2000/svg">
<ellipse cx="92" cy="116" rx="64" ry="11" fill="rgba(167,139,250,0.22)"/>
<rect x="34" y="22" width="76" height="92" rx="10" fill="rgba(255,255,255,0.14)" stroke="rgba(255,255,255,0.28)"/>
<rect x="46" y="14" width="78" height="94" rx="10" fill="#F8FAFC" stroke="rgba(255,255,255,0.65)" stroke-width="1.5"/>
<rect x="57" y="27" width="22" height="22" rx="6" fill="#6C4BF4"/>
<circle cx="68" cy="35" r="4" fill="#FFFFFF"/>
<path d="M61 45C61 42.2 64.1 40.5 68 40.5C71.9 40.5 75 42.2 75 45" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round"/>
<rect x="86" y="29" width="28" height="5" rx="2.5" fill="#CBD5E1"/>
<rect x="86" y="38" width="20" height="4" rx="2" fill="#E2E8F0"/>
<rect x="57" y="58" width="56" height="5" rx="2.5" fill="#CBD5E1"/>
<rect x="57" y="68" width="46" height="5" rx="2.5" fill="#E2E8F0"/>
<rect x="57" y="78" width="52" height="5" rx="2.5" fill="#E2E8F0"/>
<rect x="57" y="88" width="34" height="5" rx="2.5" fill="#C7D2FE"/>
<circle cx="122" cy="78" r="22" fill="rgba(108,75,244,0.22)" stroke="#C4B5FD" stroke-width="3.5"/>
<circle cx="122" cy="78" r="15" fill="rgba(255,255,255,0.16)"/>
<line x1="138" y1="94" x2="154" y2="110" stroke="#DDD6FE" stroke-width="6" stroke-linecap="round"/>
</svg>"""


def render_top_navbar(current_page: str = "Dashboard"):
    """Renders the compact white top navigation bar with breadcrumb and user chip."""
    page_title = _PAGE_DISPLAY_TITLES.get(current_page, current_page)
    topbar_html = f"""<div class="ts-topbar">
<div class="ts-topbar-left">
<div class="ts-topbar-icon">
<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/>
</svg>
</div>
<div>
<div class="ts-topbar-title">{page_title}</div>
<div class="ts-topbar-breadcrumb">
<span>Home</span>
<span>›</span>
<span style="color:#4F46E5; font-weight:600;">{current_page}</span>
</div>
</div>
</div>
<div class="ts-topbar-right">
<div class="ts-notif-btn" title="System Notifications">
<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/>
</svg>
<span class="ts-notif-dot"></span>
</div>
<div class="ts-user-chip">
<div class="ts-user-avatar">NK</div>
<span style="font-size:0.8rem; font-weight:600; color:#111827;">Recruiter</span>
</div>
</div>
</div>"""
    st.markdown(topbar_html, unsafe_allow_html=True)


def render_app_header(candidate_count: int, api_connected: bool, has_jd: bool = False, current_page: str = "Dashboard"):
    """Renders the compact top bar and purple gradient hero banner."""
    render_top_navbar(current_page)

    if api_connected:
        llm_badge = '<span class="ts-badge ts-badge-success"><span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:#4ADE80;"></span> Gemini 2.5 Flash Connected</span>'
    else:
        llm_badge = '<span class="ts-badge ts-badge-danger"><span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:#F87171;"></span> API Key Required</span>'

    jd_badge = '<span class="ts-badge ts-badge-primary">Active JD Loaded</span>' if has_jd else ""
    cands_badge = f'<span class="ts-badge ts-badge-primary">{candidate_count} Candidates Indexed</span>'

    hero_html = f"""<div class="ts-hero">
<div class="ts-hero-content">
<div class="ts-hero-tag-row">
<span class="ts-hero-pill-tag">AI PLATFORM</span>
<span class="ts-hero-sub-tag">ChromaDB Vector + SQLite Hybrid</span>
</div>
<h1 class="ts-hero-title">TalentSync AI • Recruiter Suite</h1>
<p class="ts-hero-desc">Intelligent resume ingestion, semantic vector search, ATS scoring &amp; conversational RAG</p>
<div class="ts-hero-badges">
{llm_badge}
{cands_badge}
{jd_badge}
</div>
</div>
<div class="ts-hero-art">{_HERO_SVG}</div>
</div>"""

    st.markdown(hero_html, unsafe_allow_html=True)
