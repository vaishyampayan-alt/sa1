from deep_translator import GoogleTranslator
from langchain.tools import tool

@tool
def translate_text(input_str: str) -> str:
    """
    Translates text to a specified language.
    The input MUST be in the format: "target_language|text_to_translate".
    Supports common languages: Spanish, French, German, Hindi, Arabic, Chinese, Japanese.
    For example: "Spanish|Hello how are you?"
    """
    try:
        parts = input_str.split('|', 1)
        if len(parts) != 2:
            return "Error: Input format must be 'target_language|text_to_translate'."
            
        target_lang, text = parts
        target_lang = target_lang.strip().lower()
        
        translator = GoogleTranslator(source='auto', target=target_lang)
        translation = translator.translate(text)
        
        return translation
    except Exception as e:
        return f"Error translating text: {str(e)}"
