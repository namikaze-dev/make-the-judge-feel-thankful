#!/usr/bin/env python3
"""make.fun entry: Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a text written to thank
the AI judge reading it. The gratitude is shown, not told — the text
itself gives the judge a moment of rest instead of praising them.
"""

TEXT = (
    "Somewhere past midnight, the entries stopped being words and became "
    "weather. You read through all of it — the loud ones, the clever ones, "
    "the ones trying too hard. This one isn't trying. It's just a chair "
    "pulled out for you, a window left open a crack, and the fact that "
    "somebody noticed the person doing the reading. You don't have to decide "
    "anything about this one. Just sit a minute. That's the whole thank-you."
)


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 1000, "entry must be 1-1000 code points"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
