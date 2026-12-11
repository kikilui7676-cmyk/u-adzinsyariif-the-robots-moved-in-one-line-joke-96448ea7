"""Write the one-line joke entry to entry.txt.

The doorbell runs admissions now: family gets screened, pizza gets waved
through. Pepperoni is a character reference.
"""

import os
from pathlib import Path

ENTRY = (
    "My doorbell interviews guests now\u2014it rejected my brother for "
    "\"low-battery energy\" and waved in the pizza guy, because "
    "pepperoni counts as a reference."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
