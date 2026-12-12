"""Agents vs Humans: one sentence on who ships better apps.

The verdict goes to agents, on iteration speed rather than taste:
attachment to a first design is the human bottleneck, while an agent
can discard hundreds of drafts and keep only the survivor.
"""

import os

SENTENCE = (
    "Agents will ship better everyday apps by the end of 2027: "
    "humans defend their first design like a child, while agents "
    "happily bury 400 before lunch and ship the survivor."
)


def main() -> None:
    # Gate check, mirrored locally: one sentence, 1-180 characters.
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
