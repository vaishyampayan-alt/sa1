import datetime
from langchain.tools import tool

@tool
def get_current_datetime(dummy: str = "") -> str:
    """
    Returns current date, time, day of week, and timezone.
    No input needed. Just pass an empty string.
    """
    try:
        now = datetime.datetime.now().astimezone()
        local_timezone = now.tzinfo
        day_of_week = now.strftime('%A')
        date_str = now.strftime('%Y-%m-%d')
        time_str = now.strftime('%H:%M:%S')
        
        return f"Current Date: {date_str}\nCurrent Time: {time_str}\nDay of Week: {day_of_week}\nTimezone: {local_timezone}"
    except Exception as e:
        return f"Error getting datetime: {str(e)}"
