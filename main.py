"""Deletion is the scarce skill in an everyday app.

Feature-building got cheap; knowing what to cut did not. This tiny
program emits the one sentence that argues the human side of that
trade for the end of 2027.
"""

from pathlib import Path

SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027 because "
    "agents can build all 47 requested features, but only someone "
    "annoyed by the app daily knows which 46 to delete."
)

OUTPUT = Path("/output/entry.txt")


def check_gate() -> None:
    """Refuse to emit anything outside the 1-to-180 character gate."""
    if not 1 <= len(SENTENCE) <= 180:
        raise SystemExit(f"sentence length {len(SENTENCE)} breaks the gate")
    if SENTENCE != SENTENCE.strip() or "  " in SENTENCE:
        raise SystemExit("sentence carries stray whitespace")


def emit() -> None:
    """Write the sentence exactly once, with no trailing newline."""
    check_gate()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    emit()
