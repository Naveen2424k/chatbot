"""
View 2: Resume Upload and Processing matching the TalentSync AI enterprise design system.
Includes 4-step workflow cards, drag-and-drop uploader, processing options card, and audit logs.
"""
import os
import streamlit as st
from rag.parser import extract_text, parse_resume_metadata
from rag.vectorstore import add_resume_to_vector_store
from utils.helpers import (
    MAX_FILE_SIZE_BYTES,
    validate_resume_file,
    sanitize_filename,
    extract_name_from_filename,
    render_html,
)

_WORKFLOW_HTML = """<div class="ts-workflow-grid">
<div class="ts-step-card">
<div class="ts-step-icon">
<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"/><path d="M12 12v9"/><path d="m16 16-4-4-4 4"/></svg>
</div>
<div>
<div class="ts-step-title">1. Upload &amp; Ingest</div>
<div class="ts-step-desc">Add PDF/DOCX resumes</div>
</div>
</div>
<div class="ts-step-card">
<div class="ts-step-icon">
<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>
</div>
<div>
<div class="ts-step-title">2. Extract &amp; Structure</div>
<div class="ts-step-desc">Generate structured metadata</div>
</div>
</div>
<div class="ts-step-card">
<div class="ts-step-icon">
<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/></svg>
</div>
<div>
<div class="ts-step-title">3. Vector Indexing</div>
<div class="ts-step-desc">Create embeddings &amp; store</div>
</div>
</div>
<div class="ts-step-card">
<div class="ts-step-icon">
<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
</div>
<div>
<div class="ts-step-title">4. AI-Powered Search</div>
<div class="ts-step-desc">Find the right candidates fast</div>
</div>
</div>
</div>"""


