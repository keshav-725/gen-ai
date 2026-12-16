import os
import sys

from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = os.getenv("GEMINI_MODEL") or "gemini-3.8-flash"


def get_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        sys.exit("GEMINI_API_KEY is empty. Add your key to the .env file.")
    return genai.Client(api_key=api_key)
