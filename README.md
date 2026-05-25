# Cogniscan: The Multi-Tool AI Researcher

Cogniscan is an intelligent AI researcher built with LangChain and Streamlit. It doesn't just guess answers; it actively hunts for them using a suite of external tools.

## 🚀 Features
- **Live Web Search**: Uses DuckDuckGo to find the latest information.
- **Web Scraper**: Extracts content from websites for deeper analysis.
- **Calculator**: Performs complex mathematical operations accurately.
- **Database Engine**: Queries local datasets using DuckDB.
- **Wikipedia Integration**: Accesses structured knowledge instantly.

## 🛠️ Tech Stack
- **Framework**: LangChain
- **UI**: Streamlit
- **LLM**: Groq (Llama-3/Mixtral) for high-speed inference
- **Data**: DuckDB, BeautifulSoup4

## 📂 Project Structure
```
/cogniscan
├── app.py              # Streamlit interface
├── core/
│   ├── agent.py        # Main agent logic
│   ├── tools.py        # Custom tool definitions
│   └── utils.py        # Helper functions
├── data/               # Local database/storage
├── requirements.txt
└── README.md
```

## 🚦 Getting Started
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`.
3. Set up your `.env` file with a `GROQ_API_KEY`.
4. Run the app: `streamlit run app.py`.
