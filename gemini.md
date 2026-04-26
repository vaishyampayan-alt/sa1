Build a tool-using LLM agent called SmartAgent 2.0 using Python, LangChain, and Groq.

---

TECH STACK:
- Python 3.9+
- langchain, langchain-groq, langchain-community, langchain-core
- streamlit
- python-dotenv
- duckduckgo-search
- requests
- wikipedia-api
- pyttsx3 (text to speech)
- LLM: Groq with model "llama-3.3-70b-versatile", loaded from .env as GROQ_API_KEY

---

PROJECT STRUCTURE:
smartagent2/
├── app.py
├── agent.py
├── memory.py
├── tools/
│   ├── __init__.py
│   ├── search_tool.py
│   ├── file_tool.py
│   ├── calculator.py
│   ├── summarizer.py
│   ├── wikipedia_tool.py
│   ├── weather_tool.py
│   ├── datetime_tool.py
│   └── translator_tool.py
├── .env.example
├── .gitignore
└── requirements.txt

---

AGENT:
- Use create_react_agent with hwchase17/react-chat prompt from LangChain Hub
- Wrap in AgentExecutor with verbose=True, max_iterations=15, handle_parsing_errors=True
- Memory: ConversationBufferWindowMemory with k=15, memory_key="chat_history", return_messages=True
- agent.py must export a single build_agent() function
- app.py imports only from agent.py

---

TOOLS TO BUILD (all using @tool decorator with clear docstrings):

1. web_search(query) 
   - DuckDuckGo top 5 results with title, body, URL
   
2. write_file(input)
   - format: "filename|content", splits on first pipe, writes file
   
3. read_file(filename)
   - reads and returns file content
   
4. calculator(expression)
   - safe eval with whitelist of allowed characters, no builtins
   
5. summarize_text(text)
   - returns trimmed preview for long text, signals summarization intent

6. wikipedia_search(query)
   - searches Wikipedia and returns a clean summary (first 5 sentences)
   - use wikipedia-api library

7. get_current_datetime()
   - returns current date, time, day of week, and timezone
   - no input needed

8. translate_text(input)
   - format: "target_language|text_to_translate"
   - use a free translation API or library (e.g. deep-translator)
   - supports common languages: Spanish, French, German, Hindi, Arabic, Chinese, Japanese

9. get_weather(city)
   - fetches current weather for a city using Open-Meteo API (completely free, no key needed)
   - returns temperature, condition, humidity, wind speed

---

STREAMLIT UI (app.py) - MUST BE BEAUTIFUL AND MODERN:

Design requirements:
- Dark theme throughout
- Color scheme: deep navy background (#0a0f1e), electric blue accents (#00d4ff), 
  purple highlights (#7c3aed), white text
- Font: Use Google Fonts - "Space Grotesk" for headings, "Inter" for body text
  (load via st.markdown with @import)

Layout:
- Sidebar on the left containing:
  * Large SmartAgent 2.0 logo/title with glowing effect
  * Animated status indicator showing "Agent Online" in green
  * List of all available tools with icons and descriptions
  * Conversation stats (message count, tools used counter)
  * A "Clear Conversation" button
  * A "Export Chat" button that downloads the conversation as a .txt file
  * Dark/Light mode toggle

- Main area:
  * Sleek header with animated gradient text
  * Tool badge strip showing all active tools
  * Chat message area with:
    - User messages: right-aligned, blue gradient bubble
    - Assistant messages: left-aligned, dark card with subtle border
    - Timestamps on every message
    - Smooth fade-in animation via CSS
  * Input area at bottom with:
    - Stylish chat input box
    - Quick prompt suggestion buttons above the input:
      "🔍 Search the web", "🧮 Calculate", "📅 What's the date?", 
      "🌤️ Check weather", "📖 Wikipedia", "🌍 Translate"

Features:
- Build agent once with st.session_state to avoid rebuilding
- Show full chat history with st.chat_message
- Show animated spinner with rotating messages while agent thinks:
  ("🤔 Thinking...", "🔍 Searching...", "⚙️ Processing...", "✍️ Writing response...")
- Track which tools were used per session in session_state
- Display agent's response["output"] as assistant message
- Handle exceptions gracefully with styled error cards
- Show "Agent is typing..." indicator
- Welcome screen on first load with animated introduction

---

GITIGNORE must include:
.env
__pycache__/
*.pyc
*.txt
venv/
.streamlit/

---

ENV EXAMPLE:
GROQ_API_KEY=your_groq_api_key_here

---

MAKE SURE:
- All tools use @tool decorator from langchain.tools
- Every tool has a detailed docstring (LangChain uses this to decide when to call it)
- agent.py exports only build_agent()
- app.py imports only from agent.py
- No placeholder or incomplete code — everything must be fully working
- App runs cleanly with: streamlit run app.py
- requirements.txt includes every single library used
- Add inline comments explaining what each section does
- Handle all possible errors gracefully in every tool
- The UI must look stunning — like a professional AI product, not a demo
```

---