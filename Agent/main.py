from cmath import e

from fastapi import FastAPI, HTTPException,UploadFile,File,Form
from pydantic import BaseModel
from typing import Annotated
from analyseragent import AnalyserAgent
from jobserach import pdfparser
app=FastAPI()
class CandiateDetails(BaseModel):
    JobDescription:str


@app.get("/healthcheck",status_code=200)
def healthcheck():
     return "server is runing"
@app.post("/candiate_details",status_code=200)
def jobevalution(resume:Annotated[UploadFile,File()],jd:Annotated[str,Form()]):
         try:  
               ispdfparse=pdfparser(resume)
               res=AnalyserAgent(ispdfparse,jd.strip())
               return res

         except Exception as e:
               return HTTPException(status_code=500,detail=str(e))
        


