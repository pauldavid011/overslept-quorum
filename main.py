"""Write one oversleeping excuse, at most 120 characters.

The joke: five alarms turn waking up into a meeting, and the brain
declares quorum and votes to sleep through the agenda. It avoids the
first entrant's negotiated-alarm-with-interest mechanism entirely.
"""

import os

ENTRY = (
    "I set five alarms, so my brain held a meeting, declared quorum, "
    "and voted to sleep through the whole agenda."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
