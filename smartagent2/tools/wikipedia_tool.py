import wikipediaapi
from langchain.tools import tool

@tool
def wikipedia_search(query: str) -> str:
    """
    Searches Wikipedia and returns a clean summary (first 5 sentences).
    Input should be a search query string.
    """
    try:
        wiki = wikipediaapi.Wikipedia('SmartAgent/1.0', 'en')
        page = wiki.page(query)
        
        if not page.exists():
            return f"Error: No Wikipedia page found for '{query}'."
            
        sentences = page.summary.split('.')
        summary = '.'.join(sentences[:5]).strip() + '.'
        
        return summary
    except Exception as e:
        return f"Error searching Wikipedia: {str(e)}"
