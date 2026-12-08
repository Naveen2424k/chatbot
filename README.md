# TalentSync AI • AI Resume Analyzer & RAG Recruiter Suite

An enterprise-grade, production-ready recruiter suite, AI resume analyzer, and conversational RAG (Retrieval-Augmented Generation) chatbot. Built using **Streamlit**, **LangChain**, **SQLite**, **ChromaDB**, **Plotly**, and **Google Gemini 2.5 Flash / Gemini Embedding 2**.

---

## 🖥️ Application UI Preview

![Streamlit Application Dashboard](assets/streamlit_dashboard.png)

---

## ✨ Key UI/UX & Platform Highlights

- **Modern Enterprise SaaS Design System**: Crisp `#F7F8FC` light workspace, `#FFFFFF` cards with `#E2E8F0` borders, `#6C4BF4` primary indigo-purple accents, and `Inter` / `Plus Jakarta Sans` typography configured via [`.streamlit/config.toml`](resume-rag/.streamlit/config.toml) and [`styles/theme.py`](resume-rag/styles/theme.py).
- **Dark Navy-Purple Sidebar (`#1C1B3B`)**: Resizable and collapsible navigation rail with Lucide SVG icons, live Gemini LLM connection status, **Settings** pinned at the bottom, and a compact 2-column **Indexed / Shortlisted** stats footer.
- **Unified Top Workspace Bar**: Contextual `Section / Page` breadcrumbs, an interactive **Alerts** popover (showing LLM status, active JD status, and recent ingestion logs), and an interactive **Recruiter Profile** popover (editable display name, candidate counts, and quick navigation).
- **4-Step Resume Ingestion Workflow**: Visual pipeline (*Upload & Ingest → Extract & Structure → Vector Indexing → AI-Powered Search*), drag-and-drop PDF/DOCX uploader, file validation, duplicate detection, and ingestion audit logs.

---

## 🏗️ System Architecture & Workflow

The system implements a **hybrid storage architecture**: relational metadata, shortlists, and upload logs are tracked in SQLite (`database/metadata.db`), while dense document vector embeddings are indexed in ChromaDB (`chroma_db/`). This allows recruiters to perform exact relational filtering and deep semantic search simultaneously.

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

1. **Dashboard**: Real-time KPI cards (Total Candidates, Average Resume Score, Average JD Match, Shortlisted), experience distribution and top skills Plotly charts, recent candidate additions, and quick navigation.
2. **Upload Resumes**: 4-step workflow cards, drag-and-drop PDF/DOCX upload, file size/type validation (max 15MB), duplicate candidate handling, per-file progress status, and recent ingestion logs.
3. **Resume Library**: Searchable candidate profiles in Cards Grid or Detailed Inspector mode, extracted skill pills, raw resume text viewer, one-click shortlisting, deletion, and CSV export.
4. **AI Resume Chatbot**: Conversational RAG assistant with suggested query chips, persistent session memory, ChromaDB + SQLite hybrid retrieval, and clear conversation controls.
5. **Candidate Search**: Multi-faceted filter system by keyword, dynamic technical skills multiselect, years of experience range slider, minimum resume score, education keyword, and JD match %.
6. **ATS Resume Ranking**: Ranked candidate leaderboard with letter grades (`Grade A+` to `Grade D`), verified facts vs. AI assessment breakdown, and shortlisting.
7. **Job Description Matching**: Match candidates against uploaded JD PDF/DOCX files or pasted text, extracting match percentages, ATS fit scores, matching strengths, qualification gaps, and recommendations.
8. **Candidate Comparison**: Side-by-side benchmarking matrix comparing 2 to 4 candidates with comparative Plotly charts and attribute cards.
9. **Analytics**: Plotly-powered visual analytics including top 10 skills frequency, experience vs. score scatter plot, JD recommendation donut chart, and score distribution.
10. **Settings**: Masked Gemini API key configuration, SQLite/ChromaDB/uploads diagnostics, privacy & security assurances, and confirmed database reset controls.

---

## 📁 Project Structure

```text
chatbot/
├── .gitignore
├── README.md
├── assets/
│   ├── rag_architecture.png
│   └── streamlit_dashboard.png
└── resume-rag/
    ├── .env.example             # Environment variable template
    ├── .streamlit/
    │   └── config.toml          # Streamlit light theme & primary color config
    ├── app.py                   # Main Streamlit entrypoint & sidebar router
    ├── requirements.txt         # Python dependencies (incl. Windows msvc-runtime)
    ├── components/
    │   ├── cards.py             # KPI cards, candidate cards, Lucide SVGs, empty states
    │   └── header.py            # Top workspace bar, breadcrumbs, Alerts & Profile popovers
    ├── database/
    │   └── db_manager.py        # SQLite manager (candidates, shortlists, upload_logs)
    ├── rag/
    │   ├── embeddings.py        # Gemini Embedding 2 model wrapper
    │   ├── parser.py            # PDF/DOCX extraction & Gemini structured parser
    │   ├── ranker.py            # ATS job description matching module
    │   ├── retriever.py         # Hybrid ChromaDB + SQLite RAG retriever
    │   └── vectorstore.py       # ChromaDB vector indexing & Windows DLL setup
    ├── styles/
    │   └── theme.py             # Centralized CSS design system & layout tokens
    ├── utils/
    │   └── helpers.py           # Validation, filename sanitization, CSV export, HTML helper
    ├── views/                   # Modular page views (10 views)
    └── tests/                   # Automated pytest + Streamlit AppTest suite (19 tests)
```

---

## 🛠️ Technology Stack

| Component           | Technology           | Description                                                        |
| :------------------ | :------------------- | :----------------------------------------------------------------- |
| **Frontend UI**     | `Streamlit`          | Enterprise SaaS layout, interactive popovers, custom CSS theme     |
| **Visualizations**  | `Plotly Express`     | Interactive distribution, frequency, scatter, and donut charts     |
| **Orchestration**   | `LangChain`          | RAG retrieval chain, memory management, and parser schemas         |
| **LLM Model**       | `Gemini 2.5 Flash`   | Structured metadata parsing, ATS evaluation, and chatbot responses |
| **Embedding Model** | `Gemini Embedding 2` | Dense vector generation for semantic resume chunk search           |
| **Vector Database** | `ChromaDB`           | Vector store for chunk indexing and cosine-similarity searches     |
| **Relational DB**   | `SQLite`             | Persistent storage for candidate profiles, shortlists, and logs    |
| **Testing**         | `pytest`             | Unit, database, and Streamlit `AppTest` UI regression suite        |

---

## 🚀 Installation & Local Execution

### Pre-requisites

- **Python 3.10+** (Python 3.11 recommended)
- **Google Gemini API Key** (Obtain from [Google AI Studio](https://aistudio.google.com/))

### 1. Setup Environment

Clone the repository and navigate to the project directory:

```bash
git clone https://github.com/Naveen2424k/chatbot.git
cd chatbot/resume-rag
```

Create and activate a virtual environment:

```powershell
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1
```

```bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Credentials

Copy `.env.example` to `.env` in `resume-rag/` and add your key:

```env
GOOGLE_API_KEY=your_actual_gemini_api_key_here
```

_(Alternatively, enter your API key directly in the application's **Settings** view.)_

### 4. Run the Application

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`.

---

## 🧪 Automated Testing

Execute the full test suite (unit, database, and UI `AppTest` navigation tests) using `pytest`:

```bash
cd resume-rag
pytest tests/ -v
```
