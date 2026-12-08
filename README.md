# TalentSync AI

TalentSync AI is a Streamlit app for organizing resumes, searching candidate profiles, and comparing candidates against job descriptions. Its retrieval-augmented generation (RAG) chatbot uses indexed resume content to answer questions about candidates.

![TalentSync AI dashboard](assets/streamlit_dashboard.png)

## Features

- Upload PDF and DOCX resumes up to 15 MB per file, with duplicate detection and upload logs.
- Search candidate profiles by keyword, skill, experience, and other filters, or ask questions in the AI Resume Chatbot.
- Paste a job description or upload a PDF or DOCX to review candidate match scores, strengths, and skill gaps.
- Shortlist candidates, compare profiles side by side, export CSV data, and view analytics.

## Quick start

You’ll need Python 3.11 and a Gemini API key.

From the repository root, follow the commands for your platform.

**Windows (PowerShell)**

```powershell
cd resume-rag
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

**macOS or Linux**

```bash
cd resume-rag
python3 -m venv venv
./venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
```

If you already have a `.env` file, keep it and skip the copy command. Open `resume-rag/.env` and set `GOOGLE_API_KEY` to your Gemini API key. You can also enter the key in the app’s **Settings** after launch.

From `resume-rag/`, start the app with the command for your platform.

| Platform | Command |
| --- | --- |
| Windows | `.\venv\Scripts\python.exe -m streamlit run app.py` |
| macOS or Linux | `./venv/bin/python -m streamlit run app.py` |

Open [localhost:8501](http://localhost:8501), choose **Upload Resumes**, and add a sample resume. Once indexing finishes, open **Resume Library** to inspect the extracted profile or **AI Resume Chatbot** to ask about it.

## How it works

The app extracts text from resumes, uses Gemini 2.5 Flash to generate structured candidate profiles, and saves those profiles in SQLite. Gemini Embedding 2 generates vectors for resume text chunks, which are indexed in ChromaDB. The chatbot retrieves relevant chunks and candidate metadata before Gemini generates a response. Resume content is sent to the Gemini API for processing.

![Resume processing and retrieval architecture](assets/rag_architecture.png)

## Project layout

| Path | Purpose |
| --- | --- |
| `resume-rag/app.py` | Streamlit entry point and navigation |
| `resume-rag/views/` | Dashboard, upload, search, chat, matching, and other pages |
| `resume-rag/rag/` | Document parsing, embeddings, retrieval, and ranking |
| `resume-rag/database/` | SQLite storage for candidate records and upload logs |
| `resume-rag/tests/` | Unit and Streamlit UI tests |

## Tests

From `resume-rag/`, run the suite with the virtual environment’s Python.

| Platform | Command |
| --- | --- |
| Windows | `.\venv\Scripts\python.exe -m pytest tests/ -v` |
| macOS or Linux | `./venv/bin/python -m pytest tests/ -v` |
