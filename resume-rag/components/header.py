"""
Top Navigation Bar (with interactive Notifications & Profile popovers) and Hero Banner components.
"""
import streamlit as st
from typing import Optional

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

_HERO_SVG = """<svg width="160" height="118" viewBox="0 0 180 135" fill="none" xmlns="http://www.w3.org/2000/svg">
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


def render_top_navbar(
    current_page: str = "Dashboard",
    candidate_count: int = 0,
    api_connected: bool = False,
    has_jd: bool = False,
    db_manager: Optional[object] = None,
):
    """Renders the compact white top navigation bar with working Notifications & Profile popovers."""
    page_title = _PAGE_DISPLAY_TITLES.get(current_page, current_page)

    with st.container(key="ts_topbar_box"):
        col_left, col_notif, col_profile = st.columns([6.2, 1.35, 1.45], vertical_alignment="center")

        with col_left:
            st.markdown(
                f"""<div class="ts-topbar-left">
<div class="ts-topbar-icon">
<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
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
</div>""",
                unsafe_allow_html=True,
            )

        with col_notif:
            logs = db_manager.get_upload_logs(limit=4) if db_manager is not None else []
            alert_count = len(logs) + (0 if api_connected else 1)
            notif_label = f"Alerts ({alert_count})" if alert_count > 0 else "Alerts"
            with st.popover(notif_label, use_container_width=True):
                st.markdown("**System Notifications**")
                if not api_connected:
                    st.warning("Gemini API Key is missing. Configure it in Settings.")
                    if st.button("Open Settings", key="notif_goto_settings", use_container_width=True):
                        st.session_state.nav_selection = "Settings"
                        st.rerun()
                else:
                    st.success("Gemini 2.5 Flash LLM is connected.")

                if has_jd:
                    st.info("Active Job Description is loaded for matching.")

                if logs:
                    st.markdown("**Recent Activity**")
                    for log in logs:
                        status = log.get("status", "Info")
                        fname = log.get("filename", "Unknown")
                        msg = log.get("message", "")
                        badge = "✓" if status == "Success" else ("!" if status == "Failed" else "•")
                        st.caption(f"{badge} **{fname}** — {status} ({msg})")
                else:
                    st.caption("No recent resume ingestion activity.")

        with col_profile:
            profile_name = st.session_state.get("recruiter_name", "Naveen K.")
            parts = [p for p in profile_name.strip().split() if p]
            initials = (parts[0][0] + parts[-1][0]).upper() if len(parts) >= 2 else (parts[0][:2].upper() if parts else "NK")
            with st.popover(f"{initials} • {profile_name}", use_container_width=True):
                st.markdown(f"**{profile_name}**")
                st.caption("Talent Acquisition • Recruiter Suite")
                st.markdown("---")
                shortlisted = len(db_manager.get_shortlisted_ids()) if db_manager is not None else 0
                st.markdown(f"- **Indexed Candidates:** {candidate_count}")
                st.markdown(f"- **Shortlisted:** {shortlisted}")
                st.markdown(f"- **LLM Status:** {'Connected' if api_connected else 'Offline'}")
                new_name = st.text_input("Display Name", value=profile_name, key="profile_name_input")
                if new_name.strip() and new_name.strip() != profile_name:
                    st.session_state["recruiter_name"] = new_name.strip()
                    st.rerun()
                st.markdown("---")
                p_c1, p_c2 = st.columns(2)
                with p_c1:
                    if st.button("Library", key="prof_goto_lib", use_container_width=True):
                        st.session_state.nav_selection = "Resume Library"
                        st.rerun()
                with p_c2:
                    if st.button("Settings", key="prof_goto_set", use_container_width=True):
                        st.session_state.nav_selection = "Settings"
                        st.rerun()


def render_app_header(
    candidate_count: int,
    api_connected: bool,
    has_jd: bool = False,
    current_page: str = "Dashboard",
    db_manager: Optional[object] = None,
):
    """Renders the compact top bar and purple gradient hero banner."""
    render_top_navbar(
        current_page=current_page,
        candidate_count=candidate_count,
        api_connected=api_connected,
        has_jd=has_jd,
        db_manager=db_manager,
    )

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
