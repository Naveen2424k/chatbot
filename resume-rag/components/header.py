"""
Unified Top Workspace Bar with live status indicators, interactive Notifications, and Profile menu.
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


def render_app_header(
    candidate_count: int,
    api_connected: bool,
    has_jd: bool = False,
    current_page: str = "Dashboard",
    db_manager: Optional[object] = None,
):
    """Renders the unified, compact workspace header bar with live status, alerts, and profile."""
    page_title = _PAGE_DISPLAY_TITLES.get(current_page, current_page)

    if api_connected:
        llm_chip = '<span style="display:inline-flex;align-items:center;gap:5px;padding:3px 9px;border-radius:9999px;font-size:0.72rem;font-weight:600;background:#DCFCE7;color:#15803D;border:1px solid #BBF7D0;white-space:nowrap;"><span style="width:6px;height:6px;border-radius:50%;background:#16A34A;"></span>Gemini Online</span>'
    else:
        llm_chip = '<span style="display:inline-flex;align-items:center;gap:5px;padding:3px 9px;border-radius:9999px;font-size:0.72rem;font-weight:600;background:#FEE2E2;color:#B91C1C;border:1px solid #FECACA;white-space:nowrap;"><span style="width:6px;height:6px;border-radius:50%;background:#EF4444;"></span>API Key Required</span>'

    cands_chip = f'<span style="display:inline-flex;align-items:center;padding:3px 9px;border-radius:9999px;font-size:0.72rem;font-weight:600;background:#EEF2FF;color:#4338CA;border:1px solid #C7D2FE;white-space:nowrap;">{candidate_count} Indexed</span>'
    jd_chip = '<span style="display:inline-flex;align-items:center;padding:3px 9px;border-radius:9999px;font-size:0.72rem;font-weight:600;background:#FEF3C7;color:#92400E;border:1px solid #FDE68A;white-space:nowrap;">Active JD</span>' if has_jd else ""

    with st.container(key="ts_topbar_box"):
        col_left, col_status, col_notif, col_profile = st.columns([3.3, 3.6, 1.25, 1.45], vertical_alignment="center")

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
<span>TalentSync</span>
<span>›</span>
<span style="color:#4F46E5; font-weight:600;">{current_page}</span>
</div>
</div>
</div>""",
                unsafe_allow_html=True,
            )

        with col_status:
            st.markdown(
                f'<div style="display:flex;align-items:center;justify-content:flex-end;gap:6px;flex-wrap:nowrap;">{llm_chip}{cands_chip}{jd_chip}</div>',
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
