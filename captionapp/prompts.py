SYSTEM_PROMPT = ("You are a social media assistant that writes concise, "
                 "platform-appropriate content.")


def caption(topic, tone="upbeat"):
    return (f"Write 3 short Instagram captions about {topic} "
            f"in a {tone} tone. Number them 1 to 3.")


def tweet(topic, use_examples=True):
    examples = ""
    if use_examples:  # few-shot examples
        examples = (
            "Here are examples of good tweets.\n\n"
            "Topic: morning walks\n"
            "Tweet: 20 minutes outside and my brain finally loaded. "
            "Morning walks are free software updates. 🚶 #MorningWalk\n\n"
            "Topic: learning to code\n"
            "Tweet: Spent an hour on a bug. It was one missing colon. "
            "I am now humble and wise. 🐛 #CodingLife\n\n"
        )
    return (examples +
            f"Write one tweet under 280 characters.\nTopic: {topic}\nTweet:")


def blog_outline(topic):
    return (
        f"Create a blog outline about {topic}.\n"
        "Give 4 to 6 sections, using exactly this format:\n\n"
        "Title: <title>\n"
        "1. <heading> - <one-line description>\n"
        "2. <heading> - <one-line description>\n\n"
        "Do not add any introduction or closing text."
    )