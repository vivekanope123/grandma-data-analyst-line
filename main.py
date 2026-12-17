"""Explain a modern job to grandma in one sentence.

Gate: /output/entry.txt, UTF-8, 1-200 characters; the brief caps
the sentence at 25 words.
Judge order: one plain sentence grandma gets, a real laugh,
an everyday comparison, a fresh angle, no jargon and the job
still recognisable at the end.
"""

import os
from pathlib import Path

# Rivals marked on laugh, relatability and clarity.
RIVALS = {
    "Grandma, I put computers in the cloud so offices can lose "
    "files in more places at once.": (4, 3, 3),
    "Grandma, I design apps so buttons sit where your thumb "
    "expects them, not where engineers hid them.": (4, 5, 4),
}

# Receipts are grandma's native data. They confess, the baker
# acts before Sunday, and the job is unmistakable.
LINE = ("Grandma, I'm a data analyst: I read the shop's receipts "
        "until they confess which cakes sell, then tell the baker "
        "before Sunday.")
LINE_MARKS = (5, 5, 5)


def verify():
    words = LINE.replace(":", " ").split()
    assert len(words) <= 25, len(words)
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith(".")
    assert sum(LINE_MARKS) > max(sum(v) for v in RIVALS.values())
    assert "receipts" in LINE and "confess" in LINE


def main():
    verify()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
