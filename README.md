<div align="center">

# TalentSync AI

**AI Resume Analyzer, ATS Matcher & Conversational RAG Recruiter Suite**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Gemini 2.5 Flash](https://img.shields.io/badge/Gemini-2.5%20Flash-6C4BF4?style=flat-square&logo=google&logoColor=white)](https://ai.google.dev/)
[![ChromaDB](https://img.shields.io/badge/Vector%20DB-ChromaDB-4F46E5?style=flat-square)](https://www.trychroma.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)

*Ingest resumes, search candidates semantically, evaluate ATS fit against job descriptions, and chat with candidate profiles in one unified workspace.*

</div>

---

## Overview

**TalentSync AI** combines a **hybrid storage architecture** (SQLite for structured candidate metadata + ChromaDB for 3072-dimensional Gemini embeddings) with **Google Gemini 2.5 Flash** to streamline technical recruiting.

![Streamlit Application Dashboard](assets/streamlit_dashboard.png)

---

## Key Features

| Area | Capabilities |
| :--- | :--- |
| **Workspace UI** | Dark navy-purple collapsible/resizable sidebar (`#1C1B3B`), light workspace (`#F7F8FC`), unified top bar with contextual breadcrumbs, interactive **Alerts** popover, and **Profile** menu |
| **Resume Ingestion** | 4-step workflow (*Upload → Extract → Vector Index → Search*), drag-and-drop PDF/DOCX support (up to 15 MB), duplicate detection, and ingestion audit logs |
| **Conversational RAG** | Context-aware AI chatbot combining ChromaDB semantic chunks with SQLite candidate profiles, suggested prompt chips, and session history |
| **ATS & JD Matching** | Upload JD PDF/DOCX or paste text to score candidates, extract match percentages, identify strengths & missing skills, and generate recommendations |
| **Candidate Management** | Multi-faceted search & filtering, side-by-side comparison (2–4 candidates), shortlisting, raw resume viewer, and CSV export |
| **Analytics & Settings** | Interactive Plotly charts (skills demand, experience distribution, score scatter, JD fit breakdown), masked API key setup, and DB diagnostics |

---

## Architecture

![RAG System Architecture](assets/rag_architecture.png)

```mermaid
flowchart LR
    A["PDF / DOCX Resumes"] --> B["PyPDF & docx2txt"]
    B --> C["Gemini 2.5 Flash Parser"]
    C --> D[("SQLite\nmetadata.db")]
    B --> E["Gemini Embedding 2"]
    E --> F[("ChromaDB\nresume_rag")]
    D & F --> G["Hybrid RAG Retriever\n+ ATS Ranker"]
    G --> H["TalentSync AI\nStreamlit Suite"]
```

---

## Navigation Modules

1. **Dashboard** — KPI summary cards, experience & skill distribution charts, recent additions, and quick links.
2. **Upload Resumes** — Drag-and-drop ingestion, duplicate handling, per-file status, and upload logs.
3. **Resume Library** — Cards Grid / Detailed Inspector, skill pills, raw text preview, shortlisting, and CSV export.
4. **AI Resume Chatbot** — Conversational RAG assistant with suggested queries and session memory.
5. **Candidate Search** — Filter by keywords, skills, experience range, resume score, education, and JD match.
6. **ATS Resume Ranking** — Graded leaderboard (`A+` to `D`) separating verified facts from AI assessments.
7. **Job Description Matching** — JD upload/paste evaluation with strengths, gaps, and hiring recommendations.
8. **Candidate Comparison** — Side-by-side benchmarking matrix and comparative Plotly charts.
9. **Analytics** — Real-time pipeline health, top skills frequency, and score distributions.
10. **Settings** — Masked Gemini API key configuration, storage diagnostics, and confirmed database reset tools.

---

## Project Structure

```text
chatbot/
├── .gitignore
├── README.md
├── assets/
│   ├── rag_architecture.png
│   └── streamlit_dashboard.png
└── resume-rag/
    ├── .env.example                 # Environment variable template
    ├── .streamlit/config.toml       # Streamlit light theme configuration
    ├── app.py                       # Main entrypoint & sidebar router
    ├── requirements.txt             # Dependencies (incl. Windows msvc-runtime)
    ├── components/
    │   ├── cards.py                 # KPI cards, candidate cards, Lucide SVGs
    │   └── header.py                # Top workspace bar, breadcrumbs, Alerts & Profile
    ├── database/
    │   └── db_manager.py            # SQLite manager (candidates, shortlists, logs)
    ├── rag/
    │   ├── embeddings.py            # Gemini Embedding 2 wrapper
    │   ├── parser.py                # PDF/DOCX extraction & structured parser
    │   ├── ranker.py                # ATS job description matching
    │   ├── retriever.py             # Hybrid ChromaDB + SQLite RAG chain
    │   └── vectorstore.py           # ChromaDB indexing & Windows DLL setup
    ├── styles/
    │   └── theme.py                 # Centralized CSS tokens & layout rules
    ├── utils/
    │   └── helpers.py               # Validation, sanitization, CSV export
    ├── views/                       # 10 modular Streamlit page views
    └── tests/                       # Automated pytest + AppTest suite (19 tests)
```

---

## Quick Start

### Prerequisites

- **Python 3.10+** (3.11 recommended)
- **Google Gemini API Key** from [Google AI Studio](https://aistudio.google.com/)

### 1. Clone & Create Virtual Environment

```powershell
git clone https://github.com/Naveen2424k/chatbot.git
cd chatbot/resume-rag

# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Key

Copy `.env.example` to `.env` inside `resume-rag/`:

```env
GOOGLE_API_KEY=your_actual_gemini_api_key_here
```

*(Or enter your key directly inside the app under **Settings**.)*

### 4. Run the App

```bash
streamlit run app.py
```

Open **[http://localhost:8501](http://localhost:8501)** in your browser.

---

## Testing

Run the automated unit, database, and UI regression suite:

```bash
cd resume-rag
pytest tests/ -v
```
