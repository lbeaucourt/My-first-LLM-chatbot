# 🤖 Build Your First AI Document Chatbot with CrewAI & Ollama

> A beginner-friendly quickstart for building a local LLM agent that reads PDF documents and answers questions about them.

---

## 📖 What is this project?

This repository is a hands-on introduction to **LLM agents** — perfect for students, beginners, or anyone curious about how AI can understand and reason over documents.

You'll build a **conversational chatbot** that can:
- 📄 Ingest a PDF document of your choice
- 💬 Answer natural language questions about its content
- 🏠 Run **entirely on your local machine** (no API key required!) using [Ollama](https://ollama.com/), or connect to an external provider like **Gemini** if you prefer

The interface is a clean, minimal **Streamlit web app** — no frontend experience needed.

---

## 🧰 Tech Stack at a Glance

| Component | Role |
|---|---|
| [CrewAI](https://www.crewai.com/) | Agent orchestration framework |
| [Ollama](https://ollama.com/) | Local LLM server |
| [LangChain](https://www.langchain.com/) + FAISS | Document ingestion & vector search |
| [Streamlit](https://streamlit.io/) | Chat user interface |
| [uv](https://github.com/astral-sh/uv) | Fast Python package manager |

---

## ⚡ Quickstart

### Prerequisites

Before you begin, make sure you have the following installed:

**1. Ollama — your local AI server**

Download and install Ollama from [https://ollama.com/](https://ollama.com/), then pull the required models by running:

```bash
# Choose one of the following LLMs:
ollama pull llama3.2
# or
ollama pull deepseek-r1

# Pull the embedding model (required for PDF understanding):
ollama pull paraphrase-multilingual
```

**2. uv — the Python package manager**

```bash
pip install uv
```

### Installation & Launch

```bash
# 1. Clone this repository
git clone <your-repo-url>
cd <your-repo-folder>

# 2. Run the app (dependencies are installed automatically)
uv run streamlit run main.py
```

That's it! Open your browser, upload a PDF, and start chatting. 🎉

---

## 🔌 LLM Provider Options

By default, the project is configured to use a **local Ollama model** (recommended for privacy and offline use). You can also switch to an **external provider**:

| Provider | Notes |
|---|---|
| **Ollama (local)** ✅ Default | Free, private, runs on your machine |
| **Gemini** | Requires a Google API key |
| **Other providers** | Can be adapted via CrewAI's configuration |

---

## 🗂️ Project Structure

```
.
├── main.py                        # Streamlit app entry point
└── src/
    ├── crew.py                    # Full CrewAI crew definition
    ├── config/
    │   ├── agents.yaml            # Agent roles and behaviors
    │   └── generation_tasks.yaml  # Task definitions
```

### How it works under the hood

1. **Agent** — Defined in `agents.yaml`, the agent is given a role, a goal, and a backstory that shapes how it responds.
2. **Task** — Defined in `generation_tasks.yaml`, the task instructs the agent on what to do with your question and the document.
3. **Document pipeline** — When you upload a PDF, it is split into chunks, embedded using the `paraphrase-multilingual` Ollama model, and stored in a **FAISS vector index** in memory. When you ask a question, the most relevant chunks are retrieved and passed to the agent as context.

> 💡 The vector store is **in-memory only** — it resets when the app is restarted. This keeps the setup simple and dependency-free.

---

## 💡 Tips for Beginners

- **Not sure what a LLM agent is?** Think of it as an AI with a specific job description. CrewAI lets you define that job in plain text — no complex code required.
- **Ollama not responding?** Make sure the Ollama server is running in the background (`ollama serve`).
- **Want better answers?** Try uploading shorter, well-structured PDFs to start with. The model works best on focused documents.

---

## 📚 Learn More

- [CrewAI Documentation](https://docs.crewai.com/)
- [Ollama Model Library](https://ollama.com/library)
- [LangChain FAISS Integration](https://python.langchain.com/docs/integrations/vectorstores/faiss/)
- [Streamlit Docs](https://docs.streamlit.io/)
