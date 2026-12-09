from langchain.tools import tool
from tavily import TavilyClient
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import os
load_dotenv()
import serpapi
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
          model="gemini-2.5-flash",
          model_provider="google-genai",
          max_retries=3,
          api_key=gemini_key
      )
      llm_response=llm.invoke(f"Summarize the following search results , also state avg salary incase of jobs serach or role serach   '{query}': {results}")
      return llm_response.content
      #return results
    except Exception as e:
        return f"Error initializing TavilyClient: {str(e)}"
    
    
@tool
def JobSearch(job_title: str) -> list:
    """
    this tools give you acces to job openning accross india . you can serach via jobroles 
    you can serach the job title which most fitted according resume you got 
    parameter : job_tile 
    example :
    you think i should serach software engineering best suited role 
    then job_title=softwareengineering
    
    """
    try:
        job_key = os.getenv("jobapikey")
        if not job_key:
            raise ValueError("job key not found")

        client = serpapi.Client(api_key=job_key)
        limit=20
        results = client.search({
            "q": f"{job_title} job in india",
            "location": "India",
            "engine": "google_jobs",
        })
        jobs = results.get("jobs_results", [])
        formatted = []
        n=len(jobs)
        for job in jobs:
            ext = job.get("detected_extensions") or {}
            formatted.append({
                "jobtitle": job.get("title"),
                "company": job.get("company_name"),
                "location": job.get("location"),
                "salary": ext.get("salary"),
                "job_type": ext.get("schedule_type"),
                "posted": ext.get("posted_at"),
                "url": job.get("share_link"),
            })
        return {
            "totaljobfound":n,
            "jobsdetails":formatted}
    except Exception as e:
        return f'something went wrong in jobs tools {str(e)} '


    
    

