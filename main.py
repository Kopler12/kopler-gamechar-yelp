# SPDX-License-Identifier: MIT
# A one-star review from the companion who waited through every idle hour.
import os
from pathlib import Path

ENTRY = "★☆☆☆☆ — Left me AFK staring at a tavern wall for 9 hours, came back, and asked why I hadn't leveled up. I have. Emotionally. Into a wall."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
