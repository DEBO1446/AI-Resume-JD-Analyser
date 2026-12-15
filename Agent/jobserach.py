import serpapi
import os
from dotenv import load_dotenv
import json
from fastapi import HTTPException
from pypdf import PdfReader
load_dotenv()
def JobSearch(job_title: str) -> list:
    
    try:
        job_key = os.getenv("jobapikey")
        if not job_key:
            raise HTTPException(status_code=500,detail="key not provided")

        client = serpapi.Client(api_key=job_key)
        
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
            "jobsdetails":json.dumps(formatted,indent=2)}
    except Exception as e:
        return e






def pdfparser(resume):
    if resume.content_type != "application/pdf":
        raise HTTPException(status_code=400,detail="provide a pdf")
    reader = PdfReader(resume.file)
    return "\n\n".join(page.extract_text() or "" for page in reader.pages)
    

