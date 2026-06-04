import os
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import torch

app = FastAPI(title="AmeloAI Diagnostic API")

# Enable CORS so the Android app can access it
app.add_middleware(
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    ) if hasattr(app, "add_middleware") else None
)

# Enable CORS correctly
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "healthy", "service": "AmeloAI Backend", "cuda_available": torch.cuda.is_available()}

# Placeholder Login Endpoint
class LoginRequest(BaseModel):
    email: str
    password: str
    role: str

@app.post("/api/auth/login")
def login(data: LoginRequest):
    if data.email and data.password:
        return {
            "success": True,
            "token": "mock_jwt_token_xyz",
            "role": data.role,
            "username": "Dr. S. Nair" if data.role == "Clinician" else ("Prof. A. Roy" if data.role == "Researcher" else "Anjali Sen")
        }
    raise HTTPException(status_code=400, detail="Invalid email or password")

# Scan Upload and AI Diagnosis Endpoint
@app.post("/api/diagnosis/analyze")
async def analyze_scan(
    image: UploadFile = File(...),
    role: str = Form(...)
):
    try:
        # Read file bytes
        contents = await image.read()
        
        # Here you would load your PyTorch / Ultralytics model and run inference:
        # model = torch.load("model/weights.pt")
        # results = model(image)
        
        # Return mock diagnostic results
        return {
            "caseId": "CASE-2039",
            "predictedVariant": "Follicular Ameloblastoma",
            "confidenceScore": 94.2,
            "status": "AI Analysis Completed",
            "imageType": "OPG Scan",
            "date": "2026-06-04"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
