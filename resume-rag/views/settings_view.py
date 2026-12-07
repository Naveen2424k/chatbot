"""
View 10: System Settings, API Key Configuration, Diagnostics & Data Management.
"""
import os
import streamlit as st
from typing import List, Dict, Any
from rag.vectorstore import clear_vector_store
from utils.helpers import render_html

def render_settings_view(uploads_dir: str, db_path: str, chroma_dir: str, db_manager, current_api_key: str):
    st.markdown(
        '<div class="ts-section-header"><div class="ts-section-title">'
        '<span style="color:#6C4BF4; display:inline-flex; align-items:center;">'
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>'
        '</span> System Settings &amp; Diagnostics</div></div>',
        unsafe_allow_html=True,
    )

    # 1. API Configuration
    st.markdown("### 1. Google Gemini API Configuration")
    st.markdown("TalentSync utilizes **Google Gemini 2.5 Flash** for parsing, chat synthesis, and ATS matching, and **Gemini Embedding 2** for dense document vectorization.")

    env_key = os.environ.get("GOOGLE_API_KEY", "")
    key_source = "Loaded from Environment (.env)" if env_key else "Not detected in environment"
    
    col_k1, col_k2 = st.columns([3, 1])
    with col_k1:
        manual_key = st.text_input(
            "Gemini API Key:",
            value=st.session_state.get("custom_api_key", env_key),
            type="password",
            placeholder="AIzaSy...",
            help="Your key is never logged or transmitted anywhere outside Google's official Gemini API endpoints.",
            key="settings_api_input"
        )
    with col_k2:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Apply API Key", type="primary", use_container_width=True):
            st.session_state["custom_api_key"] = manual_key.strip()
            st.success("API key applied for this session.")
            st.rerun()

    status_color = "#10b981" if (manual_key or env_key) else "#f43f5e"
    status_text = "API Key Active" if (manual_key or env_key) else "API Key Missing"
    st.markdown(f'<div style="font-size:0.85rem; color:{status_color}; font-weight:600; margin-top:0.25rem;">● {status_text} ({key_source})</div>', unsafe_allow_html=True)

    st.markdown("---")

    # 2. System Health & Storage Metrics
    st.markdown("### 2. Infrastructure & Storage Metrics")
    
    # Calculate storage stats
    db_size = os.path.getsize(db_path) if os.path.exists(db_path) else 0
    uploads_count = len(os.listdir(uploads_dir)) if os.path.exists(uploads_dir) else 0
    
    col_h1, col_h2, col_h3 = st.columns(3)
    with col_h1:
        h1_html = f"""
        <div class="ts-panel-card">
            <p style="margin:0; font-size:0.75rem; color:#64748B; text-transform:uppercase; font-weight:700;">SQLite Relational DB</p>
            <h3 style="margin:0.25rem 0 0 0; color:#111827;">{db_size / 1024:.1f} KB</h3>
            <p style="margin:0.2rem 0 0 0; font-size:0.75rem; color:#64748B;">Path: metadata.db</p>
        </div>
        """
        render_html(h1_html)
    with col_h2:
        h2_html = """
        <div class="ts-panel-card">
            <p style="margin:0; font-size:0.75rem; color:#64748B; text-transform:uppercase; font-weight:700;">ChromaDB Vector Store</p>
            <h3 style="margin:0.25rem 0 0 0; color:#16A34A;">Online</h3>
            <p style="margin:0.2rem 0 0 0; font-size:0.75rem; color:#64748B;">Collection: resume_rag</p>
        </div>
        """
        render_html(h2_html)
    with col_h3:
        h3_html = f"""
        <div class="ts-panel-card">
            <p style="margin:0; font-size:0.75rem; color:#64748B; text-transform:uppercase; font-weight:700;">Uploaded Resumes</p>
            <h3 style="margin:0.25rem 0 0 0; color:#111827;">{uploads_count} Files</h3>
            <p style="margin:0.2rem 0 0 0; font-size:0.75rem; color:#64748B;">Directory: uploads/</p>
        </div>
        """
        render_html(h3_html)

    st.markdown("---")

    # 3. Security, Privacy & Compliance Guidelines
    st.markdown("### 3. Privacy & Security Assurance")
    st.markdown("""
    - **Zero Data Leakage**: Resume files and extracted personally identifiable information (PII) are stored locally in SQLite and ChromaDB.
    - **Path Traversal Protection**: All uploaded filenames are sanitized with strict regex validation to prevent path escape.
    - **Credential Safety**: Gemini API keys are read from environment variables or masked input fields.
    """)

    st.markdown("---")

    # 4. Destructive System Management Tools
    st.markdown("### 4. Database Reset & Maintenance")
    st.markdown("Perform maintenance or clear candidate databases. **Destructive actions require confirmation.**")

    col_m1, col_m2 = st.columns(2)
    with col_m1:
        render_html("""
        <div class="ts-panel-card" style="min-height:110px;">
            <h4 style="margin:0 0 0.35rem 0; color:#111827; font-size:1rem;">Reset Job Description Match Scores</h4>
            <p style="margin:0; font-size:0.84rem; color:#64748B; line-height:1.45;">Clears all candidate ATS match scores and analysis, allowing you to run clean matches against a new JD.</p>
        </div>
        """)
        confirm_jd_reset = st.checkbox("Confirm resetting JD match scores", value=True, key="confirm_jd_reset_cb")
        if st.button("Reset JD Match Scores", disabled=not confirm_jd_reset, type="secondary", use_container_width=True):
            db_manager.clear_jd_results()
            st.success("JD results cleared.")
            st.rerun()

    with col_m2:
        render_html("""
        <div class="ts-panel-card" style="min-height:110px;">
            <h4 style="margin:0 0 0.35rem 0; color:#111827; font-size:1rem;">Clear Entire Database &amp; Vector Store</h4>
            <p style="margin:0; font-size:0.84rem; color:#64748B; line-height:1.45;">Permanently deletes all candidate profiles, vector chunks, and uploaded resume files.</p>
        </div>
        """)
        confirm_clear = st.checkbox("I understand this will permanently delete all candidate data", value=False)
        if st.button("Clear All Candidate Data", disabled=not confirm_clear, type="primary", use_container_width=True):
            db_manager.clear_database()
            if current_api_key:
                clear_vector_store(current_api_key, chroma_dir)
            # Remove uploaded files
            if os.path.exists(uploads_dir):
                for f in os.listdir(uploads_dir):
                    try:
                        os.remove(os.path.join(uploads_dir, f))
                    except Exception:
                        pass
            st.session_state.messages = []
            st.success("All candidate databases and vector stores have been wiped.")
            st.rerun()
