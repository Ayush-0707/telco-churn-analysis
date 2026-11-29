import os
import time

import requests
from dotenv import load_dotenv

load_dotenv()  # .env file se key padhta hai

PROVIDER = os.environ.get("LLM_PROVIDER", "gemini")  # "gemini" ya "ollama"
GEMINI_MODEL = "gemini-3.5-flash"  # 404 error aaye to AI Studio se naya Flash naam copy karo
OLLAMA_MODEL = "llama3.2"


def _call_ollama(prompt):
    r = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False},
        timeout=300,
    )
    r.raise_for_status()
    return r.json()["response"]


def _call_gemini(prompt):
    from google import genai

    client = genai.Client()  # GEMINI_API_KEY environment se key leta hai
    for attempt in range(4):
        try:
            resp = client.models.generate_content(model=GEMINI_MODEL, contents=prompt)
            return resp.text or ""
        except Exception as e:
            msg = str(e)
            busy = "429" in msg or "RESOURCE_EXHAUSTED" in msg or "503" in msg
            if busy and attempt < 3:
                time.sleep(10 * (attempt + 1))  # thoda ruk ke dobara try
                continue
            raise


def call_llm(prompt):
    if PROVIDER == "ollama":
        return _call_ollama(prompt)
    return _call_gemini(prompt)