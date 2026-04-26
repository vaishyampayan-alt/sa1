import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_classic.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate

from memory import get_memory
from tools import (
    web_search,
    write_file,
    read_file,
    calculator,
    summarize_text,
    wikipedia_search,
    get_current_datetime,
    translate_text,
    get_weather,
    get_news,
    get_stock_price
)

# Load environment variables
load_dotenv()

def build_agent():
    """
    Builds and returns the SmartAgent 2.0.
    """
    # 1. Setup LLM
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key or api_key == "your_groq_api_key_here":
        raise ValueError("GROQ_API_KEY is missing or invalid. Please check your .env file.")

    llm = ChatGroq(
        temperature=0.3, # low temperature for reasoning
        model_name="llama-3.3-70b-versatile",
        api_key=api_key
    )

    # 2. Setup tools
    tools = [
        web_search,
        write_file,
        read_file,
        calculator,
        summarize_text,
        wikipedia_search,
        get_current_datetime,
        translate_text,
        get_weather,
        get_news,
        get_stock_price
    ]

    # 3. Setup React prompt manually to bypass hub import issues
    template = '''Assistant is designed to be able to assist with a wide range of tasks.

TOOLS:
------

Assistant has access to the following tools:

{tools}

To use a tool, please use the following format:

```
Thought: Do I need to use a tool? Yes
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
```

When you have a response to say to the Human, or if you do not need to use a tool, you MUST use the format:

```
Thought: Do I need to use a tool? No
Final Answer: [your response here]
```

Begin!

Previous conversation history:
{chat_history}

New input: {input}
{agent_scratchpad}'''
    prompt = PromptTemplate.from_template(template)

    # 4. Create the agent
    agent = create_react_agent(llm, tools, prompt)

    # 5. Create the AgentExecutor
    memory = get_memory()
    agent_executor = AgentExecutor(
        agent=agent, 
        tools=tools, 
        memory=memory, 
        verbose=True, 
        max_iterations=15, 
        handle_parsing_errors=True
    )

    return agent_executor
