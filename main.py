"""One-line entry: life with AI assistants.

Writes the single deterministic entry line to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "When my AI sounds too confident, I ask a second AI to check it"
    "—like divorced parents fighting over custody of the truth."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate reads exactly this file; keep the output deterministic.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
