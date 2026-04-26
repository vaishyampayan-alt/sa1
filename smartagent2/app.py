import streamlit as st
import time
import json
import threading
import pyttsx3
import datetime
from langchain_community.callbacks.streamlit import StreamlitCallbackHandler
from agent import build_agent

# --- Config & Theming ---
st.set_page_config(
    page_title="SmartAgent 2.0",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Define CSS ---
custom_css = """
<style>
/* Import Fonts */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap');

/* Global Variables */
:root {
  --bg-color: #212121;
  --text-color: #ECECEC;
  --sidebar-bg: #171717;
  --user-msg-bg: transparent;
  --assistant-msg-bg: #2F2F2F;
  --border-color: #444;
}

/* Base Styles */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    color: var(--text-color) !important;
}
.stApp {
    background-color: var(--bg-color);
}

/* Force white text for markdown and chat */
.stMarkdown, .stMarkdown p, .stChatMessage {
    color: #FFFFFF !important;
}

/* Sidebar Styling */
[data-testid="stSidebar"] {
    background-color: var(--sidebar-bg) !important;
    border-right: none;
}

/* Minimalist Logo */
.minimal-logo {
    font-family: 'Inter', sans-serif;
    font-size: 1.5rem;
    font-weight: 600;
    color: #ECECEC;
    text-align: left;
    margin-bottom: 1.5rem;
}

/* Native chat message styling overrides */
.stChatMessage {
    background-color: transparent !important;
    border: none !important;
    border-bottom: 1px solid var(--border-color) !important;
    border-radius: 0 !important;
    padding: 1.5rem 0 !important;
}

/* This targets the user message specifically */
.stChatMessage[data-testid="stChatMessage"]:nth-child(odd) {
    background-color: transparent !important;
}

/* This targets the assistant message specifically */
.stChatMessage[data-testid="stChatMessage"]:nth-child(even) {
    background-color: var(--assistant-msg-bg) !important;
}

/* Hide streamlit default user icon */
.stChatMessage [data-testid="stIconMaterial"] {
    display: none;
}

/* Suggestion Buttons */
div.stButton > button {
    border-radius: 8px;
    border: 1px solid var(--border-color);
    background-color: var(--bg-color);
    color: var(--text-color);
    transition: all 0.2s;
    font-size: 0.9rem;
    padding: 0.5rem 1rem;
}
div.stButton > button:hover {
    background-color: var(--assistant-msg-bg);
    border-color: #666;
    color: #fff;
}

/* Timestamp style */
.msg-timestamp {
    font-size: 0.75rem;
    color: #888;
    margin-top: 8px;
}

/* Subtle Spinner */
.rotating-spinner-container {
    padding: 0.5rem 0;
}
.rotating-spinner {
    font-size: 0.9rem;
    color: #888;
}
.rotating-spinner::after {
    content: "Thinking...";
    animation: rotateText 1.5s steps(3, end) infinite;
}
@keyframes rotateText {
    0%   { content: "Thinking."; }
    33%  { content: "Thinking.."; }
    66%  { content: "Thinking..."; }
    100% { content: "Thinking."; }
}

/* Hide header anchor links and top padding */
.block-container {
    padding-top: 2rem !important;
}

/* Remove default dark mode toggle */
[data-testid="stHeader"] {
    display: none;
}
</style>
"""

# Inject CSS
st.markdown(custom_css, unsafe_allow_html=True)


# --- Helper Functions ---
def tts_speak(text):
    """Threaded TTS function to avoid blocking"""
    def run_speech():
        try:
            engine = pyttsx3.init()
            engine.say(text)
            engine.runAndWait()
        except:
            pass
    threading.Thread(target=run_speech, daemon=True).start()

def get_current_time_str():
    return datetime.datetime.now().strftime("%H:%M")

def get_chat_download():
    chat_log = "SmartAgent 2.0 Conversation Log\n" + "="*40 + "\n\n"
    for msg in st.session_state.messages:
        role = "User" if msg["role"] == "user" else "SmartAgent"
        chat_log += f"[{msg['time']}] {role}:\n{msg['content']}\n\n"
    return chat_log


# --- Session State Config ---
if "agent_executor" not in st.session_state:
    try:
        st.session_state.agent_executor = build_agent()
        st.session_state.agent_ready = True
    except Exception as e:
        st.session_state.agent_ready = False
        st.session_state.init_error = str(e)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "tools_used_count" not in st.session_state:
    st.session_state.tools_used_count = 0

if "quick_prompt" not in st.session_state:
    st.session_state.quick_prompt = None

# --- UI Setup ---

# Sidebar
with st.sidebar:
    st.markdown('<div class="minimal-logo">SmartAgent</div>', unsafe_allow_html=True)
    
    st.markdown("### Session Stats")
    st.text(f"Messages: {len(st.session_state.messages)}")
    st.text(f"Tools Invoked: {st.session_state.tools_used_count}")
    
    st.divider()
    
    enable_tts = st.checkbox("🔊 Enable Text-to-Speech")
    
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        if "agent_executor" in st.session_state:
            st.session_state.agent_executor.memory.clear()
        st.rerun()
        
    st.download_button(
        label="💾 Export Chat",
        data=get_chat_download(),
        file_name="chat_export.txt",
        mime="text/plain",
        use_container_width=True
    )


# Main Content Area
# Intentionally left blank for a clean look, removing the glowing headers and tool badges

# Initialization Error Check
if not st.session_state.get("agent_ready", False):
    st.error(f"Failed to initialize Agent: {st.session_state.get('init_error', '')}")
    st.stop()

# Welcome message
if not st.session_state.messages:
    st.markdown("""
    <div style='text-align: center; margin-top: 15vh;'>
        <h1 style='font-size: 2.2rem; font-weight: 500; color: #ECECEC;'>How can I help you today?</h1>
    </div>
    """, unsafe_allow_html=True)

# Render chat history with native Streamlit components
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        st.markdown(f"<div class='msg-timestamp'>{msg['time']}</div>", unsafe_allow_html=True)



# Input Area
user_input = st.chat_input("Chat with SmartAgent 2.0...")

# Use quick prompt if set
if st.session_state.quick_prompt is not None:
    user_input = st.session_state.quick_prompt
    st.session_state.quick_prompt = None

if user_input:
    # 1. Store and display user message
    now = get_current_time_str()
    st.session_state.messages.append({"role": "user", "content": user_input, "time": now})
    with st.chat_message("user"):
        st.markdown(user_input)
        st.markdown(f"<div class='msg-timestamp'>{now}</div>", unsafe_allow_html=True)

    # 2. Process with Agent
    with st.chat_message("assistant"):
        try:
            st.session_state.tools_used_count += 1 
            response = st.session_state.agent_executor.invoke(
                {"input": user_input}
            )
            output_text = response.get("output", "I encountered an error.")
        except Exception as e:
            output_text = f"**Exception Error:** {str(e)}"
        
        # Output final answer
        st.markdown(output_text)
        now_out = get_current_time_str()
        st.markdown(f"<div class='msg-timestamp'>{now_out}</div>", unsafe_allow_html=True)
    
    # 3. TTS if enabled
    if enable_tts:
        tts_speak(output_text)
        
    # 4. Store assistant message
    st.session_state.messages.append({"role": "assistant", "content": output_text, "time": now_out})
    
    st.rerun()
