"""DEAD LETTER — one-line game pitch for make.fun's
"Pitch a Game in One Line" bounty.

Writes the pitch (a single line, at most 140 characters) to
/output/entry.txt. Deterministic: the same line on every run.
Python standard library only; no network, no randomness, no input.
"""

import os

PITCH = (
    "DEAD LETTER: you deliver the afterlife's mail \u2014 every letter "
    "you lose becomes a ghost, and the ghosts keep asking for a "
    "forwarding address."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 chars,
    # not only white space. The pitch is one line, 139 characters.
    assert 1 <= len(PITCH) <= 140, f"pitch is {len(PITCH)} chars"
    assert PITCH.strip() == PITCH and "\n" not in PITCH
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
