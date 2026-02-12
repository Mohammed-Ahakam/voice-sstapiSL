"""
Darija Transcription API Server
FastAPI backend for startup-quality Darija audio transcription
"""

import os
import sys
from pathlib import Path
from typing import Optional
import tempfile
import shutil

# Fix Windows console encoding for Arabic/emojis
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Initialize FastAPI
app = FastAPI(
    title="Darija Transcription API",
    description="AI-powered Moroccan Darija transcription with French/English support",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
static_path = Path(__file__).parent / "static"
static_path.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory=str(static_path)), name="static")

# Initialize Gemini
api_key = os.getenv("GEMINI_API")
if not api_key:
    print("⚠️  WARNING: GEMINI_API key not found in .env file")
else:
    genai.configure(api_key=api_key)
    print("✅ Gemini API configured")

# Supported audio formats
SUPPORTED_FORMATS = {
    '.mp3': 'audio/mpeg',
    '.wav': 'audio/wav',
    '.m4a': 'audio/mp4',
    '.mp4': 'audio/mp4',
    '.ogg': 'audio/ogg',
    '.webm': 'audio/webm',
}

MAX_FILE_SIZE = 25 * 1024 * 1024  # 25MB

def create_darija_prompt():
    """Optimized prompt for Darija/French transcription."""
    return """
Transcribe the audio exactly as spoken.

Critical Rules:
- The primary language is Moroccan Darija (الدارجة المغربية)
- Write Darija words in Arabic script (حروف عربية)
- When French words appear, keep them in Latin letters (français)
- When English words appear, keep them in Latin letters (English)
- Do NOT translate anything
- Do NOT convert Darija to Modern Standard Arabic (الفصحى)
- Do NOT reformulate or "correct" the speech
- Preserve the natural code-switching between Darija and French
- Format the output as a CONTINUOUS PARAGRAPH, not line by line
- Join all sentences together in a flowing text
- Only output the transcription text, no explanations

Example format:
أنا غادي نمشي للمدينة avec mes amis باش نشري quelque chose والموستر ديالي قال ليا راه مزيان.
"""

@app.get("/", response_class=HTMLResponse)
async def serve_homepage():
    """Serve the main web interface."""
    index_file = static_path / "index.html"
    if index_file.exists():
        return FileResponse(index_file)
    return HTMLResponse("<h1>Darija Transcription App</h1><p>Frontend not found. Please create static/index.html</p>")

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "api_configured": api_key is not None,
        "supported_formats": list(SUPPORTED_FORMATS.keys())
    }

@app.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    """
    Transcribe audio file to Darija text.
    
    Accepts: MP3, WAV, M4A, MP4, OGG, WEBM
    Returns: JSON with transcript text
    """
    
    # Check API key
    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="Server configuration error: API key not set"
        )
    
    # Validate file extension
    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in SUPPORTED_FORMATS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file format. Supported: {', '.join(SUPPORTED_FORMATS.keys())}"
        )
    
    # Check file size
    file.file.seek(0, 2)  # Seek to end
    file_size = file.file.tell()
    file.file.seek(0)  # Reset to beginning
    
    if file_size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Maximum size: {MAX_FILE_SIZE / (1024*1024):.0f}MB"
        )
    
    if file_size == 0:
        raise HTTPException(status_code=400, detail="Empty file")
    
    # Read file content
    try:
        audio_bytes = await file.read()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error reading file: {str(e)}")
    
    # Get mime type
    mime_type = SUPPORTED_FORMATS[file_ext]
    
    # Transcribe with Gemini
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        response = model.generate_content([
            create_darija_prompt(),
            {
                "mime_type": mime_type,
                "data": audio_bytes
            }
        ])
        
        transcript = response.text.strip()
        
        return JSONResponse({
            "success": True,
            "transcript": transcript,
            "filename": file.filename,
            "format": file_ext,
            "size_kb": round(file_size / 1024, 2)
        })
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Transcription error: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    # Use port 0 to let the OS assign a free port, but uvicorn main doesn't support port 0 well with reload
    # So we'll try a different random port like 8501 (streamlit default) or 5000
    port = 8501
    print(f"\n🚀 Starting Darija Transcription Server...")
    print(f"📍 http://localhost:{port}")
    try:
        uvicorn.run(app, host="0.0.0.0", port=port)
    except:
        port = 5000
        print(f"📍 Port 8501 busy, trying http://localhost:{port}")
        uvicorn.run(app, host="0.0.0.0", port=port)
