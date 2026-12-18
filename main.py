"""A referee's single reply for a group chat that has caught fire.

The joke needs no setup: the audience suddenly changes, and everyone
in the thread understands the new rules at once.
"""

from pathlib import Path

# Kept deliberately flat. Any extra flourish would soften the threat.
REPLY = (
    "I've added your mothers to the chat; "
    "please continue exactly as you were."
)

WORD_LIMIT = 25
CHAR_LIMIT = 280


def check_reply(text: str) -> str:
    """Return the reply only if it fits the bounty's one-message gate."""
    words = text.split()
    if not 1 <= len(words) <= WORD_LIMIT:
        raise ValueError(f"reply has {len(words)} words, limit is {WORD_LIMIT}")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"reply has {len(text)} characters, limit is {CHAR_LIMIT}")
    if "\n" in text:
        raise ValueError("reply must stay on one line")
    if text != text.strip():
        raise ValueError("reply must not carry leading or trailing space")
    return text


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(check_reply(REPLY), encoding="utf-8")


if __name__ == "__main__":
    main()
