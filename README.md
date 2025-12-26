# 🚀 CareerConversationAI - Commercial Edition

A state-of-the-art, agentic AI assistant designed to represent **Li Ma** with professional precision and real-world capabilities. This project transcends traditional chatbots by implementing an advanced multi-agent architecture with persistent RAG and a human-in-the-loop feedback system.

---

## 🏗️ System Architecture

The AI is built on a **Modular Agentic Framework** that separates logic into specialized layers:

```mermaid
graph TD
    User((User)) --> WebUI[Premium Personal Web - Glassmorphism UI]
    WebUI --> Backend[FastAPI Backend - main.py]
    Backend --> Brain[The Brain - brain.py]
    
    subgraph "Agentic Reasoning"
        Brain --> Research[Research Phase - RAG + SQL]
        Research --> Draft[Drafting Phase - GPT-4o-mini]
        Draft --> Evaluator[Evaluator Loop - self-correction]
    end
    
    subgraph "Persistence Layer"
        Research --> VectorDB[(Vector DB - ChromaDB)]
        Research --> SQL[(SQL DB - SQLite)]
        VectorDB --- Docs[me/ Folder - PDF/TXT]
    end
    
    subgraph "Real-World Interaction"
        Brain --> Tools[Commercial Tools - tools.py]
        Tools --> Push[Pushover Notifications]
    end
```

### Core Components:
- **Research Agent**: Cross-references user queries against a **Vector Knowledge Base** (for static CV info) and a **SQL Database** (for dynamic, human-provided answers).
- **Evaluator Agent**: A dedicated quality control agent that reviews every response before it reaches the end-user. If the confidence is low, it triggers a human alert.
- **Human-in-the-Loop Loop**: When the AI encounters an unknown scenario, it messages Li Ma's phone via **Pushover**, records the question in **SQL**, and learns from the provided answer.

---

## 🔥 Features

- **Personalized RAG**: Automatic indexing of any `.pdf` or `.txt` dropped into the `me/` directory.
- **Commercial Toolset**: Fully functional mock tools for professional lead collection and real-time notifications.
- **SQL Memory**: Persistent storage of specialized Q&A to build a custom expertise library over time.
- **Premium UI**: Modern Glassmorphism design built with Tailwind CSS and responsive micro-animations.

---

## 🛠️ Getting Started

### 1. Prerequisites
- Python 3.9+
- OpenAI API Key
- Pushover Account (for notifications)

### 2. Installation
```powershell
pip install -r requirements.txt
```

### 3. Usage
1.  Add your career files to the `me/` folder.
2.  Configure your `.env` file with API keys.
3.  Launch the app:
    ```powershell
    python main.py
    ```
4.  Open `http://localhost:8000` to start interacting.

---

## 📋 Maintenance Workflow
For detailed operational steps, management of the SQL database, and answering pending questions, please refer to the [Maintenance Workflow](/.agent/workflows/career_ai.md).
