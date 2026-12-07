from langchain.tools import tool
from tavily import TavilyClient
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import os
load_dotenv()
@tool
def  WebSearch(query: str) -> str:
    """Use this tool to search salary for the role , or if you want more context about the jd and resume provided you which help increase the accuracy of your analysis. Input should be a search query."""
    try:
      gemini_key=os.getenv("GEMINI_KEY")
      if not gemini_key:
          raise ValueError("GEMINI_KEY is not set in the environment variables.")

      web_key=os.getenv("TRAVIELY_KEY")
      if not web_key:
          raise ValueError("TRAVIELY_KEY is not set in the environment variables.")
      traviley_client = TavilyClient(api_key=web_key)
      results = traviley_client.search(query)
      llm=init_chat_model(
          model="gemini-3.1-flash-lite",
          model_provider="google-genai",
          max_retries=3,
          api_key=gemini_key
      )
      llm_response=llm.invoke(f"Summarize the following search results   '{query}': {results}")
      return llm_response.content
    except Exception as e:
        return f"Error initializing TavilyClient: {str(e)}"
    
    
@tool 
def JobSearch(query: str) -> list:
    """Use this tool to search for jobs. Input should be a search query."""
    
    return [f"Job listing for '{query}'"]


