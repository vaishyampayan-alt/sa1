import re
from langchain.tools import tool

@tool
def calculator(expression: str) -> str:
    """
    Evaluates a mathematical expression safely.
    Input should be a math expression like '2 + 2' or '5 * (10 / 2)'.
    """
    try:
        # Whitelist allowed characters: digits, operators, space, parens, decimal point
        if not re.match(r'^[\d\s\+\-\*\/\(\)\.]+$', expression):
            return "Error: Invalid characters in expression. Only numbers and basic operators (+, -, *, /, (), .) are allowed."
        
        # Safely evaluate without builtins
        # pylint: disable=eval-used
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except ZeroDivisionError:
        return "Error: Division by zero."
    except Exception as e:
        return f"Error evaluating expression: {str(e)}"
