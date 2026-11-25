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
if "theme_mode" not in st.session_state:
    st.session_state.theme_mode = "dark"

# Inject Custom Enterprise SaaS Theme
st.markdown(get_custom_css(st.session_state.theme_mode), unsafe_allow_html=True)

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
has_active_jd = os.path.exists(active_jd_path) or ('match_percentage' in pd.DataFrame(all_candidates).columns and pd.DataFrame(all_candidates)['match_percentage'].notna().any() if all_candidates else False)

# ----------------- SIDEBAR NAVIGATION -----------------
with st.sidebar:
    st.markdown("""<div style="display:flex; align-items:center; gap:0.75rem; margin-bottom:1.25rem; padding-bottom:1rem; border-bottom:1px solid #1e293b;">
<div style="background:linear-gradient(135deg, #6366f1 0%, #4f46e5 100%); padding:0.55rem; border-radius:10px; display:flex; align-items:center; justify-content:center; box-shadow:0 4px 12px rgba(99, 102, 241, 0.35);">
<svg width="22" height="22" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
<path d="M19 3H5C3.9 3 3 3.9 3 5V19C3 20.1 3.9 21 5 21H19C20.1 21 21 20.1 21 19V5C21 3.9 20.1 3 19 3ZM12 6C13.66 6 15 7.34 15 9C15 10.66 13.66 12 12 12C10.34 12 9 10.66 9 9C9 7.34 10.34 6 12 6ZM18 18H6V17C6 15 10 13.9 12 13.9C14 13.9 18 15 18 17V18Z" fill="white"/>
</svg>
</div>
<div>
<span style="font-size:1.25rem; font-weight:800; color:var(--ts-text-main); letter-spacing:-0.5px; display:block;">TalentSync AI</span>
<span style="font-size:0.75rem; color:var(--ts-text-muted); font-weight:500;">Enterprise RAG Suite</span>
</div>
</div>""", unsafe_allow_html=True)

    # API Connection Indicator
    if api_key:
        st.markdown('<div style="background:rgba(16, 185, 129, 0.08); border:1px solid rgba(16, 185, 129, 0.25); padding:0.45rem 0.75rem; border-radius:8px; font-size:0.78rem; color:#34d399; display:flex; align-items:center; gap:0.5rem; margin-bottom:1.25rem; font-weight:600;"><span style="display:inline-block; width:6px; height:6px; background-color:#34d399; border-radius:50%; box-shadow:0 0 8px #34d399;"></span> Gemini LLM Connected</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div style="background:rgba(239, 68, 68, 0.08); border:1px solid rgba(239, 68, 68, 0.25); padding:0.45rem 0.75rem; border-radius:8px; font-size:0.78rem; color:#f87171; display:flex; align-items:center; gap:0.5rem; margin-bottom:1.25rem; font-weight:600;"><span style="display:inline-block; width:6px; height:6px; background-color:#f87171; border-radius:50%;"></span> LLM Offline (Set API Key)</div>', unsafe_allow_html=True)

    # 10 Professional Navigation Options
    nav_options = [
        "Dashboard",
        "Upload Resumes",
        "Resume Library",
        "AI Resume Chatbot",
        "Candidate Search",
        "ATS Resume Ranking",
        "Job Description Matching",
        "Candidate Comparison",
        "Analytics",
        "Settings"
    ]

    icons = {
        "Dashboard": "📊",
        "Upload Resumes": "📥",
        "Resume Library": "📚",
        "AI Resume Chatbot": "💬",
        "Candidate Search": "🔍",
        "ATS Resume Ranking": "🏆",
        "Job Description Matching": "🎯",
        "Candidate Comparison": "⚖️",
        "Analytics": "📈",
        "Settings": "⚙️"
    }

    st.markdown("<p style='font-size:0.75rem; font-weight:700; color:var(--ts-text-muted); text-transform:uppercase; letter-spacing:0.08em; margin-bottom:0.5rem;'>MAIN NAVIGATION</p>", unsafe_allow_html=True)

    for option in nav_options:
        is_active = st.session_state.nav_selection == option
        btn_label = f"{icons.get(option, '•')}  {option}"
        if st.button(
            btn_label,
            key=f"nav_btn_{option}",
            type="primary" if is_active else "secondary",
            use_container_width=True,
        ):
            st.session_state.nav_selection = option
            st.rerun()

    st.markdown("---")
    
    # Candidate Counter & Quick Stats in Sidebar
    shortlisted_count = len(db_manager.get_shortlisted_ids())
    stats_html = f"""<div style="background:var(--ts-bg-card); border:1px solid var(--ts-border); border-radius:10px; padding:0.75rem 0.9rem; font-size:0.82rem; color:var(--ts-text-sub); line-height:1.7; margin-bottom:0.85rem;">
<div>👥 <strong>{len(all_candidates)}</strong> Candidates Indexed</div>
<div>⭐ <strong>{shortlisted_count}</strong> Shortlisted</div>
</div>"""
    st.markdown(stats_html, unsafe_allow_html=True)

    # Theme Toggle
    is_light = st.session_state.theme_mode == "light"
    theme_label = "🌙 Switch to Dark Mode" if is_light else "☀️ Switch to Light Mode"
    if st.button(theme_label, use_container_width=True, key="theme_toggle_btn"):
        st.session_state.theme_mode = "dark" if is_light else "light"
        st.rerun()

# ----------------- MAIN CONTENT ROUTING -----------------

# Render Top App Header
render_app_header(
    candidate_count=len(all_candidates),
    api_connected=bool(api_key),
    has_jd=has_active_jd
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
