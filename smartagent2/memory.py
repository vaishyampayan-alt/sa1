from langchain_classic.memory import ConversationBufferWindowMemory

def get_memory():
    """
    Returns a configured memory object.
    Memory: ConversationBufferWindowMemory with k=15, memory_key="chat_history", return_messages=True
    """
    return ConversationBufferWindowMemory(
        k=15, 
        memory_key="chat_history", 
        return_messages=True
    )
