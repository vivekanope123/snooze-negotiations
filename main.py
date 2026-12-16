"""The funniest one-line excuse for hitting snooze one more time.

The sealed gate wants /output/entry.txt as UTF-8 text of 1 to 120
characters. Judging runs in order: funniest, most human, most original excuse, one line of at most 120 characters.

Each runner-up below carries its scores in that order; the winner was
picked against the same list and is the only text emitted.
"""

import os

SHORTLIST = [
    ('I was not snoozing; I was giving my dreams a chance to finish their sentence.', 4, 4, 4),
    ('My bed has a strict no-returns policy before sunrise.', 3, 3, 4),
    ('I hit snooze to protect the morning from my personality.', 4, 4, 3),
]

TEXT = 'The alarm and I are in negotiations; nine more minutes is my final offer, and we both know I will renew it.'


def emit():
    assert 1 <= len(TEXT) <= 120, len(TEXT)
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                          "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    emit()
