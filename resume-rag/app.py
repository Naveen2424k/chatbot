import os
import logging
import streamlit as st
import pandas as pd
from dotenv import load_dotenv

# Import core RAG & database modules (Preserves original imports & functions)
from database.db_manager import DBManager
from rag.parser import extract_text, parse_resume_metadata
from rag.vectorstore import add_resume_to_vector_store, clear_vector_store
from rag.ranker import match_resume_to_jd
from rag.retriever import get_rag_response

# Import modular views and design components
from styles.theme import get_custom_css
from components.header import render_app_header
from views.dashboard_view import render_dashboard_view
from views.upload_view import render_upload_view
from views.library_view import render_library_view
from views.chatbot_view import render_chatbot_view
from views.search_view import render_search_view
from views.ranking_view import render_ranking_view
from views.matching_view import render_matching_view
from views.comparison_view import render_comparison_view
from views.analytics_view import render_analytics_view
from views.settings_view import render_settings_view

# Load environment variables
load_dotenv()

# Initialize Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("App")


def clean_filename_to_name(filename: str) -> str:
    """Fallback utility to extract candidate name from file name if parser fails."""
    import re
    base = os.path.splitext(filename)[0]
    base = re.sub(r'(?i)(resume|cv|updated|final|latest|job|application|_|\-)', ' ', base)
    base = re.sub(r'\d+', ' ', base)
    name = " ".join(base.split()).strip()
    return name.title() if name else "Unknown Candidate"


