from langchain.tools import tool
from duckduckgo_search import DDGS
from functools import lru_cache

@lru_cache(maxsize=32)
def _fetch_news(query: str) -> str:
    """Cached internal function to fetch news."""
    try:
        results = DDGS().news(keywords=query, max_results=5)
        if not results:
            return f"No news found for '{query}'."
        
        output = [f"Top News for '{query}':"]
        for i, res in enumerate(results):
            title = res.get('title', 'No Title')
            body = res.get('body', 'No Description')
            url = res.get('url', 'No URL')
            source = res.get('source', 'Unknown Source')
            output.append(f"{i+1}. [{source}] {title}\n   {body}\n   URL: {url}")
            
        return "\n\n".join(output)
    except Exception as e:
        return f"Error fetching news: {str(e)}"

@tool
def get_news(query: str) -> str:
    """
    Search for the latest news headlines and articles based on a query.
    Useful for answering questions about current events, recent developments, or trending topics.
    Args:
        query (str): The topic to search news for (e.g., 'Artificial Intelligence', 'Apple').
    Returns:
        str: A formatted list of top 5 news articles with source, title, snippet, and URL.
    """
    return _fetch_news(query)
