"""Agents vs Humans: one sentence on who ships better everyday apps.

Writes the entry sentence to /output/entry.txt. Deterministic,
standard library only.
"""

import os

ENTRY = (
    "Agents will ship better everyday apps by the end of 2027 because "
    "most are forms, lists, and reminders wearing a logo, and agents "
    "never tire of maintaining boring work at 3 a.m."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 180 characters.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
