import os
import time
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model

from jobserach import JobSearch
from model import ResumeJDAnalysis
from prompt import analyser_prompt
from toolsforagent import WebSearch
from fastapi import HTTPException

load_dotenv()


class EnvError(Exception):
    pass


llm_key = os.getenv("GEMINI_KEY_2")
if not llm_key:
    raise EnvError("llm model key not found")

main_llm = init_chat_model(
    "gemini-3.5-flash",
    model_provider="google_genai",
    api_key=llm_key,
)

analyser_agent = create_agent(
    model=main_llm,
    system_prompt=analyser_prompt,
    response_format=ResumeJDAnalysis,
    tools=[WebSearch],
)


def AnalyserAgent(resume: str, jd: str):

    if not resume or not jd:
        raise HTTPException(status_code=400,detail="please provide both the field resume and job description for analysis")
    response = None
    inputs = {
        "messages": [
            {
                "role": "user",
                "content": f"resume:{resume} jobdescription:{jd}",
            }
        ]
    }

    
    start_time = time.perf_counter()
    try:
        response = analyser_agent.invoke(inputs)
    except Exception as e:
         raise HTTPException(status_code=500,detail="currently model is unserivceable")
    finally:
        elapsed = time.perf_counter() - start_time/60
       

   

    res = response.get("structured_response")
    if res is None:
        #model has not generated esxepted format
        raise HTTPException(status_code=500,detail="model is unreachble ")
        

    fitted_job = res.mostfittedjob
    if not fitted_job:
        raise  HTTPException(status_code=500, detail="most fitted job not provided")

    job_related_fields = JobSearch(fitted_job)
    return {
        "analysis": res,
        "opening_roles": job_related_fields,
        "totalthinkingtime":elapsed
    }


