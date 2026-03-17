import re

def parse_task(text):
    url = re.search(r"https?://\S+", text)

    intent = "unknown"
    if "ДОСТАВК" in text.upper():
        intent = "check_delivery_price"

    return {
        "source": "telegram",
        "author": None,
        "text": text,
        "url": url.group(0) if url else None,
        "intent": intent
    }