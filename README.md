# 💼 TalentSync AI • AI Resume Analyzer & RAG Recruiter Suite

An enterprise-grade, production-ready recruiter suite, AI resume analyzer, and conversational RAG (Retrieval-Augmented Generation) chatbot. Built using **Streamlit**, **LangChain**, **SQLite**, **ChromaDB**, **Plotly**, and **Google Gemini 2.5 Flash / Gemini Embedding 2**.

---

## 🖥️ Application UI Preview

![Streamlit Application Dashboard](assets/streamlit_dashboard.png)

---

## 🏗️ System Architecture & Workflow

The system implements a **hybrid storage architecture**: relational metadata is tracked in SQLite (`database/metadata.db`), while dense document vector embeddings are indexed in ChromaDB (`chroma_db/`). This allows recruiters to perform exact relational filtering and deep semantic search simultaneously.

![RAG System Architecture](assets/rag_architecture.png)

```mermaid
flowchart TD
    subgraph Ingestion Pipeline [1. Ingestion & Indexing Pipeline]
        A[Resume Uploads: PDF/DOCX] --> B[Text Extractors: PyPDF / docx2txt]
        B --> C[Gemini Structured Parser: Gemini 2.5 Flash]
        C -->|Candidate JSON Profile| D[(SQLite DB: metadata.db)]
        B -->|Recursive Chunking| E[Gemini Embedding 2]
        E -->|Dense Vectors 3072-dim| F[(ChromaDB Vector Store)]
    end

    subgraph Chat Pipeline [2. Conversational RAG Query Flow]
        G[Recruiter Query] --> H{Search Strategy}
        H -->|Semantic Search| F
        H -->|Relational Metadata| D
        F -->|Context Chunks| I[Hybrid Context Combiner]
        D -->|Candidate Profiles| I
        I -->|Structured Context + Chat History| J[Gemini 2.5 Flash LLM]
        J -->|Conversational Answer + Citations| K[Recruiter Chat UI]
    end

    subgraph ATS Matching [3. Job Description Matching & ATS Ranking]
        L[Job Description: PDF/Text] --> M[ATS Ranker Module]
        D -->|Existing Candidates| M
        M -->|Comparative Evaluation| N[Gemini 2.5 Flash LLM]
        N -->|ATS Score, Strengths & Gaps JSON| O[SQLite Relational DB]
        O -->|Analytics & Comparison Matrix| P[TalentSync Suite]
    end
```

---

## 🧭 Navigation Views

TalentSync features a 10-module navigation sidebar:

1. **📊 Dashboard**: Real-time KPI cards, pipeline ingestion health, experience distribution, top skills frequency, and quick actions.
2. **📥 Upload Resumes**: Drag-and-drop resume ingestion (PDF/DOCX), file validation (size/type), duplicate detection, real-time progress indicators, and audit logging.
3. **📚 Resume Library**: Searchable candidate profiles, detailed inspector modal, raw resume text viewer, candidate shortlisting, and CSV export.
4. **💬 AI Resume Chatbot**: Conversational RAG assistant with suggested query chips, persistent session memory, candidate citations, and clear options.
5. **🔍 Candidate Search**: Multi-faceted filter system by keyword, experience slider, score thresholds, dynamic skills multiselect, and education tags.
6. **🏆 ATS Resume Ranking**: Leaderboard ranking candidates by resume quality and ATS fit with grade badges (A+, A, B, C, D) and factor breakdowns.
7. **🎯 Job Description Matching**: Match candidates against uploaded JD PDFs or pasted text, extracting strengths, missing qualification gaps, and recommendation categories.
8. **⚖️ Candidate Comparison**: Side-by-side benchmarking matrix comparing 2 to 4 candidates across skills, experience, education, and scores.
9. **📈 Analytics**: Plotly-powered visual analytics including skill demand frequency, experience vs. score correlation, and JD fit breakdowns.
10. **⚙️ Settings**: Gemini API key management, database health diagnostics, privacy assurances, and safe data reset controls.

---

## 🛠️ Technology Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Frontend UI** | `Streamlit` | Modern SaaS responsive UI, cards, custom theme CSS |
| **Visualizations** | `Plotly Express` | Interactive distribution, frequency, and scatter charts |
| **Orchestration** | `LangChain` | RAG retrieval chain, memory management, and parser schemas |
| **LLM Model** | `Gemini 2.5 Flash` | Structured metadata parsing, ATS evaluation, and chatbot responses |
| **Embedding Model**| `Gemini Embedding 2` | Dense vector generation for semantic resume chunk search |
| **Vector Database** | `ChromaDB` | Vector store for chunk indexing and cosine-similarity searches |
| **Relational DB** | `SQLite` | Persistent storage for candidate profiles, shortlists, and logs |
| **Testing** | `pytest` | Automated unit and regression test suite |

---

## 🚀 Installation & Local Execution

### Pre-requisites
* **Python 3.10+** (Python 3.11 recommended)
* **Google Gemini API Key** (Obtain from [Google AI Studio](https://aistudio.google.com/))

### 1. Setup Environment
Clone the repository and navigate to the project directory:
```bash
git clone https://github.com/Naveen2424k/chatbot.git
cd chatbot/resume-rag
```

Create and activate a virtual environment:
```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Credentials
Create a `.env` file in `resume-rag/`:
```env
GOOGLE_API_KEY=your_actual_gemini_api_key_here
```
*(Alternatively, enter your API key directly in the application's **Settings** view.)*

### 4. Run the Application
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

---

## 🧪 Automated Testing

Execute the test suite using `pytest`:
```bash
cd resume-rag
pytest tests/
```
The suite verifies SQLite database transactions, shortlist management, upload logging, duplicate detection, Pydantic data schemas, text chunking, and utility helpers.
