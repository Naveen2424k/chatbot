"""
View 1: Executive Dashboard with real metrics, pipeline health, and charts.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from typing import List, Dict, Any
from components.cards import render_metric_card, render_empty_state, get_lucide_icon
from utils.helpers import get_unique_skills

def render_dashboard_view(candidates: List[Dict[str, Any]], db_manager, api_key: str):
    st.markdown(f'<div class="ts-section-header"><div class="ts-section-title"><span style="color:#6C4BF4;">{get_lucide_icon("chart")}</span> Executive Recruitment Dashboard</div></div>', unsafe_allow_html=True)

    if not candidates:
        render_empty_state(
            icon="folder",
            title="No Candidates in Database",
            description="Your recruitment pipeline is currently empty. Head over to 'Upload Resumes' to ingest resumes and start semantic querying."
        )
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("Ingest Your First Resume", use_container_width=True, type="primary"):
                st.session_state["nav_selection"] = "Upload Resumes"
                st.rerun()
        return

    df = pd.DataFrame(candidates)
    shortlisted_ids = db_manager.get_shortlisted_ids()
    upload_logs = db_manager.get_upload_logs(limit=20)

    # 1. Top KPI Row
    total_cands = len(df)
    avg_score = round(float(df['resume_score'].dropna().mean()), 1) if 'resume_score' in df.columns and not df['resume_score'].empty else 0.0
    has_jd_matches = 'match_percentage' in df.columns and df['match_percentage'].notna().any()
    avg_jd_match = f"{round(float(df['match_percentage'].dropna().mean()), 1)}%" if has_jd_matches else "N/A"
    shortlisted_count = len(shortlisted_ids)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        render_metric_card("Total Candidates", total_cands, "Indexed in SQLite & ChromaDB", icon="users")
    with col2:
        render_metric_card("Average Resume Score", f"{avg_score}/100", "Quality evaluation by Gemini", icon="star")
    with col3:
        render_metric_card("Average JD Match", avg_jd_match, "Based on active Job Description" if has_jd_matches else "Upload JD to compute", icon="target")
    with col4:
        render_metric_card("Shortlisted Candidates", shortlisted_count, "Flagged for interview", icon="zap")

    st.markdown("<br>", unsafe_allow_html=True)

    # 2. Charts Row: Experience Distribution & Top Skills
    col_chart1, col_chart2 = st.columns(2)
    with col_chart1:
        st.markdown("<h4 style='font-size:1.05rem; font-weight:700; color:#111827; margin-bottom:0.75rem;'>Candidate Experience Distribution</h4>", unsafe_allow_html=True)
        if 'experience_years' in df.columns:
            exp_data = df['experience_years'].dropna()
            fig_exp = px.histogram(
                df, 
                x="experience_years", 
                nbins=8,
                text_auto=True,
                color_discrete_sequence=["#4F46E5"],
                labels={"experience_years": "Years of Experience", "count": "Candidates"}
            )
            fig_exp.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#475569"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=260,
                bargap=0.3,
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=True, gridcolor="#E2E8F0", dtick=1)
            )
            st.plotly_chart(fig_exp, use_container_width=True)
        else:
            st.info("No experience data available.")

    with col_chart2:
        st.markdown("<h4 style='font-size:1.05rem; font-weight:700; color:#111827; margin-bottom:0.75rem;'>Top In-Demand Skills in Pipeline</h4>", unsafe_allow_html=True)
        skills_freq = get_unique_skills(candidates)
        if skills_freq:
            top_skills = skills_freq[:8]
            df_skills = pd.DataFrame(top_skills, columns=["Skill", "Count"])
            fig_skills = px.bar(
                df_skills, 
                x="Count", 
                y="Skill", 
                orientation="h",
                text="Count",
                color_discrete_sequence=["#6C4BF4"],
                labels={"Count": "Candidates", "Skill": ""}
            )
            fig_skills.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#475569"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=260,
                bargap=0.3,
                yaxis=dict(autorange="reversed"),
                xaxis=dict(showgrid=True, gridcolor="#E2E8F0", dtick=1),
                showlegend=False
            )
            st.plotly_chart(fig_skills, use_container_width=True)
        else:
            st.info("No extracted skills data found.")

    st.markdown("<br>", unsafe_allow_html=True)

    # 3. Recent Activity & Quick Action Row
    col_rec, col_quick = st.columns([3, 2])
    with col_rec:
        st.markdown("<h4 style='font-size:1.05rem; font-weight:700; color:#111827; margin-bottom:0.75rem;'>Recent Candidate Additions</h4>", unsafe_allow_html=True)
        # Show top 5 sorted by score or name
        recent_cands = df.head(5)[['name', 'email', 'experience_years', 'resume_score']]
        recent_cands.columns = ['Name', 'Email', 'Experience (Yrs)', 'Resume Score']
        st.dataframe(recent_cands, use_container_width=True, hide_index=True)

    with col_quick:
        st.markdown("<h4 style='font-size:1.05rem; font-weight:700; color:#111827; margin-bottom:0.75rem;'>Quick Navigation</h4>", unsafe_allow_html=True)
        q1, q2 = st.columns(2)
        with q1:
            if st.button("Open AI Chatbot", use_container_width=True):
                st.session_state["nav_selection"] = "AI Resume Chatbot"
                st.rerun()
            if st.button("ATS Matcher", use_container_width=True):
                st.session_state["nav_selection"] = "Job Description Matching"
                st.rerun()
        with q2:
            if st.button("Candidate Search", use_container_width=True):
                st.session_state["nav_selection"] = "Candidate Search"
                st.rerun()
            if st.button("View Analytics", use_container_width=True):
                st.session_state["nav_selection"] = "Analytics"
                st.rerun()
