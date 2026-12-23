import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)  # .env replaces old saved values

MODEL = "gemini-3.8-flash"

def generate_caption(topic):
    try:
        key = os.getenv("GEMINI_API_KEY", "").strip()
        client = genai.Client(api_key=key)
        prompt = (f"Write 3 short, upbeat Instagram captions about {topic}. "
                  "Make one funny, one inspiring and one casual.")
        response = client.models.generate_content(model=MODEL, contents=prompt)
        return response.text
    except Exception as error:
        return f"Couldn't get captions. ({error})"

print("Caption generator, version 2")

while True:
    topic = input("\nTopic (or 'quit'): ").strip()
    if topic.lower() == "quit":
        break
    if topic:
        print(generate_caption(topic))