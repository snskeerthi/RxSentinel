from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .engine import assess
from .ingestion import load_patients

app = FastAPI(title="RxSentinel")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["GET"])


@app.get("/patients")
def patients():
    return list(load_patients())


@app.get("/patients/{patient_id}/report")
def report(patient_id: str):
    patient = load_patients().get(patient_id)
    if not patient:
        raise HTTPException(404, "Patient not found")
    return assess(patient)
