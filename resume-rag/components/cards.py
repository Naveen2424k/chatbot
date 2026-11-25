"""
Reusable modern UI card widgets, avatars, progress bars, and score displays.
"""
import streamlit as st
from typing import Dict, Any
from utils.helpers import calculate_score_grade


def _get_initials(name: str) -> str:
    parts = [p for p in str(name or "U").strip().split() if p]
    if len(parts) >= 2:
        return (parts[0][0] + parts[-1][0]).upper()
    return parts[0][:2].upper() if parts else "??"


def render_metric_card(title: str, value: Any, subtext: str = "", icon: str = "📊"):
    """Renders a sleek styled KPI metric card with icon badge."""
    delta_html = f'<div class="ts-metric-subtext">{subtext}</div>' if subtext else ""
    card_html = f"""<div class="ts-metric-card">
<div class="ts-metric-top">
<div class="ts-metric-value">{value}</div>
<div class="ts-metric-icon">{icon}</div>
</div>
<div class="ts-metric-title">{title}</div>
{delta_html}
</div>"""
    st.markdown(card_html, unsafe_allow_html=True)


def render_score_badge(score: float, label: str = "Score") -> str:
    """Generates an HTML score badge based on score thresholds."""
    _, color = calculate_score_grade(score)
    val = f"{score:.1f}" if isinstance(score, float) else f"{score}"
    return f'<span style="background-color:{color}18; color:{color}; border:1px solid {color}40; padding:0.3rem 0.7rem; border-radius:8px; font-weight:700; font-size:0.82rem; display:inline-flex; align-items:center; gap:0.35rem;"><span>{label}:</span> <strong>{val}</strong></span>'


def render_empty_state(icon: str, title: str, description: str):
    """Renders a consistent, modern empty state box."""
    empty_html = f"""<div class="ts-empty-state">
<div class="ts-empty-icon">{icon}</div>
<div class="ts-empty-title">{title}</div>
<div class="ts-empty-desc">{description}</div>
</div>"""
    st.markdown(empty_html, unsafe_allow_html=True)


def render_candidate_card(cand: Dict[str, Any], is_shortlisted: bool = False):
    """Renders an executive candidate summary card with avatar and score bar."""
    skills = [s.strip() for s in str(cand.get("skills", "")).split(",") if s.strip()]
    skills_html = "".join([f'<span class="ts-skill-pill">{s}</span>' for s in skills[:8]])
    if len(skills) > 8:
        skills_html += f'<span class="ts-skill-pill" style="opacity:0.7;">+{len(skills) - 8} more</span>'

    name = cand.get("name", "Unknown")
    initials = _get_initials(name)
    email = cand.get("email", "No email provided")
    exp = cand.get("experience_years", 0.0)
    score = int(cand.get("resume_score", 0) or 0)
    _, score_color = calculate_score_grade(score)
    summary = cand.get("summary", "No summary generated.")

    ats_score = cand.get("ats_score")
    match_pct = cand.get("match_percentage")

    jd_html = ""
    if match_pct is not None and str(match_pct) != "None":
        jd_html = f"""<div style="display:flex; gap:0.5rem; margin-top:0.8rem; padding-top:0.75rem; border-top:1px dashed #E2E8F0;">
<span class="ts-badge ts-badge-light-primary">Match: {float(match_pct):.1f}%</span>
<span class="ts-badge ts-badge-warning">ATS: {float(ats_score or 0):.1f}/100</span>
</div>"""

    star_html = '<div style="font-size:0.74rem; color:#D97706; margin-top:0.25rem; font-weight:700;">⭐ Shortlisted</div>' if is_shortlisted else ""

    card_html = f"""<div class="ts-candidate-card">
<div style="display:flex; justify-content:space-between; align-items:flex-start; gap:0.75rem; margin-bottom:0.8rem;">
<div style="display:flex; align-items:center; gap:0.85rem; min-width:0;">
<div class="ts-avatar">{initials}</div>
<div style="min-width:0;">
<div style="font-size:1.1rem; font-weight:700; color:#111827; line-height:1.25;">{name}</div>
<div style="font-size:0.82rem; color:#64748B; margin-top:0.15rem;">{email}</div>
</div>
</div>
<div style="text-align:right; flex-shrink:0;">
<span style="background:{score_color}18; color:{score_color}; border:1px solid {score_color}40; padding:0.28rem 0.68rem; border-radius:8px; font-weight:700; font-size:0.82rem;">Score: {score}/100</span>
{star_html}
</div>
</div>
<div style="width:100%; height:5px; background:#F1F5F9; border-radius:9999px; overflow:hidden; margin-bottom:0.8rem;">
<div style="width:{min(max(score, 0), 100)}%; height:100%; background:{score_color}; border-radius:9999px;"></div>
</div>
<p style="margin:0 0 0.75rem 0; font-size:0.88rem; color:#334155; line-height:1.55;">{summary}</p>
<div style="display:flex; align-items:center; gap:1rem; font-size:0.8rem; color:#64748B; margin-bottom:0.75rem; flex-wrap:wrap;">
<span><strong>{exp}</strong> yrs experience</span>
<span>•</span>
<span>{str(cand.get('education', 'N/A'))[:45]}</span>
</div>
<div>{skills_html}</div>
{jd_html}
</div>"""

    st.markdown(card_html, unsafe_allow_html=True)
