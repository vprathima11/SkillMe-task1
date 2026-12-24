import json
import time

import calendar_tools
import guardrail
from ai import ask_ai

with open("eval_prompts.json", encoding="utf-8") as f:
    config = json.load(f)

passed = 0

for test in config["tests"]:
    print(f"\nTesting: {test['name']}")
    problems = []
    reply = ask_ai(calendar_tools.build_prompt([test["topic"]], ["Monday"]))

    if reply is None:
        problems.append("no response from the API")
    else:
        try:  # checks valid JSON and required keys
            items = calendar_tools.parse_and_validate(reply)
            for item in items:
                if len(item["text"]) > config["max_length"]:
                    problems.append("text is too long")
                found = guardrail.check_item(item)
                if found:
                    problems.append(f"banned words: {found}")
        except ValueError as error:
            problems.append(f"bad JSON: {error}")

    if problems:
        print("FAIL -", "; ".join(problems))
    else:
        passed += 1
        print("PASS")

    time.sleep(10)  # stay within the free limit

print(f"\nSummary: {passed}/{len(config['tests'])} passed")