"""
Utility functions for validation, formatting, parsing, and data export.
"""

import os
import re
import ast
import json
import logging
import textwrap
from typing import List, Dict, Any, Tuple, Optional
import pandas as pd
import streamlit as st

logger = logging.getLogger("Utils")

def render_html(html_str: str):
    """Renders HTML in Streamlit safely by stripping multiline indentation to prevent markdown code blocks."""
    st.markdown(textwrap.dedent(html_str).strip(), unsafe_allow_html=True)

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".doc"}
MAX_FILE_SIZE_BYTES = 15 * 1024 * 1024  # 15 MB

def validate_resume_file(uploaded_file) -> Tuple[bool, str]:
    """
    Validates uploaded resume file extension and size.
    Returns (is_valid, error_message).
    """
    if uploaded_file is None:
        return False, "No file provided."
        
    ext = os.path.splitext(uploaded_file.name)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        return False, f"Unsupported format '{ext}'. Allowed: {', '.join(sorted(ALLOWED_EXTENSIONS))}."
        
    if uploaded_file.size > MAX_FILE_SIZE_BYTES:
        mb = MAX_FILE_SIZE_BYTES // (1024 * 1024)
        return False, f"File size exceeds limit of {mb}MB."
        
    return True, ""

def sanitize_filename(filename: str) -> str:
    """Removes path traversals and dangerous characters from filename."""
    base = os.path.basename(filename)
    clean = re.sub(r'[^a-zA-Z0-9_\-\. ]', '_', base)
    return clean

def extract_name_from_filename(filename: str) -> str:
    """Clean fallback to extract candidate name from file name."""
    base = os.path.splitext(filename)[0]
    base = re.sub(r'(?i)(resume|cv|updated|final|latest|job|application|_|\-)', ' ', base)
    base = re.sub(r'\d+', ' ', base)
    name = " ".join(base.split()).strip()
    return name.title() if name else "Unknown Candidate"

def parse_jd_analysis_data(raw_analysis: Any) -> Dict[str, Any]:
    """Safely parses JD analysis JSON string or dict."""
    if isinstance(raw_analysis, dict):
        return raw_analysis
    if not raw_analysis or not str(raw_analysis).strip():
        return {
            "match_percentage": 0.0,
            "ats_score": 0.0,
            "strengths": [],
            "gaps": [],
            "recommendation": "N/A",
            "explanation": "No analysis available."
        }
    try:
        # Try JSON first
        return json.loads(raw_analysis)
    except Exception:
        pass
    try:
        # Try AST literal_eval fallback
        parsed = ast.literal_eval(raw_analysis)
        if isinstance(parsed, dict):
            return parsed
    except Exception:
        pass
        
    return {
        "match_percentage": 0.0,
        "ats_score": 0.0,
        "strengths": [],
        "gaps": [],
        "recommendation": "N/A",
        "explanation": str(raw_analysis)
    }

def get_unique_skills(candidates: List[Dict[str, Any]]) -> List[Tuple[str, int]]:
    """Extracts all unique skills across candidates with frequency counts."""
    skills_count: Dict[str, int] = {}
    for c in candidates:
        skills_str = c.get('skills', '')
        if skills_str:
            tokens = [s.strip() for s in skills_str.split(',') if s.strip()]
            for skill in tokens:
                # Title-case for normalized aggregation
                norm = skill.title()
                skills_count[norm] = skills_count.get(norm, 0) + 1
                
    # Sort descending by count
    return sorted(skills_count.items(), key=lambda x: x[1], reverse=True)

def export_candidates_csv(candidates: List[Dict[str, Any]], shortlisted_ids: Optional[List[str]] = None) -> bytes:
    """Exports candidate records to CSV formatted bytes."""
    if not candidates:
        return b""
        
    df = pd.DataFrame(candidates)
    if shortlisted_ids is not None:
        df['shortlisted'] = df['id'].apply(lambda x: "Yes" if x in shortlisted_ids else "No")
        
    # Reorder columns nicely
    preferred_order = [
        'name', 'email', 'skills', 'experience_years', 'resume_score', 
        'ats_score', 'match_percentage', 'education', 'summary'
    ]
    cols = [c for c in preferred_order if c in df.columns] + [c for c in df.columns if c not in preferred_order]
    return df[cols].to_csv(index=False).encode('utf-8')

def calculate_score_grade(score: float) -> Tuple[str, str]:
    """Returns grade and corresponding hex color."""
    if score >= 85:
        return "Grade A+ (Exceptional)", "#10b981"
    elif score >= 75:
        return "Grade A (Strong)", "#3b82f6"
    elif score >= 60:
        return "Grade B (Competent)", "#f59e0b"
    elif score >= 45:
        return "Grade C (Developing)", "#f97316"
    else:
        return "Grade D (Under-qualified)", "#ef4444"
