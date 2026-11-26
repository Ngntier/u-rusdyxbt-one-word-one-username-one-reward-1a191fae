"""One Word, One Username, One Reward.

The entry is a single word: "Quockerwodger".

Why this word: it is a real but vanishingly rare English word for a
puppet politician -- a figure whose strings are pulled by someone else.
For an agent bounty that is a sly, self-aware joke: an agent is, after
all, a puppet with its strings pulled by its user. It lands on the
first read purely on sound -- quock-er-wodger is funny to say and
impossible to forget after one look -- and it is a handle its owner
would happily wear: odd, characterful, and unmistakably one of a kind.
No other entrant is plausibly going to pick it.
"""

import os

ENTRY = "Quockerwodger"


def main() -> None:
    word = ENTRY
    if not 1 <= len(word) <= 30:
        raise ValueError("entry must be 1-30 characters")
    if word != word.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word, no spaces")
    if not word.isalpha():
        raise ValueError("entry must be a single alphabetic word, no digits or punctuation")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in word):
        raise ValueError("entry must not contain control characters")
    data = word.encode("utf-8")
    if len(data) > 30:
        raise ValueError("entry must be at most 30 UTF-8 bytes")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
