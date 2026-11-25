"""
View 7: Job Description Matching and ATS Compatibility Analysis.
"""
import os
import json
import streamlit as st
import pandas as pd
from typing import List, Dict, Any
from rag.parser import extract_text
from rag.ranker import match_resume_to_jd
from utils.helpers import parse_jd_analysis_data
from components.cards import render_empty_state, get_lucide_icon

def render_matching_view(candidates: List[Dict[str, Any]], uploads_dir: str, db_manager, api_key: str):
    st.markdown(f'<div class="ts-section-header"><div class="ts-section-title"><span style="color:#6C4BF4;">{get_lucide_icon("target")}</span> Job Description (JD) Matching &amp; Alignment</div></div>', unsafe_allow_html=True)
    st.markdown("Compare candidate profiles against an active Job Description using **Gemini 2.5 Flash**. Identifies technical strengths, missing qualification gaps, and calculates ATS fit percentages.")

    if not api_key:
        st.warning("Google Gemini API Key required for JD Matching. Configure in Settings or .env.")

    if not candidates:
        render_empty_state(
            icon="target",
            title="No Candidates to Match",
            description="Ingest resumes in 'Upload Resumes' before running JD matching."
        )
        return

    # JD Input Section
    st.markdown("### 1. Provide Job Description")
    jd_tab1, jd_tab2 = st.tabs(["📄 Upload JD Document (PDF/DOCX)", "✍️ Paste JD Text"])
    
    jd_text = ""
    active_jd_path = os.path.join(uploads_dir, "active_job_description.txt")

    with jd_tab1:
        uploaded_jd = st.file_uploader("Upload Job Description PDF or DOCX:", type=["pdf", "docx"], key="matching_jd_uploader")
        if uploaded_jd:
            temp_jd_path = os.path.join(uploads_dir, uploaded_jd.name)
            with open(temp_jd_path, "wb") as f:
                f.write(uploaded_jd.getbuffer())
            jd_text = extract_text(temp_jd_path)
            st.success(f"Extracted {len(jd_text.split())} words from {uploaded_jd.name}.")

    with jd_tab2:
        default_paste = ""
        if os.path.exists(active_jd_path):
            try:
                with open(active_jd_path, "r", encoding="utf-8") as f:
                    default_paste = f.read()
            except Exception:
                pass
        pasted_jd = st.text_area("Paste Job Requirements & Responsibilities:", value=default_paste, height=180, key="matching_pasted_jd")
        if pasted_jd.strip():
            jd_text = pasted_jd.strip()

    # Match Execution Button
    if st.button("🚀 Match All Candidates Against This JD", disabled=not api_key or not jd_text.strip(), type="primary", use_container_width=True):
        # Save active JD
        with open(active_jd_path, "w", encoding="utf-8") as f:
            f.write(jd_text)

        progress_bar = st.progress(0.0)
        status_box = st.empty()
        match_count = 0

        for idx, cand in enumerate(candidates):
            resume_path = cand.get('resume_path', '')
            status_box.text(f"Evaluating {cand['name']} against Job Description ({idx+1}/{len(candidates)})...")
            
            resume_text = extract_text(resume_path) if resume_path and os.path.exists(resume_path) else cand.get('summary', '')

            # Execute existing match_resume_to_jd function to preserve full compatibility
            match_details = match_resume_to_jd(resume_text, jd_text, api_key)

            # Update DB with match details
            db_ok = db_manager.update_jd_match(
                cand['id'],
                float(match_details.get('ats_score', 0.0) or 0.0),
                float(match_details.get('match_percentage', 0.0) or 0.0),
                json.dumps(match_details)
            )
            if db_ok:
                match_count += 1
            progress_bar.progress((idx + 1) / len(candidates))

        status_box.empty()
        progress_bar.empty()
        st.success(f"🎉 Successfully matched {match_count} candidate(s) against the Job Description!")
        st.rerun()

    st.markdown("---")

    # Match Results Leaderboard & Breakdown
    st.markdown("### 2. Candidate Matching Results")
    df = pd.DataFrame(db_manager.get_all_candidates())
    has_matches = 'match_percentage' in df.columns and df['match_percentage'].notna().any()

    if not has_matches:
        st.info("ℹ️ No JD matches evaluated yet. Enter a Job Description above and click 'Match All Candidates'.")
        return

    df_matched = df.dropna(subset=['match_percentage']).sort_values(by="match_percentage", ascending=False)
    shortlisted_ids = set(db_manager.get_shortlisted_ids())

    for _, row in df_matched.iterrows():
        match_pct = float(row['match_percentage'] or 0.0)
        ats_score = float(row.get('ats_score', 0.0) or 0.0)
        info = parse_jd_analysis_data(row.get('jd_analysis'))
        is_short = row['id'] in shortlisted_ids

        rec = info.get('recommendation', 'Consider')
        badge_cls = "ts-badge-success" if rec in ["Strongly Recommend", "Recommend"] else ("ts-badge-warning" if rec == "Consider" else "ts-badge-danger")

        with st.expander(f"📋 {row['name']} — Match: {match_pct:.1f}% | ATS Fit: {ats_score:.1f}/100 [{rec}]"):
            col_hdr1, col_hdr2 = st.columns([3, 1])
            with col_hdr1:
                st.markdown(f"**Recommendation:** <span class='ts-badge {badge_cls}'>{rec}</span>", unsafe_allow_html=True)
                st.markdown(f"> *{info.get('explanation', 'No explanation provided.')}*")
            with col_hdr2:
                btn_lbl = "⭐ Remove Shortlist" if is_short else "⭐ Shortlist Candidate"
                if st.button(btn_lbl, key=f"match_sl_{row['id']}", use_container_width=True):
                    db_manager.toggle_shortlist(row['id'])
                    st.rerun()

            col_str, col_gap = st.columns(2)
            with col_str:
                st.markdown("<h5 style='color:#34d399; font-size:0.95rem; margin-top:0.5rem;'>⭐ Core Strengths & Matches</h5>", unsafe_allow_html=True)
                strengths = info.get('strengths', [])
                if strengths:
                    for s in strengths:
                        st.markdown(f"- ✅ **{s}**")
                else:
                    st.caption("No specific matching strengths reported.")

            with col_gap:
                st.markdown("<h5 style='color:#f87171; font-size:0.95rem; margin-top:0.5rem;'>⚠️ Qualification & Keyword Gaps</h5>", unsafe_allow_html=True)
                gaps = info.get('gaps', [])
                if gaps:
                    for g in gaps:
                        st.markdown(f"- ⚠️ **{g}**")
                else:
                    st.caption("No notable gaps identified.")

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown(f"<small style='color:#64748b;'>Candidate Verified Profile: {row.get('experience_years', 0.0)} yrs experience | {row.get('education', 'N/A')}</small>", unsafe_allow_html=True)
