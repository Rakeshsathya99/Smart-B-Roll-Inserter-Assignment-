from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from transcribe import get_transcript
from planner import generate_timeline

app = FastAPI(title="Smart B-Roll Inserter")

# ✅ CORS (single, correct setup)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"status": "Backend running"}

@app.get("/transcript")
def transcript():
    """
    Returns:
    {
      "segments": [ {start, end, text}, ... ]
    }
    """
    return get_transcript()

@app.get("/plan")
def plan():
    """
    Planner expects a LIST of segments
    """
    transcript_data = get_transcript()

    # ✅ FIX: extract list correctly
    segments = transcript_data["segments"]

    insertions = generate_timeline(segments)
    return {"insertions": insertions}