def render_upload_view(uploads_dir: str, chroma_dir: str, db_manager, api_key: str):
    # 1. 4-Step Horizontal Processing Workflow
    st.markdown(_WORKFLOW_HTML, unsafe_allow_html=True)

    # 2. Section Heading
    st.markdown(
        '<div class="ts-section-header"><div class="ts-section-title">'
        '<span style="color:#6C4BF4; display:inline-flex; align-items:center;">'
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" x2="12" y1="3" y2="15"/></svg>'
        '</span> Ingest &amp; Process Resumes'
        '</div></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        "<p style='color:#64748B; font-size:0.92rem; margin-top:-0.4rem; margin-bottom:1rem;'>"
        "Upload candidate resumes in <strong style='color:#111827;'>PDF</strong> or <strong style='color:#111827;'>DOCX</strong> format. "
        "The system extracts raw text, generates structured metadata with <strong style='color:#111827;'>Gemini 2.5 Flash</strong>, "
        "computes dense vectors with <strong style='color:#111827;'>Gemini Embedding 2</strong>, and stores them in "
        "<strong style='color:#111827;'>ChromaDB</strong> and <strong style='color:#111827;'>SQLite</strong>.</p>",
        unsafe_allow_html=True,
    )

    # 3. Amber Warning Banner with Settings Shortcut if API key missing
    if not api_key:
        warn_col, btn_col = st.columns([4.5, 1.2])
        with warn_col:
            st.markdown(
                '<div class="ts-amber-banner">'
                '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><line x1="12" x2="12" y1="9" y2="13"/><line x1="12" x2="12.01" y1="17" y2="17"/></svg>'
                '<span>Google Gemini API Key is required to process resumes. Please configure your key in Settings or your .env file.</span>'
                '</div>',
                unsafe_allow_html=True,
            )
        with btn_col:
            if st.button("Go to Settings", key="upload_goto_settings", type="secondary", use_container_width=True):
                st.session_state.nav_selection = "Settings"
                st.rerun()

    # 4. Upload Zone + Processing Options Card
    max_mb = MAX_FILE_SIZE_BYTES // (1024 * 1024)
    col_opt1, col_opt2 = st.columns([2.2, 1.0])

    with col_opt1:
        uploaded_files = st.file_uploader(
            f"Select or drop resumes here (PDF, DOCX • Up to {max_mb}MB per file):",
            type=["pdf", "docx"],
            accept_multiple_files=True,
            key="page_resume_uploader",
            help=f"Maximum {max_mb}MB per document. Supports PDF and DOCX.",
        )

    with col_opt2:
        st.markdown(
            '<div class="ts-panel-card" style="margin-bottom:0.5rem;">'
            '<div style="font-size:0.9rem; font-weight:700; color:#111827; margin-bottom:0.25rem; display:flex; align-items:center; gap:0.4rem;">'
            '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#6C4BF4" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>'
            ' Processing Options</div>'
            '<div style="font-size:0.78rem; color:#64748B;">Control duplicate handling during ingestion.</div>'
            '</div>',
            unsafe_allow_html=True,
        )
        overwrite_duplicates = st.checkbox(
            "Overwrite duplicate candidates",
            value=True,
            help="If a resume with the same filename or email already exists, update the existing record instead of skipping.",
        )

    if uploaded_files:
        file_items = "".join(
            f'<div style="display:flex; justify-content:space-between; padding:0.35rem 0; border-bottom:1px solid #F1F5F9; font-size:0.84rem;">'
            f'<span style="color:#111827; font-weight:600;">{f.name}</span>'
            f'<span style="color:#64748B;">{f.size / 1024:.1f} KB</span>'
            f'</div>'
            for f in uploaded_files
        )
        render_html(
            f'<div class="ts-panel-card">'
            f'<div style="font-size:0.82rem; font-weight:700; color:#4F46E5; margin-bottom:0.4rem;">'
            f'{len(uploaded_files)} file(s) ready for processing</div>'
            f'{file_items}'
            f'</div>'
        )

        if st.button("Start Ingestion & Vector Indexing", disabled=not api_key, type="primary", use_container_width=True):
            progress_bar = st.progress(0.0)
            status_text = st.empty()

            success_count = 0
            failed_count = 0
            skipped_count = 0
            processed_results = []

            for idx, file in enumerate(uploaded_files):
                is_valid, err_msg = validate_resume_file(file)
                if not is_valid:
                    failed_count += 1
                    db_manager.log_upload(file.name, "Failed", err_msg)
                    processed_results.append({"file": file.name, "status": "Failed", "details": err_msg})
                    progress_bar.progress((idx + 1) / len(uploaded_files))
                    continue

                safe_name = sanitize_filename(file.name)
                file_path = os.path.join(uploads_dir, safe_name)

                dup_reason = db_manager.candidate_exists(safe_name)
                if dup_reason and not overwrite_duplicates:
                    skipped_count += 1
                    db_manager.log_upload(safe_name, "Skipped", dup_reason)
                    processed_results.append({"file": safe_name, "status": "Skipped", "details": dup_reason})
                    progress_bar.progress((idx + 1) / len(uploaded_files))
                    continue

                status_text.text(f"Extracting and analyzing {safe_name} ({idx + 1}/{len(uploaded_files)})...")

                try:
                    with open(file_path, "wb") as f:
                        f.write(file.getbuffer())

                    text = extract_text(file_path)
                    if not text.strip():
                        failed_count += 1
                        db_manager.log_upload(safe_name, "Failed", "No readable text extracted.")
                        processed_results.append({"file": safe_name, "status": "Failed", "details": "No readable text extracted."})
                        progress_bar.progress((idx + 1) / len(uploaded_files))
                        continue

                    metadata = parse_resume_metadata(text, api_key)
                    metadata["id"] = safe_name
                    metadata["resume_path"] = file_path

                    if not metadata.get("name") or metadata.get("name").strip() == "Unknown":
                        metadata["name"] = extract_name_from_filename(safe_name)

                    if isinstance(metadata.get("skills"), list):
                        metadata["skills"] = ", ".join(metadata["skills"])

                    db_ok = db_manager.add_or_update_candidate(metadata)
                    vector_ok = add_resume_to_vector_store(file_path, safe_name, api_key, chroma_dir)

                    if db_ok and vector_ok:
                        success_count += 1
                        db_manager.log_upload(safe_name, "Success", f"Parsed as {metadata.get('name')}")
                        processed_results.append({
                            "file": safe_name,
                            "status": "Success",
                            "name": metadata.get("name"),
                            "skills": metadata.get("skills"),
                            "score": metadata.get("resume_score"),
                            "details": "Indexed in SQLite & ChromaDB",
                        })
                    else:
                        failed_count += 1
                        msg = "DB or Vector indexing issue"
                        db_manager.log_upload(safe_name, "Failed", msg)
                        processed_results.append({"file": safe_name, "status": "Failed", "details": msg})

                except Exception as e:
                    failed_count += 1
                    db_manager.log_upload(safe_name, "Failed", str(e))
                    processed_results.append({"file": safe_name, "status": "Failed", "details": str(e)})

                progress_bar.progress((idx + 1) / len(uploaded_files))

            status_text.empty()
            progress_bar.empty()

            if success_count > 0:
                st.success(f"Successfully processed and indexed {success_count} resume(s)!")
            if skipped_count > 0:
                st.info(f"Skipped {skipped_count} duplicate resume(s).")
            if failed_count > 0:
                st.error(f"Failed to process {failed_count} file(s).")

            st.markdown("#### Ingestion Summary")
            for res in processed_results:
                badge_style = (
                    "background:#DCFCE7; color:#15803D; border:1px solid #86EFAC;"
                    if res["status"] == "Success"
                    else (
                        "background:#FEF3C7; color:#92400E; border:1px solid #FDE68A;"
                        if res["status"] == "Skipped"
                        else "background:#FEE2E2; color:#B91C1C; border:1px solid #FECACA;"
                    )
                )
                card_html = f"""<div class="ts-panel-card" style="display:flex; justify-content:space-between; align-items:center;">
<div>
<strong style="color:#111827;">{res['file']}</strong>
<div style="font-size:0.84rem; color:#64748B; margin-top:0.2rem;">
{f"Candidate: <strong style='color:#111827;'>{res.get('name')}</strong> | Score: {res.get('score')}/100" if res['status'] == 'Success' else res['details']}
</div>
</div>
<span class="ts-badge" style="{badge_style}">{res['status']}</span>
</div>"""
                render_html(card_html)

    st.markdown("---")
    st.markdown("<h4 style='font-size:1.05rem; font-weight:700; color:#111827; margin-bottom:0.65rem;'>Recent Ingestion Logs</h4>", unsafe_allow_html=True)
    logs = db_manager.get_upload_logs(limit=15)
    if logs:
        import pandas as pd
        df_logs = pd.DataFrame(logs)[["filename", "status", "message", "timestamp"]]
        df_logs.columns = ["Filename", "Status", "Message", "Timestamp"]
        st.dataframe(df_logs, use_container_width=True, hide_index=True)
    else:
        st.caption("No historical upload logs recorded yet.")
