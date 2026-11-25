"""
View 4: AI Resume Chatbot with conversational RAG, prompt suggestions, and citations.
"""
import streamlit as st
from typing import List, Dict, Any
from rag.retriever import get_rag_response
from components.cards import render_empty_state, get_lucide_icon
from utils.helpers import render_html

SUGGESTED_QUERIES = [
    "Find Python developers with 3+ years of experience.",
    "Which candidates have React and Node.js skills?",
    "Compare candidates for a backend developer role.",
    "Show candidates with experience in AI and machine learning.",
    "List all candidates with their degrees and resume scores."
]

def render_chatbot_view(candidates: List[Dict[str, Any]], db_path: str, chroma_dir: str, api_key: str):
    st.markdown(f'<div class="ts-section-header"><div class="ts-section-title"><span style="color:#6C4BF4;">{get_lucide_icon("bot")}</span> AI Resume RAG Assistant</div></div>', unsafe_allow_html=True)
    st.markdown("Ask deep questions about candidate profiles, qualifications, and project experience. The conversational RAG engine retrieves dense vector chunks from **ChromaDB** and candidate metadata from **SQLite**, synthesized by **Gemini 2.5 Flash**.")

    if not api_key:
        st.warning("Gemini API Key is missing. Please enter your API key in Settings or add GOOGLE_API_KEY to your environment.")
        return

    if not candidates:
        render_empty_state(
            icon="bot",
            title="No Resume Documents to Query",
            description="The vector store has no indexed resumes. Upload resumes first to chat with candidate data."
        )
        return

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Chat suggestions
    st.markdown("<p style='font-size:0.85rem; font-weight:600; color:#94a3b8; margin-bottom:0.4rem;'>💡 SUGGESTED QUESTIONS</p>", unsafe_allow_html=True)
    chip_cols = st.columns(len(SUGGESTED_QUERIES))
    selected_suggestion = None
    for idx, query in enumerate(SUGGESTED_QUERIES):
        with chip_cols[idx]:
            # Compact chip buttons
            short_label = query if len(query) < 28 else query[:25] + "..."
            if st.button(short_label, key=f"chip_{idx}", use_container_width=True, help=query):
                selected_suggestion = query

    # Chat history display container
    chat_container = st.container(height=520)
    with chat_container:
        if not st.session_state.messages:
            welcome_html = """
            <div style="background:#FFFFFF; border:1px solid #E2E8F0; border-radius:12px; padding:1.5rem; margin-bottom:1rem; color:#475569;">
                <h4 style="color:#111827; margin-top:0;">👋 Welcome to TalentSync RAG Intelligence!</h4>
                <p>I can help you analyze candidates across all stored resumes. Ask me to:</p>
                <ul>
                    <li>Filter candidates by specific tech stacks and experience duration.</li>
                    <li>Extract key achievements, certifications, and educational background.</li>
                    <li>Synthesize candidate profiles against specific role requirements.</li>
                </ul>
            </div>
            """
            render_html(welcome_html)

        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

    # Input handling
    user_input = st.chat_input("Ask a question about candidates, skills, or experience...")
    prompt_to_send = selected_suggestion if selected_suggestion else user_input

    if prompt_to_send:
        # Append user message
        st.session_state.messages.append({"role": "user", "content": prompt_to_send})
        with chat_container:
            with st.chat_message("user"):
                st.markdown(prompt_to_send)

            with st.chat_message("assistant"):
                with st.spinner("Retrieving vector embeddings and querying Gemini..."):
                    # Call existing get_rag_response function to preserve full compatibility
                    response = get_rag_response(
                        query=prompt_to_send,
                        chat_history=st.session_state.messages[:-1],
                        api_key=api_key,
                        db_path=db_path,
                        chroma_dir=chroma_dir
                    )
                    st.markdown(response)

        # Append assistant message
        st.session_state.messages.append({"role": "assistant", "content": response})

    # Clear chat utility
    col_clear, col_info = st.columns([1, 4])
    with col_clear:
        if st.session_state.messages:
            if st.button("🗑️ Clear Conversation", use_container_width=True, type="secondary"):
                st.session_state.messages = []
                st.rerun()
    with col_info:
        st.caption("Powered by Gemini 2.5 Flash + Gemini Embedding 2 + ChromaDB Semantic Retrieval.")
