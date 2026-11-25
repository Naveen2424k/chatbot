"""
View 3: Resume Library with profile inspection, shortlisting, and CSV export.
"""
import os
import streamlit as st
import pandas as pd
from typing import List, Dict, Any
from components.cards import render_candidate_card, render_empty_state, get_lucide_icon
from utils.helpers import export_candidates_csv, render_html
from rag.parser import extract_text

def render_library_view(candidates: List[Dict[str, Any]], db_manager, api_key: str):
    st.markdown(f'<div class="ts-section-header"><div class="ts-section-title"><span style="color:#6C4BF4;">{get_lucide_icon("folder")}</span> Candidate Resume Library</div></div>', unsafe_allow_html=True)

    if not candidates:
        render_empty_state(
            icon="folder",
            title="Resume Library Empty",
            description="No candidates found in the system. Go to 'Upload Resumes' to add candidates."
        )
        return

    shortlisted_ids = set(db_manager.get_shortlisted_ids())

    # Header controls: search, shortlist filter, CSV export
    col_search, col_filter, col_export = st.columns([2, 1, 1])
    with col_search:
        search_query = st.text_input("🔍 Quick filter by name, skill, or keyword:", placeholder="Type to search...", key="lib_quick_search")
    with col_filter:
        show_only_shortlisted = st.checkbox("⭐ Shortlisted Only", value=False)
    with col_export:
        csv_bytes = export_candidates_csv(candidates, list(shortlisted_ids))
        st.download_button(
            label="📥 Export All (CSV)",
            data=csv_bytes,
            file_name="candidates_library_export.csv",
            mime="text/csv",
            type="secondary",
            use_container_width=True
        )

    # Filter candidates
    filtered = []
    for c in candidates:
        if show_only_shortlisted and c['id'] not in shortlisted_ids:
            continue
        if search_query:
            q = search_query.lower()
            text_corpus = f"{c.get('name','')} {c.get('email','')} {c.get('skills','')} {c.get('summary','')} {c.get('education','')}".lower()
            if q not in text_corpus:
                continue
        filtered.append(c)

    st.markdown(f"**Showing {len(filtered)} of {len(candidates)} candidate(s)**")

    # Layout toggle: Grid vs Detailed Inspector
    view_mode = st.radio("Display Mode:", ["Detailed Inspector", "Cards Grid"], horizontal=True, key="lib_view_mode")

    if view_mode == "Cards Grid":
        cols = st.columns(2)
        for i, cand in enumerate(filtered):
            with cols[i % 2]:
                is_short = cand['id'] in shortlisted_ids
                render_candidate_card(cand, is_shortlisted=is_short)
                # Quick actions for candidate
                btn_col1, btn_col2 = st.columns(2)
                with btn_col1:
                    btn_label = "⭐ Remove Shortlist" if is_short else "⭐ Add to Shortlist"
                    if st.button(btn_label, key=f"short_{cand['id']}", use_container_width=True):
                        db_manager.toggle_shortlist(cand['id'])
                        st.rerun()
                with btn_col2:
                    if st.button("🗑️ Delete", key=f"del_{cand['id']}", use_container_width=True):
                        db_manager.delete_candidate(cand['id'])
                        st.success(f"Candidate {cand.get('name')} deleted.")
                        st.rerun()
    else:
        # Detailed Inspector
        selected_cand_name = st.selectbox(
            "Select Candidate to Inspect:",
            options=[c['name'] for c in filtered],
            key="lib_select_cand"
        )
        selected_cand = next((c for c in filtered if c['name'] == selected_cand_name), filtered[0] if filtered else None)

        if selected_cand:
            is_short = selected_cand['id'] in shortlisted_ids
            col_info, col_actions = st.columns([3, 1])
            with col_info:
                st.markdown(f"### {selected_cand['name']}")
                st.markdown(f"📧 **Email:** `{selected_cand.get('email', 'N/A')}` | 💼 **Experience:** **{selected_cand.get('experience_years', 0.0)} years** | 🏆 **Resume Score:** **{selected_cand.get('resume_score', 0)}/100**")
            with col_actions:
                st.markdown("<br>", unsafe_allow_html=True)
                sl_label = "⭐ Remove Shortlist" if is_short else "⭐ Shortlist Candidate"
                if st.button(sl_label, type="primary" if not is_short else "secondary", use_container_width=True, key="inspect_short"):
                    db_manager.toggle_shortlist(selected_cand['id'])
                    st.rerun()
                if st.button("🗑️ Delete Candidate", type="secondary", use_container_width=True, key="inspect_del"):
                    db_manager.delete_candidate(selected_cand['id'])
                    st.success("Candidate deleted.")
                    st.rerun()

            st.markdown("#### Executive Summary")
            st.info(selected_cand.get('summary', 'No summary provided.'))

            col_d1, col_d2 = st.columns(2)
            with col_d1:
                st.markdown("#### Technical Skills")
                skills = [s.strip() for s in str(selected_cand.get('skills', '')).split(',') if s.strip()]
                skills_html = "".join([f'<span class="ts-skill-pill">{s}</span>' for s in skills])
                st.markdown(skills_html, unsafe_allow_html=True)

                st.markdown("#### Education & Credentials")
                st.markdown(f"> {selected_cand.get('education', 'No education details recorded.')}")

            with col_d2:
                st.markdown("#### Work History & Projects")
                hist_html = f"""
                <div style="background:#FFFFFF; border:1px solid #E2E8F0; border-radius:10px; padding:1.2rem; font-size:0.9rem; line-height:1.6; color:#334155; max-height:280px; overflow-y:auto;">
                    {selected_cand.get('experience_details', 'No details recorded.')}
                </div>
                """
                render_html(hist_html)

            # Raw resume text preview
            with st.expander("📄 View Raw Resume Text Extracted"):
                resume_path = selected_cand.get('resume_path', '')
                if resume_path and os.path.exists(resume_path):
                    raw_text = extract_text(resume_path)
                    st.text_area("Resume Text Content", raw_text, height=300, disabled=True)
                else:
                    st.warning("Original resume file not found on disk.")
