"""
Reusable modern UI card widgets, avatars, Lucide SVG icons, progress bars, and score displays.
"""
import streamlit as st
from typing import Dict, Any
from utils.helpers import calculate_score_grade

_LUCIDE_SVGS = {
    "users": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "star": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>',
    "target": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>',
    "zap": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>',
    "folder": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>',
    "search": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>',
    "bot": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="10" x="3" y="11" rx="2"/><circle cx="12" cy="5" r="2"/><path d="M12 7v4"/><line x1="8" x2="8" y1="16" y2="16"/><line x1="16" x2="16" y1="16" y2="16"/></svg>',
    "award": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/></svg>',
    "scale": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/></svg>',
    "chart": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="m19 9-5 5-4-4-3 3"/></svg>',
    "check": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>',
}


def get_lucide_icon(name: str) -> str:
    return _LUCIDE_SVGS.get(name, _LUCIDE_SVGS["chart"])


def _get_initials(name: str) -> str:
    parts = [p for p in str(name or "U").strip().split() if p]
    if len(parts) >= 2:
        return (parts[0][0] + parts[-1][0]).upper()
    return parts[0][:2].upper() if parts else "??"


def render_metric_card(title: str, value: Any, subtext: str = "", icon: str = "chart"):
    """Renders a sleek styled KPI metric card with a Lucide SVG icon badge."""
    icon_svg = icon if str(icon).startswith("<svg") else get_lucide_icon(icon)
    delta_html = f'<div class="ts-metric-subtext">{subtext}</div>' if subtext else ""
    card_html = f"""<div class="ts-metric-card">
<div class="ts-metric-top">
<div class="ts-metric-value">{value}</div>
<div class="ts-metric-icon">{icon_svg}</div>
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
    """Renders a compact, modern empty state box with a Lucide SVG icon."""
    icon_svg = icon if str(icon).startswith("<svg") else get_lucide_icon(icon)
    empty_html = f"""<div class="ts-empty-state">
<div class="ts-empty-icon">{icon_svg}</div>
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
        jd_html = f"""<div style="display:flex; gap:0.5rem; margin-top:0.75rem; padding-top:0.7rem; border-top:1px dashed #E2E8F0;">
<span class="ts-badge ts-badge-light-primary">Match: {float(match_pct):.1f}%</span>
<span class="ts-badge ts-badge-warning">ATS: {float(ats_score or 0):.1f}/100</span>
</div>"""

    star_html = '<div style="font-size:0.74rem; color:#D97706; margin-top:0.25rem; font-weight:700;">Shortlisted</div>' if is_shortlisted else ""

    card_html = f"""<div class="ts-candidate-card">
<div style="display:flex; justify-content:space-between; align-items:flex-start; gap:0.75rem; margin-bottom:0.75rem;">
<div style="display:flex; align-items:center; gap:0.8rem; min-width:0;">
<div class="ts-avatar">{initials}</div>
<div style="min-width:0;">
<div style="font-size:1.05rem; font-weight:700; color:#111827; line-height:1.25;">{name}</div>
<div style="font-size:0.8rem; color:#64748B; margin-top:0.15rem;">{email}</div>
</div>
</div>
<div style="text-align:right; flex-shrink:0;">
<span style="background:{score_color}18; color:{score_color}; border:1px solid {score_color}40; padding:0.26rem 0.65rem; border-radius:8px; font-weight:700; font-size:0.8rem;">Score: {score}/100</span>
{star_html}
</div>
</div>
<div style="width:100%; height:5px; background:#F1F5F9; border-radius:9999px; overflow:hidden; margin-bottom:0.75rem;">
<div style="width:{min(max(score, 0), 100)}%; height:100%; background:{score_color}; border-radius:9999px;"></div>
</div>
<p style="margin:0 0 0.65rem 0; font-size:0.86rem; color:#334155; line-height:1.5;">{summary}</p>
<div style="display:flex; align-items:center; gap:0.75rem; font-size:0.78rem; color:#64748B; margin-bottom:0.65rem; flex-wrap:wrap;">
<span><strong>{exp}</strong> yrs experience</span>
<span>•</span>
<span>{str(cand.get('education', 'N/A'))[:45]}</span>
</div>
<div>{skills_html}</div>
{jd_html}
</div>"""

    st.markdown(card_html, unsafe_allow_html=True)
