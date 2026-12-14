"""Write a one-line overslept excuse to entry.txt."""

import os
from pathlib import Path

EXCUSE = "I set five alarms, so my brain held a meeting, declared quorum, and voted to sleep through the whole agenda."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
