from langchain.tools import tool
from duckduckgo_search import DDGS

@tool
def web_search(query: str) -> str:
    """
    Search the web using DuckDuckGo.
    Returns the top 5 results containing the title, body, and URL.
    Input should be a search query string.
    """
    try:
        ddgs = DDGS()
        results = ddgs.text(query, max_results=5)
        if not results:
            return "No results found."
        
        output = []
        for i, res in enumerate(results, 1):
            title = res.get('title', 'No Title')
            body = res.get('body', 'No Body')
            url = res.get('href', 'No URL')
            output.append(f"{i}. {title}\nSummary: {body}\nLink: {url}\n")
            
        return "\n".join(output)
    except Exception as e:
        return f"Error performing web search: {str(e)}"