# App Setup & Configuration
st.set_page_config(
    page_title="TalentSync AI • Resume Intelligence & RAG Chatbot",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Session State Initialization
if "messages" not in st.session_state:
    st.session_state.messages = []
if "nav_selection" not in st.session_state:
    st.session_state.nav_selection = "Dashboard"

# Inject Centralized Design System CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)

# Paths configuration (Preserved identical paths)
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOADS_DIR = os.path.join(CURRENT_DIR, "uploads")
DB_PATH = os.path.join(CURRENT_DIR, "database", "metadata.db")
CHROMA_DIR = os.path.join(CURRENT_DIR, "chroma_db")

os.makedirs(UPLOADS_DIR, exist_ok=True)

# Initialize DB Manager
db_manager = DBManager(DB_PATH)

# Retrieve API Key from session override, environment, or secrets
api_key = st.session_state.get("custom_api_key") or os.environ.get("GOOGLE_API_KEY", "")

# Fetch current candidates from DB
all_candidates = db_manager.get_all_candidates()
active_jd_path = os.path.join(UPLOADS_DIR, "active_job_description.txt")
has_active_jd = os.path.exists(active_jd_path) or (
    'match_percentage' in pd.DataFrame(all_candidates).columns
    and pd.DataFrame(all_candidates)['match_percentage'].notna().any()
    if all_candidates else False
)

# ----------------- SIDEBAR NAVIGATION -----------------
with st.sidebar:
    st.markdown("""<div style="display:flex; align-items:center; gap:0.75rem; margin-bottom:0.75rem; padding-bottom:0.65rem; border-bottom:1px solid rgba(255,255,255,0.1);">
<div style="background:linear-gradient(135deg, #6C4BF4 0%, #4F46E5 100%); width:36px; height:36px; border-radius:10px; display:flex; align-items:center; justify-content:center; box-shadow:0 4px 12px rgba(108, 75, 244, 0.45); flex-shrink:0;">
<svg width="19" height="19" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
<path d="M19 3H5C3.9 3 3 3.9 3 5V19C3 20.1 3.9 21 5 21H19C20.1 21 21 20.1 21 19V5C21 3.9 20.1 3 19 3ZM12 6C13.66 6 15 7.34 15 9C15 10.66 13.66 12 12 12C10.34 12 9 10.66 9 9C9 7.34 10.34 6 12 6ZM18 18H6V17C6 15 10 13.9 12 13.9C14 13.9 18 15 18 17V18Z" fill="white"/>
</svg>
</div>
<div>
<span style="font-size:1.08rem; font-weight:800; color:#FFFFFF; letter-spacing:-0.02em; display:block; line-height:1.15;">TalentSync AI</span>
<span style="font-size:0.72rem; color:#A5B4FC; font-weight:500;">Enterprise RAG Suite</span>
</div>
</div>""", unsafe_allow_html=True)

    # Dynamic AI Connection Status
    if api_key:
        st.markdown('<div style="background:rgba(22, 163, 74, 0.14); border:1px solid rgba(74, 222, 128, 0.3); padding:0.38rem 0.7rem; border-radius:8px; font-size:0.73rem; color:#86EFAC; display:flex; align-items:center; gap:0.45rem; margin:0.15rem 0 0.65rem 0; font-weight:600; white-space:nowrap;"><span style="display:inline-block; width:7px; height:7px; background-color:#4ADE80; border-radius:50%; flex-shrink:0;"></span> Gemini LLM Connected</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div style="background:rgba(239, 68, 68, 0.14); border:1px solid rgba(248, 113, 113, 0.32); padding:0.38rem 0.7rem; border-radius:8px; font-size:0.73rem; color:#FCA5A5; display:flex; align-items:center; gap:0.45rem; margin:0.15rem 0 0.65rem 0; font-weight:600; white-space:nowrap;"><span style="display:inline-block; width:7px; height:7px; background-color:#F87171; border-radius:50%; flex-shrink:0;"></span> LLM Offline (Set Key)</div>', unsafe_allow_html=True)

    # Primary Navigation Items (Lucide SVG icons applied cleanly via theme.py)
    primary_nav = [
        "Dashboard",
        "Upload Resumes",
        "Resume Library",
        "AI Resume Chatbot",
        "Candidate Search",
        "ATS Resume Ranking",
        "Job Description Matching",
        "Candidate Comparison",
        "Analytics",
    ]

    st.markdown("<div style='font-size:0.68rem; font-weight:700; color:#818CF8; text-transform:uppercase; letter-spacing:0.09em; padding:10px 0 8px 4px; line-height:1.2;'>MAIN NAVIGATION</div>", unsafe_allow_html=True)

    for option in primary_nav:
        is_active = st.session_state.nav_selection == option
        key_slug = option.replace(" ", "_")
        if st.button(
            option,
            key=f"nav_btn_{key_slug}",
            type="primary" if is_active else "secondary",
            use_container_width=True,
        ):
            st.session_state.nav_selection = option
            st.rerun()

    st.markdown('<div style="height:1px; background:rgba(255,255,255,0.09); margin:0.55rem 0;"></div>', unsafe_allow_html=True)

    # Settings placed near the bottom of the sidebar
    is_settings_active = st.session_state.nav_selection == "Settings"
    if st.button(
        "Settings",
        key="nav_btn_Settings",
        type="primary" if is_settings_active else "secondary",
        use_container_width=True,
    ):
        st.session_state.nav_selection = "Settings"
        st.rerun()

    shortlisted_count = len(db_manager.get_shortlisted_ids())
    stats_html = f"""<div style="display:grid; grid-template-columns:1fr 1fr; gap:0.5rem; margin-top:0.6rem;">
<div style="background:rgba(255,255,255,0.05); border:1px solid rgba(255,255,255,0.09); border-radius:9px; padding:0.5rem 0.65rem;">
<div style="font-size:0.66rem; color:#94A3B8; text-transform:uppercase; letter-spacing:0.05em; font-weight:600;">Indexed</div>
<div style="font-size:1.05rem; font-weight:700; color:#FFFFFF; margin-top:0.1rem;">{len(all_candidates)}</div>
</div>
<div style="background:rgba(255,255,255,0.05); border:1px solid rgba(255,255,255,0.09); border-radius:9px; padding:0.5rem 0.65rem;">
<div style="font-size:0.66rem; color:#94A3B8; text-transform:uppercase; letter-spacing:0.05em; font-weight:600;">Shortlisted</div>
<div style="font-size:1.05rem; font-weight:700; color:#C4B5FD; margin-top:0.1rem;">{shortlisted_count}</div>
</div>
</div>"""
    st.markdown(stats_html, unsafe_allow_html=True)

# ----------------- MAIN CONTENT ROUTING -----------------

# Render Compact Top Navigation Bar & Purple Hero Banner
render_app_header(
    candidate_count=len(all_candidates),
    api_connected=bool(api_key),
    has_jd=has_active_jd,
    current_page=st.session_state.nav_selection,
    db_manager=db_manager,
)

# Route to selected view
if st.session_state.nav_selection == "Dashboard":
    render_dashboard_view(all_candidates, db_manager, api_key)

elif st.session_state.nav_selection == "Upload Resumes":
    render_upload_view(UPLOADS_DIR, CHROMA_DIR, db_manager, api_key)

elif st.session_state.nav_selection == "Resume Library":
    render_library_view(all_candidates, db_manager, api_key)

elif st.session_state.nav_selection == "AI Resume Chatbot":
    render_chatbot_view(all_candidates, DB_PATH, CHROMA_DIR, api_key)

elif st.session_state.nav_selection == "Candidate Search":
    render_search_view(all_candidates, db_manager, api_key)

elif st.session_state.nav_selection == "ATS Resume Ranking":
    render_ranking_view(all_candidates, db_manager, api_key)

elif st.session_state.nav_selection == "Job Description Matching":
    render_matching_view(all_candidates, UPLOADS_DIR, db_manager, api_key)

elif st.session_state.nav_selection == "Candidate Comparison":
    render_comparison_view(all_candidates, db_manager, api_key)

elif st.session_state.nav_selection == "Analytics":
    render_analytics_view(all_candidates, db_manager, api_key)

elif st.session_state.nav_selection == "Settings":
    render_settings_view(UPLOADS_DIR, DB_PATH, CHROMA_DIR, db_manager, api_key)
