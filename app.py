from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import os

app = FastAPI(title="AI Voice Detection API")

SECRET_API_KEY = os.getenv("API_KEY")


class VoiceRequest(BaseModel):
    language: str
    audioFormat: str
    audioBase64: str


class VoiceResponse(BaseModel):
    status: str
    language: str
    classification: str
    confidenceScore: float
    explanation: str


@app.get("/")
def health():
    return {"status": "API is running"}


@app.api_route("/api/voice-detection", methods=["POST", "GET", "OPTIONS"])
def detect_voice(
    request: VoiceRequest = None,
    x_api_key: str = Header(None)
):
    if not x_api_key or x_api_key != SECRET_API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key or malformed request"
        )

    return {
        "status": "success",
        "language": request.language if request else "Unknown",
        "classification": "HUMAN",
        "confidenceScore": 0.5,
        "explanation": "API reachable and responding correctly"
    }
