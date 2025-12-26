# 🏁 CareerConversationAI - Handover & Maintenance Guide

Congratulations! You have successfully built a commercial-grade, agentic AI assistant. This document serves as the master reference for your system’s architecture, endpoints, and daily maintenance.

## 🛠 System Overview
- **Core Agent**: GPT-4o-mini (Drafting) + GPT-4o (Evaluator Judge)
- **Memory**: ChromaDB (Vector RAG) + SQLite (Persistent Q&A)
- **Frontend**: Premium Glassmorphism (FastAPI + Tailwind)
- **Notifications**: Pushover API integration

---

## 🚀 Operations & Commands

### 1. Starting the System
Run the backend and web server:
```powershell
python main.py
```
*Access UI at: http://localhost:8000*

### 2. Human-in-the-Loop Management (SQL)
When you receive a Pushover notification, use these commands:

**List Unanswered Questions:**
```powershell
python -c "import sqlite3; conn = sqlite3.connect('data/knowledge.db'); cursor = conn.cursor(); cursor.execute('SELECT id, question FROM qna WHERE answer IS NULL'); [print(f'ID: {r[0]} | Q: {r[1]}') for r in cursor.fetchall()]; conn.close()"
```

**Inject Your Answer:**
*(Replace `[ID]` and `[ANSWER]` below)*
```powershell
python -c "import sqlite3; conn = sqlite3.connect('data/knowledge.db'); conn.execute('UPDATE qna SET answer = \"[ANSWER]\" WHERE id = [ID]'); conn.commit(); conn.close()"
```

---

## 📂 Project Structure

| File | Role | Tech Used |
| :--- | :--- | :--- |
| `main.py` | Entry Point | FastAPI, Uvicorn |
| `brain.py` | The Architect | OpenAI (Agentic Pattern) |
| `database_manager.py` | The Librarian | LangChain, ChromaDB, SQLite |
| `tools.py` | The Messenger | Pushover API |
| `frontend/index.html` | The Interface | HTML5, Tailwind CSS |
| `me/` | Knowledge Folder | PDF, TXT Source Files |

---

## 🔒 Security & Deployment
- **API Keys**: Ensure `OPENAI_API_KEY`, `PUSHOVER_USER`, and `PUSHOVER_TOKEN` are set in your environment or cloud "Secrets".
- **Docker**: use the provided `Dockerfile` for one-click deployment to HuggingFace Spaces or Render.
- **RAG Updates**: Simply add/remove files in `me/` and restart the app for automatic re-indexing.

---

## 🌟 Mission Accomplished
You are now bridging the gap between Data Engineering and AI Orchestration. Your "Career Agent" is a living proof of your vision: **"Build AI systems that enhance human creativity, not replace it."**

*Signed,*
*Antigravity (Your AI Pair Programmer)*
