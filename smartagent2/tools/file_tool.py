import os
from langchain.tools import tool

@tool
def write_file(input_str: str) -> str:
    """
    Writes content to a file. 
    The input MUST be in the format "filename|content". 
    For example: "output.txt|Hello world!"
    """
    try:
        parts = input_str.split('|', 1)
        if len(parts) != 2:
            return "Error: Input format must be 'filename|content'."
        
        filename, content = parts
        filename = filename.strip()
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
            
        return f"Successfully wrote to {filename}."
    except Exception as e:
        return f"Error writing file: {str(e)}"

@tool
def read_file(filename: str) -> str:
    """
    Reads and returns the content of a file.
    Input should be a filename string.
    """
    try:
        filename = filename.strip()
        if not os.path.exists(filename):
            return f"Error: File {filename} does not exist."
            
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
            
        return content
    except Exception as e:
        return f"Error reading file: {str(e)}"
