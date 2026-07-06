import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def get_llm():
    """
    Initializes and returns the Gemini LLM instance.
    Using gemini-1.5-pro or flash depending on configuration.
    """
    # Assuming GEMINI_API_KEY is in the environment
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", 
        temperature=0.2, 
        max_retries=2
    )
