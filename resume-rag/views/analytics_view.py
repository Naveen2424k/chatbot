"""
View 9: Deep Analytics & Visualizations using real database metrics.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from typing import List, Dict, Any
from components.cards import render_empty_state, render_metric_card, get_lucide_icon
from utils.helpers import get_unique_skills, parse_jd_analysis_data

def render_analytics_view(candidates: List[Dict[str, Any]], db_manager, api_key: str):
    st.markdown(f'<div class="ts-section-header"><div class="ts-section-title"><span style="color:#6C4BF4;">{get_lucide_icon("chart")}</span> Recruitment Pipeline Analytics</div></div>', unsafe_allow_html=True)
    st.markdown("Visual analytics and quantitative metrics computed dynamically from candidate resumes stored in SQLite and ChromaDB.")

    if not candidates:
        render_empty_state(
            icon="chart",
            title="Analytics Unavailable",
            description="No candidate data found. Please upload resumes to generate real-time analytics."
        )
        return

    df = pd.DataFrame(candidates)
    upload_logs = db_manager.get_upload_logs(limit=100)

    # 1. Processing Health KPI Row
    total_processed = len(upload_logs)
    successes = sum(1 for log in upload_logs if log['status'] == 'Success')
    success_rate = f"{(successes / total_processed * 100):.1f}%" if total_processed > 0 else "100%"

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    with kpi1:
        render_metric_card("Total Candidate Pool", len(df), "Active candidate profiles")
    with kpi2:
        render_metric_card("Ingestion Success Rate", success_rate, f"{successes}/{total_processed} processed" if total_processed else "Ready")
    with kpi3:
        avg_score = round(float(df['resume_score'].mean()), 1) if 'resume_score' in df.columns else 0.0
        render_metric_card("Avg Resume Quality", f"{avg_score}/100", "Computed across candidate pool")
    with kpi4:
        has_jd = 'match_percentage' in df.columns and df['match_percentage'].notna().any()
        avg_match = f"{round(float(df['match_percentage'].dropna().mean()), 1)}%" if has_jd else "N/A"
        render_metric_card("Avg JD Alignment", avg_match, "Across evaluated candidates")

    st.markdown("<br>", unsafe_allow_html=True)

    # 2. Charts Row 1: Skills Frequency & Experience vs Score
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### Top 10 Technical Skills Frequency")
        skills_freq = get_unique_skills(candidates)
        if skills_freq:
            df_skills = pd.DataFrame(skills_freq[:10], columns=["Skill", "Count"])
            fig_skills = px.bar(
                df_skills,
                x="Count",
                y="Skill",
                orientation="h",
                color="Count",
                color_continuous_scale="Teal",
                labels={"Count": "Candidates", "Skill": ""}
            )
            fig_skills.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#475569"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=300,
                yaxis=dict(autorange="reversed"),
                coloraxis_showscale=False
            )
            st.plotly_chart(fig_skills, use_container_width=True)
        else:
            st.info("No skills data available.")

    with c2:
        st.markdown("#### Experience vs Resume Quality Score")
        if 'experience_years' in df.columns and 'resume_score' in df.columns:
            fig_scatter = px.scatter(
                df,
                x="experience_years",
                y="resume_score",
                size="resume_score",
                hover_data=["name"],
                color="resume_score",
                color_continuous_scale="Purples",
                labels={"experience_years": "Experience (Years)", "resume_score": "Resume Score"}
            )
            fig_scatter.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#475569"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=300,
                xaxis=dict(showgrid=True, gridcolor="#E2E8F0"),
                yaxis=dict(showgrid=True, gridcolor="#E2E8F0")
            )
            st.plotly_chart(fig_scatter, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # 3. Charts Row 2: JD Recommendations & Match Score Breakdown
    c3, c4 = st.columns(2)
    with c3:
        st.markdown("#### JD Fit Recommendation Breakdown")
        if has_jd:
            recs = []
            for _, r in df.dropna(subset=['match_percentage']).iterrows():
                info = parse_jd_analysis_data(r.get('jd_analysis'))
                recs.append(info.get('recommendation', 'Consider'))
            df_recs = pd.Series(recs).value_counts().reset_index()
            df_recs.columns = ["Recommendation", "Count"]

            fig_pie = px.pie(
                df_recs,
                values="Count",
                names="Recommendation",
                color="Recommendation",
                color_discrete_map={
                    "Strongly Recommend": "#10b981",
                    "Recommend": "#3b82f6",
                    "Consider": "#f59e0b",
                    "Not Suitable": "#ef4444"
                },
                hole=0.45
            )
            fig_pie.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#94a3b8"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=280
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        else:
            st.info("Run Job Description matching to populate recommendation breakdown.")

    with c4:
        st.markdown("#### Resume Quality Score Distribution")
        if 'resume_score' in df.columns:
            fig_dist = px.histogram(
                df,
                x="resume_score",
                nbins=10,
                color_discrete_sequence=["#8b5cf6"],
                labels={"resume_score": "Resume Quality Score", "count": "Candidates"}
            )
            fig_dist.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#94a3b8"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=280,
                xaxis=dict(showgrid=True, gridcolor="#1f293d"),
                yaxis=dict(showgrid=True, gridcolor="#1f293d")
            )
            st.plotly_chart(fig_dist, use_container_width=True)
