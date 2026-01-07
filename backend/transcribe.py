import json
import os
import requests
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

USE_REAL_OPENAI = False  # 🔴 TURN ON ONLY ONCE

A_ROLL_URL = "https://fzuudapb1wvjxbrr.public.blob.vercel-storage.com/food_quality_ugc/a_roll.mp4"
LOCAL_VIDEO = "a_roll.mp4"
REAL_TRANSCRIPT_FILE = "real_transcript.json"


def download_video():
    if not os.path.exists(LOCAL_VIDEO):
        print("Downloading A-roll video...")
        r = requests.get(A_ROLL_URL)
        with open(LOCAL_VIDEO, "wb") as f:
            f.write(r.content)


def get_transcript():
    # Use mock transcript when OpenAI is disabled
    if not USE_REAL_OPENAI:
        with open("mock_transcript.json", "r", encoding="utf-8") as f:
            return json.load(f)

    # 🧠 One-time OpenAI call
    download_video()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
         raise RuntimeError("OPENAI_API_KEY not found. Check .env file.")

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    print("API KEY FOUND:", bool(os.getenv("OPENAI_API_KEY")))



    with open(LOCAL_VIDEO, "rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            file=audio_file,
            model="gpt-4o-transcribe",
            response_format="verbose_json"
        )

    segments = transcript["segments"]

    # 💾 Save result permanently
    with open(REAL_TRANSCRIPT_FILE, "w", encoding="utf-8") as f:
        json.dump(segments, f, indent=2, ensure_ascii=False)

    return segments
