from langchain.tools import tool
import yfinance as yf
from functools import lru_cache

@lru_cache(maxsize=32)
def _fetch_stock_price(ticker: str) -> str:
    """Cached internal function to fetch stock prices."""
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        # Determine the current price
        current_price = info.get('currentPrice') or info.get('regularMarketPrice')
        
        if not current_price:
            return f"Could not find current price for ticker '{ticker}'. Ensure the ticker symbol is correct."
        
        name = info.get('shortName', ticker)
        currency = info.get('currency', 'USD')
        day_high = info.get('dayHigh', 'N/A')
        day_low = info.get('dayLow', 'N/A')
        
        return (f"Stock Info for {name} ({ticker}):\n"
                f"Current Price: {current_price} {currency}\n"
                f"Day High: {day_high} {currency}\n"
                f"Day Low: {day_low} {currency}")
    except Exception as e:
        return f"Error fetching stock data for '{ticker}': {str(e)}"

@tool
def get_stock_price(ticker: str) -> str:
    """
    Fetch the current stock price and basic market information for a given ticker symbol.
    Useful when asked about the stock market, current prices of a company, or financial data.
    Args:
        ticker (str): The stock ticker symbol (e.g., 'AAPL' for Apple, 'MSFT' for Microsoft).
    Returns:
        str: Information including current price, day high, and day low.
    """
    return _fetch_stock_price(ticker.upper().strip())
