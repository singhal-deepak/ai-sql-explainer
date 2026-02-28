# 🧠 AI SQL Explainer (Local LLM)

A lightweight local AI tool that explains SQL queries and provides performance insights.

## 🚀 Features

- Write SQL directly in browser
- Upload `.sql` file
- Structured explanation output
- Performance considerations
- Index suggestions
- Runs fully locally using Ollama

## 🛠 Tech Stack

- Python
- Streamlit
- Ollama
- Gemma 2B (local model)

## 📦 Setup

1. Install Ollama and pull model:

   ollama pull gemma:2b

2. Install dependencies:

   pip install -r requirements.txt

3. Run app:

   streamlit run app.py

## 💡 Memory Usage

- Uses 2B parameter model
- ~3–5GB RAM
- CPU-only
- No embeddings or vector DB

## 📄 License

MIT