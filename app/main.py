from fastapi import FastAPI
from app.jobs import start_export, jobs
from fastapi.responses import FileResponse

app = FastAPI()

@app.get("/health")
def health():
    return {"status":"ok"}


@app.post("/exports/csv")
def create_export(country_code:str=None):

    filters={"country_code":country_code}

    export_id = start_export(filters)

    return {
        "exportId":export_id,
        "status":"pending"
    }


@app.get("/exports/{export_id}/status")
def status(export_id:str):

    return jobs.get(export_id,{"status":"not_found"})


@app.get("/exports/{export_id}/download")
def download(export_id:str):

    job = jobs.get(export_id)

    if not job or job["status"]!="completed":
        return {"error":"not ready"}

    return FileResponse(job["file"],filename=f"{export_id}.csv")
