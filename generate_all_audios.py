"""Generate HD Audio for Listening Tests (Parts 1-4) and Speaking Model Answers (7-12)."""
import os
import sys
from openai import OpenAI
import dotenv

dotenv.load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("Error: OPENAI_API_KEY not found in environment.")
    sys.exit(1)

client = OpenAI(api_key=api_key)

from mock_tests_data import (
    L1_P1_AUDIO_SCRIPT, L1_P2_AUDIO_SCRIPT, L1_P3_AUDIO_SCRIPT, L1_P4_AUDIO_SCRIPT,
    L2_P1_AUDIO_SCRIPT, L2_P2_AUDIO_SCRIPT, L2_P3_AUDIO_SCRIPT, L2_P4_AUDIO_SCRIPT,
    NEW_SPEAKING_C1_MODELS
)

os.makedirs("static/audio/listening", exist_ok=True)
os.makedirs("static/audio/examiner", exist_ok=True)

listening_tasks = [
    ("static/audio/listening/test1_p1.mp3", L1_P1_AUDIO_SCRIPT, "onyx"),
    ("static/audio/listening/test1_p2.mp3", L1_P2_AUDIO_SCRIPT, "echo"),
    ("static/audio/listening/test1_p3.mp3", L1_P3_AUDIO_SCRIPT, "onyx"),
    ("static/audio/listening/test1_p4.mp3", L1_P4_AUDIO_SCRIPT, "echo"),
    ("static/audio/listening/test2_p1.mp3", L2_P1_AUDIO_SCRIPT, "onyx"),
    ("static/audio/listening/test2_p2.mp3", L2_P2_AUDIO_SCRIPT, "nova"),
    ("static/audio/listening/test2_p3.mp3", L2_P3_AUDIO_SCRIPT, "onyx"),
    ("static/audio/listening/test2_p4.mp3", L2_P4_AUDIO_SCRIPT, "echo"),
]

speaking_tasks = [
    (f"static/audio/examiner/model_{pid}.mp3", data["text"], "onyx")
    for pid, data in NEW_SPEAKING_C1_MODELS.items()
]

all_tasks = listening_tasks + speaking_tasks

print(f"Total audio files to generate: {len(all_tasks)}")

for path, text, voice in all_tasks:
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        print(f"Skipping already generated: {path}")
        continue
    print(f"Generating {path} ({len(text)} chars) with voice '{voice}'...")
    try:
        response = client.audio.speech.create(
            model="tts-1-hd",
            voice=voice,
            input=text
        )
        response.stream_to_file(path)
        print(f"Successfully generated: {path} ({os.path.getsize(path)} bytes)")
    except Exception as e:
        print(f"Failed to generate {path}: {e}")

print("Audio generation process completed!")
