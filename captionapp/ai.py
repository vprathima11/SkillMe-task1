import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types
import prompts

load_dotenv(override=True)
MODELS = ["gemini-3.5-flash-lite"]

def ask_ai(prompt):
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY", "").strip())
    config = types.GenerateContentConfig(system_instruction=prompts.SYSTEM_PROMPT)
    for model in MODELS:
        for attempt in range(3):
            try:
                return client.models.generate_content(
                    model=model, contents=prompt, config=config).text
            except Exception as e:
                print(f"Error: {e}")
                if "503" not in str(e):
                    break
                time.sleep(3 * (attempt + 1))
    return None