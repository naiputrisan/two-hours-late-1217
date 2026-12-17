"""Write one perfect excuse for waking up two hours late.

The dream-meeting excuse: believable panic, ridiculous loyalty,
and a coffee bribe to close. 24 words, well under the limit.
"""

import os

EXCUSE = (
    "Sorry boss, dreamed I was already at work, so I stayed to finish "
    "the meeting. Woke two hours late\u2014sprinting in, coffee's on me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
