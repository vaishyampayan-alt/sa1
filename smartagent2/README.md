# 🤖 SmartAgent 2.0

An intelligent, tool-augmented AI assistant built with **LangChain**, **Groq (LLaMA 3.3 70B)**, and **Streamlit**. SmartAgent 2.0 combines the reasoning capabilities of a large language model with a suite of practical tools — from web search and weather lookups to stock prices and language translation — all wrapped in a sleek, dark-themed chat interface.

---

## ✨ Features

- **Conversational AI** — Natural, multi-turn conversations powered by Groq's LLaMA 3.3 70B model with ReAct-style reasoning.
- **11 Built-in Tools** — Extensible tool system covering search, files, math, news, stocks, weather, translation, and more.
- **Memory** — Sliding-window conversation memory (last 15 exchanges) for context-aware responses.
- **Text-to-Speech** — Optional TTS toggle to hear assistant responses read aloud.
- **Chat Export** — Download your entire conversation history as a `.txt` file.
- **Modern UI** — Minimalist, dark-mode interface inspired by ChatGPT, built with custom CSS on Streamlit.

---

## 🛠️ Built-in Tools

| Tool | Description |
|---|---|
| **Web Search** | Search the web using DuckDuckGo |
| **Wikipedia Search** | Look up topics on Wikipedia |
| **Calculator** | Evaluate mathematical expressions |
| **Summarizer** | Summarize long blocks of text |
| **Translator** | Translate text between languages (via Deep Translator) |
| **Weather** | Get current weather for any city |
| **News** | Fetch the latest news headlines |
| **Stock Price** | Look up real-time stock prices (via yfinance) |
| **Read File** | Read contents of a local file |
| **Write File** | Write content to a local file |
| **Date & Time** | Get the current date and time |

---

## 📁 Project Structure

```
smartagent2/
├── app.py                  # Streamlit frontend & chat UI
├── agent.py                # LangChain ReAct agent setup
├── memory.py               # Conversation memory configuration
├── requirements.txt        # Python dependencies
├── .env                    # API keys (not committed)
├── .env.example            # Template for environment variables
├── .gitignore              # Git ignore rules
└── tools/                  # Tool modules
    ├── __init__.py          # Tool exports
    ├── search_tool.py       # DuckDuckGo web search
    ├── wikipedia_tool.py    # Wikipedia lookup
    ├── calculator.py        # Math expression evaluator
    ├── summarizer.py        # Text summarization
    ├── translator_tool.py   # Language translation
    ├── weather_tool.py      # Weather information
    ├── news_tool.py         # News headlines
    ├── stock_tool.py        # Stock price lookup
    ├── file_tool.py         # File read/write operations
    └── datetime_tool.py     # Current date & time
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.9+**
- A free **Groq API key** — get one at [console.groq.com](https://console.groq.com)

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/smartagent2.git
   cd smartagent2
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**

   Copy the example file and add your Groq API key:

   ```bash
   cp .env.example .env
   ```

   Then edit `.env`:

   ```
   GROQ_API_KEY=your_actual_groq_api_key
   ```

5. **Run the application**

   ```bash
   streamlit run app.py
   ```

   The app will open in your browser at `http://localhost:8501`.

---

## ⚙️ Architecture

```
User Input
    │
    ▼
┌──────────────────┐
│   Streamlit UI   │  ← app.py (chat interface, TTS, export)
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│   AgentExecutor  │  ← agent.py (ReAct agent with memory)
│   (LangChain)    │
└────────┬─────────┘
         │
    ┌────┴────┐
    ▼         ▼
┌───────┐ ┌───────┐
│  LLM  │ │ Tools │  ← Groq LLaMA 3.3 70B + 11 tool modules
└───────┘ └───────┘
```

The agent follows the **ReAct** (Reason + Act) paradigm:

1. The LLM receives the user's input along with conversation history.
2. It decides whether a tool is needed and which one to invoke.
3. Tool results are fed back as observations for further reasoning.
4. The cycle repeats until the agent produces a final answer.

---

## 🔧 Configuration

| Setting | Location | Default |
|---|---|---|
| LLM Temperature | `agent.py` | `0.3` |
| LLM Model | `agent.py` | `llama-3.3-70b-versatile` |
| Max Agent Iterations | `agent.py` | `15` |
| Memory Window Size | `memory.py` | `15` exchanges |
| Groq API Key | `.env` | — |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-tool`)
3. Commit your changes (`git commit -m "Add new tool"`)
4. Push to the branch (`git push origin feature/new-tool`)
5. Open a Pull Request

### Adding a New Tool

1. Create a new file in the `tools/` directory (e.g., `my_tool.py`).
2. Define your tool function using the `@tool` decorator from LangChain.
3. Export it in `tools/__init__.py`.
4. Register it in the `tools` list inside `agent.py`.

---

## 📄 License

This project is open-source. Feel free to use, modify, and distribute it.

---

<p align="center">
  Built with ❤️ using LangChain, Groq, and Streamlit
</p>
