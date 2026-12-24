import json

REQUIRED_KEYS = ["day", "type", "topic", "text", "hashtags"]

EXAMPLE_ITEM = {
    "day": "Monday",
    "type": "caption",
    "topic": "coffee",
    "text": "Mondays need more beans.",
    "hashtags": ["#coffee", "#monday"]
}
CALENDAR_FILE = "calendar.json"

def build_prompt(topics, days):
    return (
        f"Plan content for these days: {', '.join(days)}.\n"
        f"Cover these topics: {json.dumps(topics, ensure_ascii=False)}.\n"
        "Create one object per day, all in a single JSON array.\n"
        "Each 'text' must be under 200 characters, even if the topic is long.\n"
        "Respond with only valid JSON matching this shape:\n"
        f"[{json.dumps(EXAMPLE_ITEM)}]"
    )

def parse_and_validate(response_text):
    data = json.loads(response_text)  # fails if not valid JSON
    if not isinstance(data, list) or not data:
        raise ValueError("Expected a non-empty JSON array.")
    for number, item in enumerate(data, 1):
        if not isinstance(item, dict):
            raise ValueError(f"Item {number} is not an object.")
        missing = [k for k in REQUIRED_KEYS if k not in item]
        if missing:
            raise ValueError(f"Item {number} is missing: {missing}")
        if not isinstance(item["hashtags"], list):
            raise ValueError(f"Item {number}: hashtags must be a list.")
    return data

def generate_calendar(topics, days, ask_ai):
    original = build_prompt(topics, days)
    prompt = original
    for attempt in range(1, 4):  # first try + 2 retries
        reply = ask_ai(prompt)
        if reply is None:
            return None
        try:
            data = parse_and_validate(reply)
            if [item["day"] for item in data] != days:
                raise ValueError("Days are missing or in the wrong order.")
            print(f"Valid calendar on attempt {attempt}.")
            save_calendar(data)
            return data
        except ValueError as error:
            print(f"Attempt {attempt} failed: {error}")
            prompt = (f"{original}\n\nYour previous reply was:\n{reply}\n\n"
                      f"Problem: {error}\nThis was not valid JSON for the schema. "
                      "Please fix it and return only JSON.")
    return None

def save_calendar(data):
    with open(CALENDAR_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def load_calendar():
    try:
        with open(CALENDAR_FILE, encoding="utf-8") as f:
            return parse_and_validate(f.read())
    except (FileNotFoundError, ValueError):
        return []

def show_calendar():
    items = load_calendar()
    if not items:
        print("No calendar yet. Generate one first.")
        return
    print(f"\n{'DAY':<11}{'TYPE':<14}{'TOPIC':<18}TEXT")
    print("-" * 75)
    for i in items:
        print(f"{i['day']:<11}{i['type']:<14}{i['topic'][:16]:<18}{i['text']}")
        print(" " * 43 + " ".join(i["hashtags"]))

def regenerate_day(item, ask_ai):
    prompt = (
        "Write a new, different post for this day.\n"
        f"Current post: {json.dumps(item, ensure_ascii=False)}\n"
        f"Keep the day as {item['day']} and the same topic and type.\n"
        "Respond with only a valid JSON array containing that one object."
    )
    for attempt in range(3):  # first try + 2 retries
        reply = ask_ai(prompt)
        if reply is None:
            return None
        try:
            new_item = parse_and_validate(reply)[0]
            new_item["day"] = item["day"]
            new_item["topic"] = item["topic"]
            new_item["type"] = item["type"]
            return new_item
        except ValueError as error:
            print(f"Attempt {attempt + 1} failed: {error}")
            prompt += "\nThat was not valid. Return only the JSON array."
    return None