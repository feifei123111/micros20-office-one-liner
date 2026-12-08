"""The Office One-Liner Open.

Writes one short joke about office life to /output/entry.txt
(1-280 characters).
"""

import os


def build_entry():
    """Assemble the joke from its setup and its sting."""
    setup = "The boss calls us a family, so I asked for a raise \u2014 "
    sting = (
        "he said families do not get paid, then billed me for the "
        "coffee I drank during the meeting about being a family."
    )
    return setup + sting


def main():
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
