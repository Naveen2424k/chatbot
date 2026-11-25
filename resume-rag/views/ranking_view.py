"""
View 6: ATS Resume Ranking and Candidate Leaderboard.
"""
import streamlit as st
import pandas as pd
from typing import List, Dict, Any
from components.cards import render_empty_state, get_lucide_icon
from utils.helpers import calculate_score_grade, render_html

def render_ranking_view(candidates: List[Dict[str, Any]], db_manager, api_key: str):
    st.markdown(f'<div class="ts-section-header"><div class="ts-section-title"><span style="color:#6C4BF4;">{get_lucide_icon("award")}</span> ATS Resume Ranking & Leaderboard</div></div>', unsafe_allow_html=True)
    st.markdown("Automated Applicant Tracking System (ATS) rankings evaluating resume completeness, technical depth, formatting clarity, and role alignment.")

    if not candidates:
        render_empty_state(
            icon="award",
            title="Leaderboard Empty",
            description="Ingest resumes in 'Upload Resumes' to populate the ATS rankings."
        )
        return

    df = pd.DataFrame(candidates)
    shortlisted_ids = set(db_manager.get_shortlisted_ids())

    # Sort options
    col_s1, col_s2 = st.columns([2, 1])
    with col_s1:
        sort_by = st.selectbox(
            "Sort Leaderboard By:",
            options=["Resume Quality Score (High to Low)", "Years of Experience (High to Low)", "Candidate Name (A to Z)"] + 
                    (["Job Description Match % (High to Low)"] if 'match_percentage' in df.columns and df['match_percentage'].notna().any() else []),
            key="ranking_sort_choice"
        )
    with col_s2:
        st.markdown("<br>", unsafe_allow_html=True)
        only_shortlist = st.checkbox("Show Only Shortlisted", value=False, key="rank_only_short")

    if only_shortlist:
        df = df[df['id'].isin(shortlisted_ids)]

    if df.empty:
        st.info("No candidates match the shortlist filter.")
        return

    if sort_by == "Resume Quality Score (High to Low)":
        df_sorted = df.sort_values(by="resume_score", ascending=False)
    elif sort_by == "Years of Experience (High to Low)":
        df_sorted = df.sort_values(by="experience_years", ascending=False)
    elif sort_by == "Candidate Name (A to Z)":
        df_sorted = df.sort_values(by="name", ascending=True)
    elif "Job Description Match %" in sort_by:
        df_sorted = df.sort_values(by="match_percentage", ascending=False)
    else:
        df_sorted = df

    # Display Leaderboard
    st.markdown("### Top Ranked Candidates")
    for rank, (_, row) in enumerate(df_sorted.iterrows(), start=1):
        score = int(row.get('resume_score', 0) or 0)
        grade, color = calculate_score_grade(score)
        is_short = row['id'] in shortlisted_ids
        
        # Rank medal styling
        medal = "🥇" if rank == 1 else ("🥈" if rank == 2 else ("🥉" if rank == 3 else f"#{rank}"))

        with st.container():
            card_html = f"""
            <div style="background:#FFFFFF; border:1px solid #E2E8F0; border-left:4px solid {color}; border-radius:12px; padding:1.25rem 1.5rem; margin-bottom:1rem; box-shadow:0 1px 3px rgba(15,23,42,0.05);">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <div style="display:flex; align-items:center; gap:1rem;">
                        <span style="font-size:1.6rem; font-weight:800; min-width:45px; text-align:center;">{medal}</span>
                        <div>
                            <h4 style="margin:0; font-size:1.15rem; font-weight:700; color:#111827;">{row['name']}</h4>
                            <p style="margin:0.2rem 0 0 0; font-size:0.85rem; color:#64748B;">
                                📧 {row.get('email', 'N/A')} | 💼 {row.get('experience_years', 0.0)} yrs experience | 🎓 {str(row.get('education', 'N/A'))[:45]}
                            </p>
                        </div>
                    </div>
                    <div style="text-align:right;">
                        <span style="background:{color}18; color:{color}; border:1px solid {color}40; padding:0.35rem 0.8rem; border-radius:8px; font-weight:700; font-size:0.9rem;">
                            Score: {score}/100
                        </span>
                        <div style="font-size:0.75rem; color:#64748B; margin-top:0.3rem;">{grade}</div>
                    </div>
                </div>
            </div>
            """
            render_html(card_html)
            
            with st.expander(f"Inspect Ranking Factors for {row['name']}"):
                col_ef1, col_ef2 = st.columns(2)
                with col_ef1:
                    st.markdown("**Verified Candidate Facts**")
                    st.markdown(f"- **Total Experience:** {row.get('experience_years', 0.0)} years")
                    st.markdown(f"- **Education:** {row.get('education', 'N/A')}")
                    st.markdown(f"- **Extracted Skills:** {row.get('skills', 'N/A')}")
                with col_ef2:
                    st.markdown("**AI Assessment Details**")
                    st.markdown(f"- **Evaluation Grade:** `{grade}`")
                    st.markdown(f"- **Executive Summary:** {row.get('summary', 'N/A')}")
                    
                st.markdown("---")
                btn_short_label = "⭐ Remove Shortlist" if is_short else "⭐ Shortlist Candidate"
                if st.button(btn_short_label, key=f"rank_sl_{row['id']}"):
                    db_manager.toggle_shortlist(row['id'])
                    st.rerun()
