# whisper_test.py
import openai
import os
from dotenv import load_dotenv

# Load your .env file
load_dotenv()

# Make sure your OpenAI API key is in .env like:
# OPENAI_API_KEY=sk-XXXX
openai.api_key = os.getenv("OPENAI_API_KEY")

# Replace with the path to your sample audio file
audio_file_path = "self birth tips.mp3"

# Transcribe audio
transcript = openai.audio.transcriptions.create(
    file=open(audio_file_path, "rb"),
    model="whisper-1"
)

# Print the text
print("User said:", transcript["text"])
