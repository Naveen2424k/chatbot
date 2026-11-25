"""
View 5: Multi-Faceted Candidate Search and Filtering.
"""
import streamlit as st
import pandas as pd
from typing import List, Dict, Any
from components.cards import render_candidate_card, render_empty_state, get_lucide_icon
from utils.helpers import get_unique_skills

def render_search_view(candidates: List[Dict[str, Any]], db_manager, api_key: str):
    st.markdown(f'<div class="ts-section-header"><div class="ts-section-title"><span style="color:#6C4BF4;">{get_lucide_icon("search")}</span> Multi-Faceted Candidate Search</div></div>', unsafe_allow_html=True)

    if not candidates:
        render_empty_state(
            icon="search",
            title="No Candidates Found",
            description="Ingest resumes in the 'Upload Resumes' section to enable candidate search."
        )
        return

    df = pd.DataFrame(candidates)
    shortlisted_ids = set(db_manager.get_shortlisted_ids())

    # Filter Sidebar / Controls
    with st.expander("⚙️ Advanced Filter Criteria", expanded=True):
        col_f1, col_f2, col_f3 = st.columns(3)
        
        with col_f1:
            keyword_query = st.text_input("Name or Keyword Search:", placeholder="e.g. Architect, Backend, Google", key="search_keyword")
            all_skills = [s[0] for s in get_unique_skills(candidates)]
            selected_skills = st.multiselect("Filter by Specific Skills:", options=all_skills, key="search_skills")

        with col_f2:
            max_exp = float(df['experience_years'].max()) if 'experience_years' in df.columns and not df['experience_years'].empty else 10.0
            max_exp = max(max_exp, 5.0)
            exp_range = st.slider("Experience Range (Years):", 0.0, float(max_exp), (0.0, float(max_exp)), step=0.5, key="search_exp")
            min_score = st.slider("Minimum Resume Score:", 0, 100, 0, step=5, key="search_score")

        with col_f3:
            edu_query = st.text_input("Education Filter:", placeholder="e.g. Master, Computer Science, B.Tech", key="search_edu")
            has_jd = 'match_percentage' in df.columns and df['match_percentage'].notna().any()
            min_jd_match = st.slider("Min Job Description Match %:", 0, 100, 0, step=5, disabled=not has_jd, key="search_jd")

    # Apply Filters
    matches = []
    for c in candidates:
        # 1. Keyword search
        if keyword_query:
            kq = keyword_query.lower()
            corpus = f"{c.get('name','')} {c.get('summary','')} {c.get('experience_details','')} {c.get('email','')}".lower()
            if kq not in corpus:
                continue

        # 2. Skills filter
        if selected_skills:
            cand_skills = [s.strip().lower() for s in str(c.get('skills','')).split(',')]
            has_all_skills = all(any(req.lower() in cs for cs in cand_skills) for req in selected_skills)
            if not has_all_skills:
                continue

        # 3. Experience range
        exp = float(c.get('experience_years', 0.0) or 0.0)
        if not (exp_range[0] <= exp <= exp_range[1]):
            continue

        # 4. Resume Score
        score = int(c.get('resume_score', 0) or 0)
        if score < min_score:
            continue

        # 5. Education
        if edu_query:
            if edu_query.lower() not in str(c.get('education', '')).lower():
                continue

        # 6. JD match
        if has_jd and min_jd_match > 0:
            match_pct = float(c.get('match_percentage') or 0.0)
            if match_pct < min_jd_match:
                continue

        matches.append(c)

    st.markdown(f"**Found {len(matches)} matching candidate(s)**")

    if not matches:
        st.warning("No candidates matched your filter criteria. Try broadening your search filters.")
        return

    # View selection
    results_tab1, results_tab2 = st.tabs(["📋 Summary Table", "🗂️ Candidate Cards"])
    with results_tab1:
        df_res = pd.DataFrame(matches)[['name', 'email', 'experience_years', 'resume_score', 'skills', 'education']]
        df_res.columns = ['Name', 'Email', 'Experience (Yrs)', 'Score', 'Skills', 'Education']
        st.dataframe(df_res, use_container_width=True, hide_index=True)

    with results_tab2:
        cols = st.columns(2)
        for i, cand in enumerate(matches):
            with cols[i % 2]:
                is_short = cand['id'] in shortlisted_ids
                render_candidate_card(cand, is_shortlisted=is_short)
                if st.button("⭐ Toggle Shortlist", key=f"srch_short_{cand['id']}", use_container_width=True):
                    db_manager.toggle_shortlist(cand['id'])
                    st.rerun()
