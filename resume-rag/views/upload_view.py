"""
View 2: Resume Upload and Processing with validation, duplicate detection, progress feedback, and previews.
"""
import os
import streamlit as st
from typing import List, Dict, Any
from rag.parser import extract_text, parse_resume_metadata
from rag.vectorstore import add_resume_to_vector_store
from utils.helpers import validate_resume_file, sanitize_filename, extract_name_from_filename, render_html

def render_upload_view(uploads_dir: str, chroma_dir: str, db_manager, api_key: str):
    st.markdown('<div class="ts-section-header"><div class="ts-section-title">📥 Ingest & Process Resumes</div></div>', unsafe_allow_html=True)
    st.markdown("Upload candidate resumes in **PDF** or **DOCX** format. The system extracts raw text, generates structured metadata with **Gemini 2.5 Flash**, computes dense vectors with **Gemini Embedding 2**, and stores them in ChromaDB and SQLite.")

    if not api_key:
        st.warning("⚠️ Google Gemini API Key is required to process resumes. Please configure your key in Settings or your .env file.")

    # Upload options
    col_opt1, col_opt2 = st.columns([2, 1])
    with col_opt1:
        uploaded_files = st.file_uploader(
            "Select or drop resumes here:",
            type=["pdf", "docx"],
            accept_multiple_files=True,
            key="page_resume_uploader",
            help="Maximum 15MB per document. Supports PDF and DOCX."
        )
    with col_opt2:
        st.markdown("<br>", unsafe_allow_html=True)
        overwrite_duplicates = st.checkbox("Overwrite duplicate candidates", value=True, help="If a resume with the same filename or email already exists, update the existing record instead of skipping.")

    if uploaded_files:
        st.markdown(f"**{len(uploaded_files)} file(s) selected for processing.**")

        # Process button
        if st.button("⚡ Start Ingestion & Vector Indexing", disabled=not api_key, type="primary", use_container_width=True):
            progress_bar = st.progress(0.0)
            status_text = st.empty()
            
            success_count = 0
            failed_count = 0
            skipped_count = 0
            processed_results = []

            for idx, file in enumerate(uploaded_files):
                # 1. Validation
                is_valid, err_msg = validate_resume_file(file)
                if not is_valid:
                    failed_count += 1
                    db_manager.log_upload(file.name, "Failed", err_msg)
                    processed_results.append({
                        "file": file.name,
                        "status": "Failed",
                        "details": err_msg
                    })
                    continue

                safe_name = sanitize_filename(file.name)
                file_path = os.path.join(uploads_dir, safe_name)

                # Check duplicate
                dup_reason = db_manager.candidate_exists(safe_name)
                if dup_reason and not overwrite_duplicates:
                    skipped_count += 1
                    db_manager.log_upload(safe_name, "Skipped", dup_reason)
                    processed_results.append({
                        "file": safe_name,
                        "status": "Skipped",
                        "details": dup_reason
                    })
                    continue

                status_text.text(f"Extracting and analyzing {safe_name} ({idx+1}/{len(uploaded_files)})...")

                try:
                    # Save file locally
                    with open(file_path, "wb") as f:
                        f.write(file.getbuffer())

                    # Step 1: Extract text
                    text = extract_text(file_path)
                    if not text.strip():
                        failed_count += 1
                        db_manager.log_upload(safe_name, "Failed", "No readable text extracted.")
                        processed_results.append({
                            "file": safe_name,
                            "status": "Failed",
                            "details": "No readable text extracted."
                        })
                        continue

                    # Step 2: Use LLM to extract metadata (preserves existing function and prompt)
                    metadata = parse_resume_metadata(text, api_key)
                    metadata['id'] = safe_name
                    metadata['resume_path'] = file_path

                    # Name fallback
                    if not metadata.get('name') or metadata.get('name').strip() == 'Unknown':
                        metadata['name'] = extract_name_from_filename(safe_name)

                    # Skills formatting
                    if isinstance(metadata.get('skills'), list):
                        metadata['skills'] = ", ".join(metadata['skills'])

                    # Step 3: Save to SQLite
                    db_ok = db_manager.add_or_update_candidate(metadata)

                    # Step 4: Chunk & index in ChromaDB
                    vector_ok = add_resume_to_vector_store(file_path, safe_name, api_key, chroma_dir)

                    if db_ok and vector_ok:
                        success_count += 1
                        db_manager.log_upload(safe_name, "Success", f"Parsed as {metadata.get('name')}")
                        processed_results.append({
                            "file": safe_name,
                            "status": "Success",
                            "name": metadata.get('name'),
                            "skills": metadata.get('skills'),
                            "score": metadata.get('resume_score'),
                            "details": "Indexed in SQLite & ChromaDB"
                        })
                    else:
                        failed_count += 1
                        msg = "DB or Vector indexing issue"
                        db_manager.log_upload(safe_name, "Failed", msg)
                        processed_results.append({
                            "file": safe_name,
                            "status": "Failed",
                            "details": msg
                        })

                except Exception as e:
                    failed_count += 1
                    db_manager.log_upload(safe_name, "Failed", str(e))
                    processed_results.append({
                        "file": safe_name,
                        "status": "Failed",
                        "details": str(e)
                    })

                progress_bar.progress((idx + 1) / len(uploaded_files))

            status_text.empty()
            progress_bar.empty()

            if success_count > 0:
                st.success(f"🎉 Successfully processed and indexed {success_count} resume(s)!")
            if skipped_count > 0:
                st.info(f"ℹ️ Skipped {skipped_count} duplicate resume(s).")
            if failed_count > 0:
                st.error(f"❌ Failed to process {failed_count} file(s).")

            # Display ingestion result cards
            st.markdown("### Ingestion Summary")
            for res in processed_results:
                badge_type = "ts-badge-success" if res["status"] == "Success" else ("ts-badge-warning" if res["status"] == "Skipped" else "ts-badge-danger")
                card_html = f"""
                <div style="background:#111827; border:1px solid #1f2937; border-radius:10px; padding:1rem; margin-bottom:0.75rem; display:flex; justify-content:space-between; align-items:center;">
                    <div>
                        <strong style="color:#f8fafc;">{res['file']}</strong>
                        <div style="font-size:0.85rem; color:#94a3b8; margin-top:0.25rem;">
                            {f"Candidate: <strong>{res.get('name')}</strong> | Score: {res.get('score')}/100" if res['status'] == 'Success' else res['details']}
                        </div>
                    </div>
                    <span class="ts-badge {badge_type}">{res['status']}</span>
                </div>
                """
                render_html(card_html)

    st.markdown("---")
    # Processing history / audit logs
    st.markdown("<h4 style='font-size:1.1rem; font-weight:700; color:#f8fafc; margin-bottom:0.75rem;'>Recent Ingestion Logs</h4>", unsafe_allow_html=True)
    logs = db_manager.get_upload_logs(limit=15)
    if logs:
        import pandas as pd
        df_logs = pd.DataFrame(logs)[['filename', 'status', 'message', 'timestamp']]
        df_logs.columns = ['Filename', 'Status', 'Message', 'Timestamp']
        st.dataframe(df_logs, use_container_width=True, hide_index=True)
    else:
        st.caption("No historical upload logs recorded yet.")
