from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Patient Lab Interpreter API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    user_id: str
    report_id: str | None = None
    message: str
    session_id: str

@app.post("/api/reports/upload")
async def upload_report(user_id: str, file: UploadFile = File(...)):
    # Stub response until Catherine + Daniel connect real OCR & DB
    return {
        "report_id": "rep-001",
        "filename": file.filename,
        "biomarkers": [
            {
                "standard_name": "Hemoglobin",
                "loinc_code": "718-7",
                "value": 11.2,
                "unit": "g/dL",
                "ref_low": 13.5,
                "ref_high": 17.5,
                "flag": "LOW",
            }
        ],
    }

@app.post("/api/chat")
async def chat(req: ChatRequest):
    # Stub response until your LangGraph agent is wired in
    return {
        "reply": f"[Stub] Received query '{req.message}' for report {req.report_id}.",
        "sources": ["MedlinePlus - Hemoglobin Test"],
    }