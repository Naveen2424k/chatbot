"""
Reusable modern UI card widgets and score displays.
"""
import streamlit as st
from typing import Dict, Any, List
from utils.helpers import calculate_score_grade, parse_jd_analysis_data

def render_metric_card(title: str, value: Any, subtext: str = "", delta: str = None):
    """Renders a sleek styled metric card."""
    delta_html = f'<div class="ts-metric-subtext">{subtext}</div>' if subtext else ''
    st.markdown(f"""
    <div class="ts-metric-card">
        <div class="ts-metric-value">{value}</div>
        <div class="ts-metric-title">{title}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)

def render_score_badge(score: float, label: str = "Score") -> str:
    """Generates an HTML score badge based on score thresholds."""
    grade, color = calculate_score_grade(score)
    return f"""
    <span style="background-color: {color}22; color: {color}; border: 1px solid {color}44; padding: 0.35rem 0.75rem; border-radius: 8px; font-weight: 700; font-size: 0.85rem; display: inline-flex; align-items: center; gap: 0.35rem;">
        <span>{label}:</span> <strong>{score:.1f if isinstance(score, float) else score}</strong>
    </span>
    """

def render_empty_state(icon: str, title: str, description: str):
    """Renders a consistent, modern empty state box."""
    st.markdown(f"""
    <div class="ts-empty-state">
        <div class="ts-empty-icon">{icon}</div>
        <div class="ts-empty-title">{title}</div>
        <div class="ts-empty-desc">{description}</div>
    </div>
    """, unsafe_allow_html=True)

def render_candidate_card(cand: Dict[str, Any], is_shortlisted: bool = False):
    """Renders an executive candidate summary card."""
    skills = [s.strip() for s in str(cand.get('skills', '')).split(',') if s.strip()]
    skills_html = "".join([f'<span class="ts-skill-pill">{s}</span>' for s in skills[:8]])
    if len(skills) > 8:
        skills_html += f'<span class="ts-skill-pill" style="opacity:0.6;">+{len(skills)-8} more</span>'

    name = cand.get('name', 'Unknown')
    email = cand.get('email', 'No email provided')
    exp = cand.get('experience_years', 0.0)
    score = cand.get('resume_score', 0)
    summary = cand.get('summary', 'No summary generated.')

    ats_score = cand.get('ats_score')
    match_pct = cand.get('match_percentage')
    
    jd_html = ""
    if match_pct is not None and str(match_pct) != 'None':
        jd_html = f"""
        <div style="display:flex; gap:0.5rem; margin-top:0.75rem; padding-top:0.75rem; border-top:1px dashed #1f2937;">
            <span class="ts-badge ts-badge-primary">Match: {float(match_pct):.1f}%</span>
            <span class="ts-badge ts-badge-warning">ATS: {float(ats_score):.1f}/100</span>
        </div>
        """

    shortlist_star = "⭐ Shortlisted" if is_shortlisted else ""

    st.markdown(f"""
    <div class="ts-candidate-card">
        <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:0.75rem;">
            <div>
                <h4 style="margin:0; font-size:1.25rem; font-weight:700; color:#f8fafc;">{name}</h4>
                <p style="margin:0.2rem 0 0 0; font-size:0.85rem; color:#94a3b8;">📧 {email}</p>
            </div>
            <div style="text-align:right;">
                <span class="ts-badge ts-badge-success" style="font-size:0.85rem;">Score: {score}/100</span>
                {f'<div style="font-size:0.75rem; color:#f59e0b; margin-top:0.25rem; font-weight:600;">{shortlist_star}</div>' if shortlist_star else ''}
            </div>
        </div>
        <p style="margin:0 0 0.75rem 0; font-size:0.88rem; color:#cbd5e1; line-height:1.5;">{summary}</p>
        <div style="display:flex; align-items:center; gap:1rem; font-size:0.8rem; color:#94a3b8; margin-bottom:0.75rem;">
            <span>💼 <strong>{exp}</strong> years exp</span>
            <span>🎓 <strong>{cand.get('education', 'N/A')[:40]}</strong></span>
        </div>
        <div>
            {skills_html}
        </div>
        {jd_html}
    </div>
    """, unsafe_allow_html=True)
