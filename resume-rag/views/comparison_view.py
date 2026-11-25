"""
View 8: Side-by-Side Candidate Comparison Matrix.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from typing import List, Dict, Any
from components.cards import render_empty_state, get_lucide_icon
from utils.helpers import parse_jd_analysis_data, render_html

def render_comparison_view(candidates: List[Dict[str, Any]], db_manager, api_key: str):
    st.markdown(f'<div class="ts-section-header"><div class="ts-section-title"><span style="color:#6C4BF4;">{get_lucide_icon("scale")}</span> Side-by-Side Candidate Comparison</div></div>', unsafe_allow_html=True)
    st.markdown("Select 2 to 4 candidates to benchmark their qualifications, technical skills, ATS scores, and fit side-by-side.")

    if len(candidates) < 2:
        render_empty_state(
            icon="scale",
            title="Need at Least 2 Candidates",
            description="Comparison requires at least 2 candidates in the database. Ingest more resumes in 'Upload Resumes'."
        )
        return

    cand_names = [c['name'] for c in candidates]
    selected_names = st.multiselect(
        "Choose candidates to benchmark:",
        options=cand_names,
        default=cand_names[:min(3, len(cand_names))],
        max_selections=4,
        key="compare_cand_multiselect"
    )

    if len(selected_names) < 2:
        st.info("Please select at least 2 candidates to generate the comparison matrix.")
        return

    selected_cands = [c for c in candidates if c['name'] in selected_names]
    shortlisted_ids = set(db_manager.get_shortlisted_ids())

    # Visual Comparison Bar Chart
    df_compare = pd.DataFrame(selected_cands)
    has_jd = 'match_percentage' in df_compare.columns and df_compare['match_percentage'].notna().any()

    chart_col1, chart_col2 = st.columns(2)
    with chart_col1:
        st.markdown("#### Resume Quality Score vs Experience")
        fig_score = px.bar(
            df_compare,
            x="name",
            y="resume_score",
            color="experience_years",
            color_continuous_scale="Viridis",
            labels={"resume_score": "Resume Score (0-100)", "name": "Candidate", "experience_years": "Exp (Yrs)"}
        )
        fig_score.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#94a3b8"),
            margin=dict(l=10, r=10, t=10, b=10),
            height=250
        )
        st.plotly_chart(fig_score, use_container_width=True)

    with chart_col2:
        if has_jd:
            st.markdown("#### Job Description Alignment %")
            fig_jd = px.bar(
                df_compare.dropna(subset=['match_percentage']),
                x="name",
                y="match_percentage",
                color_discrete_sequence=["#818cf8"],
                labels={"match_percentage": "Match %", "name": "Candidate"}
            )
            fig_jd.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#94a3b8"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=250
            )
            st.plotly_chart(fig_jd, use_container_width=True)
        else:
            st.info("Upload a Job Description in 'Job Description Matching' to view comparative alignment charts.")

    st.markdown("---")
    st.markdown("### Detailed Comparison Matrix")

    # Column-based layout for candidate comparison
    cols = st.columns(len(selected_cands))
    for idx, cand in enumerate(selected_cands):
        is_short = cand['id'] in shortlisted_ids
        with cols[idx]:
            card_html = f"""
            <div style="background:#FFFFFF; border:1px solid #E2E8F0; border-radius:12px; padding:1.2rem; min-height:460px; box-shadow:0 1px 3px rgba(15,23,42,0.05);">
                <h4 style="color:#111827; margin:0 0 0.25rem 0;">{cand['name']}</h4>
                <p style="font-size:0.8rem; color:#64748B; margin:0 0 0.75rem 0;">{cand.get('email', 'N/A')}</p>
                
                <div style="margin-bottom:0.75rem;">
                    <span class="ts-badge ts-badge-light-success">Score: {cand.get('resume_score', 0)}/100</span>
                    {f"<span class='ts-badge ts-badge-light-primary'>JD: {cand.get('match_percentage')}%</span>" if cand.get('match_percentage') is not None else ""}
                </div>

                <p style="font-size:0.82rem; color:#64748B; margin-bottom:0.15rem;"><strong>Work Experience</strong></p>
                <p style="font-size:0.95rem; color:#111827; font-weight:700;">{cand.get('experience_years', 0.0)} years</p>

                <p style="font-size:0.82rem; color:#64748B; margin-bottom:0.15rem;"><strong>Education</strong></p>
                <p style="font-size:0.82rem; color:#334155; line-height:1.4;">{cand.get('education', 'N/A')}</p>

                <p style="font-size:0.82rem; color:#64748B; margin-bottom:0.25rem;"><strong>Key Skills</strong></p>
                <div style="margin-bottom:0.75rem;">
                    {"".join([f'<span class="ts-skill-pill">{s.strip()}</span>' for s in str(cand.get('skills', '')).split(',') if s.strip()][:6])}
                </div>

                <p style="font-size:0.82rem; color:#64748B; margin-bottom:0.15rem;"><strong>Summary</strong></p>
                <p style="font-size:0.82rem; color:#475569; line-height:1.45;">{cand.get('summary', 'N/A')[:180]}...</p>
            </div>
            """
            render_html(card_html)
            
            btn_lbl = "⭐ Remove Shortlist" if is_short else "⭐ Shortlist"
            if st.button(btn_lbl, key=f"comp_sl_{cand['id']}", use_container_width=True):
                db_manager.toggle_shortlist(cand['id'])
                st.rerun()
