from langchain.tools import tool

@tool
def summarize_text(text: str) -> str:
    """
    Summarizes long text by returning a trimmed preview.
    It signals summarization intent.
    Input should be the text to summarize.
    """
    try:
        if len(text) > 500:
            return f"{text[:500]}...\n[Text was truncated for summarization preview.]"
        return text
    except Exception as e:
        return f"Error summarizing text: {str(e)}"
