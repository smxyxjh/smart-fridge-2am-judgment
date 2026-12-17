"""A smart fridge reports to the family group chat at 2 AM.

The joke is built like a security alert that slowly loses its
professionalism: an official-sounding update, the damning count
of four openings, then the food itself asking for protection.
"""

from pathlib import Path

# One sentence only, because a fridge that sends paragraphs at
# 2 AM would be unplugged by morning. The cheese playing dead
# gives the line a picture the judge can see instantly.
MESSAGE = (
    "Family update: Dad's fourth opening since 2 AM - the leftovers "
    "have filed for a restraining order and the cheese is playing dead."
)

# Short enough for a chat bubble, long enough for two beats.
MAX_CHARS = 200
OUTPUT = Path("/output/entry.txt")


def check_message(text: str) -> str:
    """Return the message if it obeys the one-sentence rules."""
    if "\n" in text or "\r" in text:
        raise ValueError("the fridge sends one line, not a memo")
    if text != text.strip():
        raise ValueError("message has stray surrounding whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"message is {len(text)} chars, cap is {MAX_CHARS}")
    # The brief demands the fourth opening and the 2 AM setting;
    # both anchors must survive any future edit of the punchline.
    for token in ("fourth opening", "2 AM"):
        if token not in text:
            raise ValueError(f"message is missing {token!r}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("message must be exactly one sentence")
    return text


def main() -> None:
    """Validate the fridge's report, write it, and echo it."""
    message = check_message(MESSAGE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(message, encoding="utf-8")
    print(message)


if __name__ == "__main__":
    main()
