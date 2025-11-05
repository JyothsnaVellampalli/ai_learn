from dotenv import load_dotenv
from fastapi import FastAPI, Query
from .client import queue
from .worker import process_query

load_dotenv()


app = FastAPI()


@app.get('/')
def root():
    return {"status": 'Server is up and running'}


@app.post("/chat")
def chat(prompt: str = Query(..., description="The user query")):
    job = queue.enqueue(process_query, prompt)
    return {"status": "queued", "job_id": job.id}


@app.get("/job-status")
def get_result(job_id: str):
    job = queue.fetch_job(job_id)
    result = job.result
    return {"result": result}
