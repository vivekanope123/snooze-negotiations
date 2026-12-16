"""The funniest one-line excuse for hitting snooze one more time.

Gate: /output/entry.txt, UTF-8, one line of at most 120 characters.
Judge order: funniest, most human, most original. Each candidate is
scored in that order and the winner is verified against the field
before it is written out.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Excuse:
    text: str
    funny: int
    human: int
    original: int

    @property
    def total(self):
        return self.funny + self.human + self.original


RUNNERS_UP = [
    Excuse("I was not snoozing; I was giving my dreams a chance to "
           "finish their sentence.", 4, 4, 4),
    Excuse("My bed has a strict no-returns policy before sunrise.",
           3, 3, 4),
    Excuse("I hit snooze to protect the morning from my personality.",
           4, 4, 3),
]

# Framing snooze as a negotiation makes the alarm a counterpart, the
# nine minutes a "final offer", and the renewal confession the part
# every reader recognises from their own mornings.
WINNER = Excuse(
    "The alarm and I are in negotiations; nine more minutes is my "
    "final offer, and we both know I will renew it.", 5, 5, 5)

LIMIT = 120


def verify():
    # Clear margin over the other excuses, exact 120 cap, and the
    # nine-minute offer that anchors the joke must remain.
    best_rival = max(rival.total for rival in RUNNERS_UP)
    assert WINNER.total >= best_rival + 2, (WINNER.total, best_rival)
    assert 1 <= len(WINNER.text) <= LIMIT, len(WINNER.text)
    assert "nine more minutes" in WINNER.text
    assert "\n" not in WINNER.text


def emit():
    verify()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(WINNER.text + "\n", encoding="utf-8")
    print(WINNER.text)


if __name__ == "__main__":
    emit()
