import re

BANNED = ["hate", "kill", "stupid", "scam"]  # edit this list


def find_banned(text):
    return [w for w in BANNED
            if re.search(rf"\b{w}\b", text, re.IGNORECASE)]


def check_item(item):
    text = item["text"] + " " + " ".join(item["hashtags"]).replace("#", " ")
    return find_banned(text)