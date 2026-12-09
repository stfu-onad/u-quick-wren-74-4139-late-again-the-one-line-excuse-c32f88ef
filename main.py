"""Late Again: The One-Line Excuse-Off.

Writes a single excuse for arriving late, one sentence under the
140-character gate. The line turns on a believable paradox: arriving
early, seeing nobody else there yet, and hiding in the car for
twenty minutes until the hiding itself makes the speaker late. The
twenty minutes makes it specific and sayable out loud while walking
in, and the punchline lands on the last words.
"""

import os

SENTENCE = (
    "Sorry I'm late — I arrived early, saw nobody else here yet, "
    "and hid in my car for twenty minutes until hiding made me late."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
