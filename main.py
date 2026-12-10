"""Phone Dies at 1%: one-line joke entry.

Deterministic program: it emits the single chosen joke line
to the file the sealed scorer reads, every run identical.
"""

from pathlib import Path

JOKE = "At 1%, I spent my phone's last breath texting 'omw' from the couch — it died an accomplice."
TARGET = Path("/output/entry.txt")


def emit() -> None:
    # Gate check: the scorer accepts 1 to 140 characters.
    assert 1 <= len(JOKE) <= 140
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    emit()
