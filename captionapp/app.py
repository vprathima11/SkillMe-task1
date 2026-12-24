import json
import os
import time
from datetime import datetime
from dotenv import load_dotenv
from google import genai
from google.genai import types
import prompts

load_dotenv(override=True)
MODELS = ["gemini-flash-latest", "gemini-3.5-flash-lite"]
FILE = "history.json"

class ContentHistory:
    def __init__(self):
        self.items = []
        if os.path.exists(FILE):  # load old history
            try:
                with open(FILE, encoding="utf-8") as f:
                    self.items = json.load(f)
            except ValueError:
                print("History file is damaged, starting fresh.")

    def add(self, kind, topic, output):
        self.items.append({"type": kind, "topic": topic, "output": output,
                           "timestamp": datetime.now().isoformat(timespec="seconds")})

    def show(self):
        if not self.items:
            print("No history yet.")
        for i in self.items:
            print(f"\n[{i['timestamp']}] {i['type']}: {i['topic']}\n{i['output']}")

    def save(self):
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(self.items, f, indent=2, ensure_ascii=False)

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

OPTIONS = {"1": ("caption", prompts.caption),
           "2": ("tweet", prompts.tweet),
           "3": ("blog outline", prompts.blog_outline)}

history = ContentHistory()
last = None

while True:
    print("\n1) Caption 2) Tweet 3) Blog outline 4) View history 5) Quit 6) Regenerate")
    choice = input("Choose: ").strip()

    if choice in OPTIONS:
        kind, template = OPTIONS[choice]
        topic = input("Topic: ").strip()
        if not topic:
            continue
        prompt = template(topic)
    elif choice == "6" and last:
        kind, topic, prompt = last
        change = input("Change (Enter = make it shorter): ").strip() or "make it shorter"
        prompt += f"\n\nAdditional instruction: {change}"
    elif choice == "4":
        history.show()
        continue
    elif choice == "5":
        history.save()
        break
    else:
        print("Invalid choice, or nothing to regenerate yet.")
        continue

    output = ask_ai(prompt)
    if output:
        print("\n" + output)
        history.add(kind, topic, output)
        last = (kind, topic, template(topic))