from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
import os
import base64
import uuid

load_dotenv()

app = FastAPI(title="AI Voice Detection API")

SECRET_API_KEY = os.getenv("API_KEY")

TEMP_AUDIO_DIR = "temp_audio"
os.makedirs(TEMP_AUDIO_DIR, exist_ok=True)

# ---------- Request Schema ----------
class VoiceRequest(BaseModel):
    language: str
    audioFormat: str
    audioBase64: str

# ---------- Response Schema ----------
class VoiceResponse(BaseModel):
    status: str
    language: str
    classification: str
    confidenceScore: float
    explanation: str


@app.post("/api/voice-detection", response_model=VoiceResponse)
def detect_voice(
    request: VoiceRequest,
    x_api_key: str = Header(None)
):
    # 1️⃣ API Key Validation
    if x_api_key != SECRET_API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key or malformed request"
        )

    # 2️⃣ Validate audio format
    if request.audioFormat.lower() != "mp3":
        raise HTTPException(
            status_code=400,
            detail="Only MP3 audio format is supported"
        )

    # 3️⃣ Decode Base64 Audio
    try:
        audio_bytes = base64.b64decode(request.audioBase64)
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid Base64 audio data"
        )

    # 4️⃣ Save MP3 temporarily
    file_name = f"{uuid.uuid4()}.mp3"
    file_path = os.path.join(TEMP_AUDIO_DIR, file_name)

    with open(file_path, "wb") as f:
        f.write(audio_bytes)

    # ⚠️ ML will be added later here

    # 5️⃣ Temporary placeholder response
    return {
        "status": "success",
        "language": request.language,
        "classification": "HUMAN",
        "confidenceScore": 0.50,
        "explanation": "Base64 audio processed successfully"
    }
